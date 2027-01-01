#!/usr/bin/env python3
"""
Fail-closed SFC audit extractor v2.

Purpose: produce a verifiable text inventory + preservation metrics for SFC PDFs.
Non-purpose: this does not rebuild the book, preserve layout, or prove math fidelity.

Fail-closed gates:
- Manifest must exist, parse, and match schema_version 1.
- Input SHA-256, byte size, and page count must match a manifest input entry.
- The matched input must have ranges_status == "mapped".
- Quarantine ranges must be in-bounds, non-overlapping, and complete enough to build a page map.
- Full-book text inventory requires --full-text-inventory-ack; otherwise --pages sample mode is required.
- Shard byte budget is enforced by splitting oversized page blocks; no shard may exceed the budget.
"""

import argparse
import csv
import hashlib
import json
import re
import sys
from pathlib import Path

try:
    import fitz  # PyMuPDF
except ImportError:
    fitz = None

try:
    import pypdf
except ImportError:
    pypdf = None

LATEX_ESCAPES = {
    "\\": r"\textbackslash{}",
    "&": r"\&",
    "%": r"\%",
    "$": r"\$",
    "#": r"\#",
    "_": r"\_",
    "{": r"\{",
    "}": r"\}",
    "~": r"\textasciitilde{}",
    "^": r"\textasciicircum{}",
}

GREEK_LOWER = "αβγδεζηθικλμνξοπρστυφχψω"
GREEK_UPPER = "ΑΒΓΔΕΖΗΘΙΚΛΜΝΞΟΠΡΣΤΥΦΧΨΩ"
OPERATORS = "∂∇∑∏∫√∞≈≠≤≥±×÷·−_=<>^|‖∥"
ARROWS = "→←↔⇒⇐⇔↦↑↓"
SET_LOGIC = "∈∉⊂⊆⊃⊇∪∩∧∨¬∀∃∅"
MATH_CHARS = set(GREEK_LOWER + GREEK_UPPER + OPERATORS + ARROWS + SET_LOGIC)
NUMERIC_TOKEN_RE = re.compile(r"(?<![A-Za-z])\d+(?:\.\d+)?(?:/\d+(?:\.\d+)?)?")
EQUATION_HINT_RE = re.compile(r"(CSS|SER|MAS|IPI|BTE|ROC-AUC|Cohen|ξ|Ψ|Φ|χ|θ|∂|∇|∑|∫|∥|∈)")


def die(message: str, code: int = 2) -> None:
    sys.stderr.write(f"FAIL-CLOSED: {message}\n")
    raise SystemExit(code)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def escape_latex(text: str) -> str:
    return "".join(LATEX_ESCAPES.get(ch, ch) for ch in text)


def load_manifest(path: Path) -> dict:
    if not path.exists():
        die(f"manifest not found: {path}")
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        die(f"manifest is not valid JSON: {exc}")
    if data.get("schema_version") != 1:
        die("manifest schema_version must be 1")
    if not isinstance(data.get("inputs"), list) or not data["inputs"]:
        die("manifest inputs must be a non-empty list")
    return data


def open_pdf(path: Path):
    if fitz is not None:
        doc = fitz.open(str(path))
        return "pymupdf", doc, doc.page_count
    if pypdf is not None:
        reader = pypdf.PdfReader(str(path))
        return "pypdf", reader, len(reader.pages)
    die("neither PyMuPDF (fitz) nor pypdf is available")


def match_input(manifest: dict, input_pdf: Path, page_count: int) -> dict:
    actual_sha = sha256_file(input_pdf)
    actual_size = input_pdf.stat().st_size
    matches = [e for e in manifest["inputs"] if e.get("sha256") == actual_sha]
    if len(matches) != 1:
        die(f"input SHA-256 does not match exactly one manifest entry: {actual_sha}")
    entry = matches[0]
    if entry.get("byte_size") != actual_size:
        die(f"byte size mismatch for {entry.get('id')}: manifest={entry.get('byte_size')} actual={actual_size}")
    if entry.get("page_count") != page_count:
        die(f"page count mismatch for {entry.get('id')}: manifest={entry.get('page_count')} actual={page_count}")
    if entry.get("ranges_status") != "mapped":
        die(f"quarantine ranges are not mapped for input {entry.get('id')}; refusing to extract")
    return entry


def build_exclusion_map(entry: dict, page_count: int) -> dict:
    ranges = entry.get("excluded_or_quarantined_ranges")
    if not isinstance(ranges, list):
        die("excluded_or_quarantined_ranges must be a list")
    excluded = {}
    normalized = []
    for item in ranges:
        pages = item.get("pdf_pages")
        if not (isinstance(pages, list) and len(pages) == 2 and all(isinstance(x, int) for x in pages)):
            die(f"bad pdf_pages range: {item}")
        start, end = pages
        if start < 1 or end < start or end > page_count:
            die(f"quarantine range out of bounds: {pages} for page_count={page_count}")
        normalized.append((start, end, item.get("classification", "unspecified")))
    normalized.sort()
    last_end = 0
    for start, end, classification in normalized:
        if start <= last_end:
            die(f"overlapping quarantine ranges near page {start}")
        for p in range(start, end + 1):
            excluded[p] = classification
        last_end = end
    return excluded


def parse_pages(spec: str, page_count: int) -> list:
    pages = []
    seen = set()
    for part in spec.split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            a, b = part.split("-", 1)
            start, end = int(a), int(b)
        else:
            start = end = int(part)
        if start < 1 or end < start or end > page_count:
            die(f"requested page range out of bounds: {part}")
        for p in range(start, end + 1):
            if p not in seen:
                pages.append(p)
                seen.add(p)
    if not pages:
        die("no pages selected")
    return pages


def page_text_and_images(engine: str, doc, page_num: int, out_dir: Path, extract_images: bool):
    warnings = []
    images = []
    if engine == "pymupdf":
        page = doc.load_page(page_num - 1)
        text = page.get_text("text") or ""
        image_list = page.get_images(full=True)
        if extract_images and image_list:
            image_dir = out_dir / "images"
            image_dir.mkdir(parents=True, exist_ok=True)
            for idx, img in enumerate(image_list, 1):
                xref = img[0]
                try:
                    pix = fitz.Pixmap(doc, xref)
                    if pix.n > 4:
                        pix = fitz.Pixmap(fitz.csRGB, pix)
                    img_path = image_dir / f"page_{page_num:04d}_img{idx:02d}.png"
                    pix.save(str(img_path))
                    data = img_path.read_bytes()
                    images.append({
                        "page": page_num,
                        "image_index": idx,
                        "xref": xref,
                        "file": str(img_path.relative_to(out_dir)),
                        "byte_size": len(data),
                        "sha256": sha256_bytes(data),
                        "width": pix.width,
                        "height": pix.height,
                    })
                except Exception as exc:
                    warnings.append(f"image extraction failed page {page_num} image {idx}: {exc}")
        return text, len(image_list), images, warnings
    # pypdf fallback: text only, degraded.
    text = doc.pages[page_num - 1].extract_text() or ""
    warnings.append("pypdf fallback used; image/figure counts unavailable and text order may be degraded")
    return text, 0, images, warnings


def count_chars(text: str, chars: str) -> int:
    s = set(chars)
    return sum(1 for ch in text if ch in s)


def page_metrics(page_num: int, text: str, image_count: int) -> dict:
    normalized = text.replace("\r\n", "\n").replace("\r", "\n")
    lines = normalized.splitlines()
    equation_like = 0
    table_like = 0
    figure_like = 0
    for line in lines:
        if ("=" in line and any(ch in MATH_CHARS for ch in line)) or EQUATION_HINT_RE.search(line):
            equation_like += 1
        if "Table" in line or len(NUMERIC_TOKEN_RE.findall(line)) >= 3:
            table_like += 1
        if "Figure" in line or "Fig." in line:
            figure_like += 1
    return {
        "page": page_num,
        "char_count": len(normalized),
        "utf8_bytes": len(normalized.encode("utf-8", errors="replace")),
        "word_count": len(normalized.split()),
        "line_count": len(lines),
        "image_count": image_count,
        "greek_lower_count": count_chars(normalized, GREEK_LOWER),
        "greek_upper_count": count_chars(normalized, GREEK_UPPER),
        "operator_count": count_chars(normalized, OPERATORS),
        "arrow_count": count_chars(normalized, ARROWS),
        "set_logic_count": count_chars(normalized, SET_LOGIC),
        "equation_like_lines": equation_like,
        "table_like_lines": table_like,
        "figure_like_lines": figure_like,
        "replacement_char_count": normalized.count("\ufffd"),
        "control_char_count": sum(1 for ch in normalized if ord(ch) < 32 and ch not in "\n\t"),
    }


def split_utf8_block(block: bytes, max_bytes: int, continuation_header: bytes) -> list:
    if max_bytes <= len(continuation_header) + 16:
        die("max shard budget too small for continuation headers")
    chunks = []
    rest = block
    first = True
    while rest:
        budget = max_bytes if first else max_bytes - len(continuation_header)
        if len(rest) <= budget:
            chunk = rest if first else continuation_header + rest
            chunks.append(chunk)
            break
        cut = budget
        while cut > 0 and (rest[cut] & 0xC0) == 0x80:
            cut -= 1
        if cut <= 0:
            die("could not split UTF-8 block safely")
        piece = rest[:cut]
        chunks.append(piece if first else continuation_header + piece)
        rest = rest[cut:]
        first = False
    return chunks


def main() -> None:
    parser = argparse.ArgumentParser(description="Fail-closed SFC audit extractor v2 (text inventory + preservation metrics).")
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--manifest", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--max-mb", default=9.5, type=float)
    parser.add_argument("--pages", default=None, help="Sample pages, e.g. 1-3,54,757-759. Required unless --full-text-inventory-ack is set.")
    parser.add_argument("--full-text-inventory-ack", action="store_true", help="Acknowledge full-book text inventory only; not a book rebuild.")
    parser.add_argument("--extract-images", action="store_true", help="Extract embedded images for processed pages when PyMuPDF is available.")
    parser.add_argument("--emit-tex-fragments", action="store_true", help="Emit escaped .tex fragments instead of .txt inventory shards. Fragments are not a compilable book.")
    args = parser.parse_args()

    if not args.input.exists():
        die(f"input not found: {args.input}")
    if args.max_mb <= 0:
        die("--max-mb must be positive")
    max_bytes = int(args.max_mb * 1024 * 1024)

    manifest = load_manifest(args.manifest)
    engine, doc, page_count = open_pdf(args.input)
    entry = match_input(manifest, args.input, page_count)
    excluded = build_exclusion_map(entry, page_count)

    if args.pages:
        selected_pages = parse_pages(args.pages, page_count)
        mode = "sample"
    else:
        if not args.full_text_inventory_ack:
            die("refusing full-book run without --pages sample mode or --full-text-inventory-ack")
        selected_pages = list(range(1, page_count + 1))
        mode = "full_text_inventory"

    args.out.mkdir(parents=True, exist_ok=True)
    shard_ext = "tex" if args.emit_tex_fragments else "txt"
    shard_idx = 1
    current = bytearray()
    shard_records = []
    per_page = []
    quarantined_selected = []
    processed_pages = []
    image_records = []
    warnings = []

    def flush_shard() -> None:
        nonlocal shard_idx, current
        if not current:
            return
        if len(current) > max_bytes:
            die(f"internal shard budget violation: {len(current)} > {max_bytes}")
        shard_path = args.out / f"sfc_text_shard_{shard_idx:03d}.{shard_ext}"
        data = bytes(current)
        shard_path.write_bytes(data)
        shard_records.append({"file": shard_path.name, "byte_size": len(data), "sha256": sha256_bytes(data)})
        shard_idx += 1
        current = bytearray()

    for page_num in selected_pages:
        if page_num in excluded:
            quarantined_selected.append({"page": page_num, "classification": excluded[page_num]})
            continue
        text, image_count, images, page_warnings = page_text_and_images(engine, doc, page_num, args.out, args.extract_images)
        warnings.extend(page_warnings)
        image_records.extend(images)
        normalized = text.replace("\r\n", "\n").replace("\r", "\n")
        metrics = page_metrics(page_num, normalized, image_count)
        if args.emit_tex_fragments:
            body = escape_latex(normalized)
            header = f"% --- SOURCE PDF PAGE {page_num} ---\n"
            continuation = f"% --- SOURCE PDF PAGE {page_num} CONTINUED ---\n".encode("utf-8")
        else:
            body = normalized
            header = f"--- SOURCE PDF PAGE {page_num} ---\n"
            continuation = f"--- SOURCE PDF PAGE {page_num} CONTINUED ---\n".encode("utf-8")
        block = (header + body + "\n\n").encode("utf-8", errors="replace")
        metrics["shard_block_bytes"] = len(block)
        metrics["shard_block_delta_vs_raw_text_bytes"] = len(block) - metrics["utf8_bytes"]
        per_page.append(metrics)
        processed_pages.append(page_num)
        for chunk in split_utf8_block(block, max_bytes, continuation):
            if len(chunk) > max_bytes:
                die("split chunk exceeds shard budget")
            if current and len(current) + len(chunk) > max_bytes:
                flush_shard()
            current.extend(chunk)

    flush_shard()

    totals = {
        "selected_page_count": len(selected_pages),
        "processed_page_count": len(processed_pages),
        "quarantined_selected_page_count": len(quarantined_selected),
        "retained_page_count_full_book": page_count - len(excluded),
        "quarantined_page_count_full_book": len(excluded),
        "total_processed_utf8_bytes": sum(m["utf8_bytes"] for m in per_page),
        "total_shard_block_bytes": sum(m["shard_block_bytes"] for m in per_page),
        "total_images_seen_on_processed_pages": sum(m["image_count"] for m in per_page),
        "total_images_extracted": len(image_records),
        "total_equation_like_lines": sum(m["equation_like_lines"] for m in per_page),
        "total_table_like_lines": sum(m["table_like_lines"] for m in per_page),
        "total_figure_like_lines": sum(m["figure_like_lines"] for m in per_page),
        "total_replacement_chars": sum(m["replacement_char_count"] for m in per_page),
        "total_control_chars": sum(m["control_char_count"] for m in per_page),
    }

    report = {
        "tool": "sfc_pipeline_reformatter_v2.py",
        "mode": mode,
        "engine": engine,
        "input_pdf": args.input.name,
        "input_id": entry.get("id"),
        "input_byte_size": args.input.stat().st_size,
        "input_sha256": sha256_file(args.input),
        "total_pages": page_count,
        "manifest": str(args.manifest),
        "max_shard_budget_bytes": max_bytes,
        "emit_tex_fragments": bool(args.emit_tex_fragments),
        "extract_images": bool(args.extract_images),
        "fail_closed_checks_passed": [
            "manifest_present_and_valid",
            "input_sha256_matched",
            "input_byte_size_matched",
            "input_page_count_matched",
            "ranges_status_mapped",
            "quarantine_ranges_in_bounds_non_overlapping",
            "shard_budget_enforced",
        ],
        "selected_pages": selected_pages,
        "processed_pages": processed_pages,
        "quarantined_selected_pages": quarantined_selected,
        "totals": totals,
        "shards": shard_records,
        "images": image_records,
        "per_page_metrics": per_page,
        "warnings": sorted(set(warnings)),
        "limits": [
            "Text inventory only; not a book rebuild.",
            "Equation/table fidelity is measured by heuristics, not proven.",
            "Figure assets are counted and optionally extracted, but layout/captions/placement are not reconstructed.",
        ],
    }

    report_path = args.out / "byte_audit_report_v2.json"
    report_path.write_text(json.dumps(report, indent=2), encoding="utf-8")

    csv_path = args.out / "per_page_metrics_v2.csv"
    if per_page:
        with csv_path.open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=list(per_page[0].keys()))
            writer.writeheader()
            writer.writerows(per_page)

    print(f"Mode: {mode}; engine: {engine}; input: {entry.get('id')}")
    print(f"Selected {len(selected_pages)} pages; processed {len(processed_pages)}; quarantined selected {len(quarantined_selected)}.")
    print(f"Shards: {len(shard_records)}; images extracted: {len(image_records)}; report: {report_path}")


if __name__ == "__main__":
    main()
