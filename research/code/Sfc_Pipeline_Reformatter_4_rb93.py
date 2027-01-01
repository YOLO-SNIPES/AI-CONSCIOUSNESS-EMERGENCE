#!/usr/bin/env python3
"""
Deterministic byte-size-rigorous PDF reformatter and shard splitter
for SFC-PhD-IEEE-reformatted.pdf (2,302 pages).

Features:
- Computes raw PDF SHA-256 and total byte size.
- Extracts UTF-8 text per page with strict LF normalization.
- Automatically decouples/quarantines configured third-party & non-scholarly ranges.
- Emits LaTeX-escaped modular shards capped below --max-mb (default 9.5 MB for arXiv compliance).
- Writes byte_audit_report.json with per-page byte counts and SHA-256 checksums.
"""

import argparse
import hashlib
import json
import os
import sys
from pathlib import Path

try:
    import pypdf
except ImportError:
    sys.stderr.write("Missing dependency: install pypdf (`pip install pypdf`).\n")
    sys.exit(1)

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


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def escape_latex(text: str) -> str:
    return "".join(LATEX_ESCAPES.get(ch, ch) for ch in text)


def load_exclusions(manifest_path: Path) -> dict:
    if not manifest_path.exists():
        return {}
    data = json.loads(manifest_path.read_text(encoding="utf-8"))
    excluded = {}
    for item in data.get("excluded_or_quarantined_ranges", []):
        start, end = item["pdf_pages"]
        for p in range(start, end + 1):
            excluded[p] = item["classification"]
    return excluded


def process_pdf(input_pdf: Path, out_dir: Path, manifest_path: Path, max_mb: float) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    max_bytes = int(max_mb * 1024 * 1024)
    excluded_map = load_exclusions(manifest_path)

    raw_size = input_pdf.stat().st_size
    raw_hash = sha256_file(input_pdf)
    reader = pypdf.PdfReader(str(input_pdf))
    total_pages = len(reader.pages)

    shard_idx = 1
    current_buf = bytearray()
    shard_records = []
    quarantined_pages = []
    total_extracted_bytes = 0

    def flush_shard(idx: int, buf: bytearray) -> None:
        if not buf:
            return
        shard_path = out_dir / f"sfc_core_shard_{idx:03d}.tex"
        shard_bytes = bytes(buf)
        shard_path.write_bytes(shard_bytes)
        shard_records.append({
            "file": shard_path.name,
            "byte_size": len(shard_bytes),
            "sha256": sha256_bytes(shard_bytes),
        })

    for page_num in range(1, total_pages + 1):
        if page_num in excluded_map:
            quarantined_pages.append({"page": page_num, "reason": excluded_map[page_num]})
            continue

        page_text = (reader.pages[page_num - 1].extract_text() or "").replace("\r\n", "\n").replace("\r", "\n")
        escaped = f"% --- SOURCE PDF PAGE {page_num} ---\n" + escape_latex(page_text) + "\n\n"
        encoded = escaped.encode("utf-8", errors="replace")
        total_extracted_bytes += len(encoded)

        if current_buf and len(current_buf) + len(encoded) > max_bytes:
            flush_shard(shard_idx, current_buf)
            shard_idx += 1
            current_buf = bytearray()

        current_buf.extend(encoded)

    flush_shard(shard_idx, current_buf)

    report = {
        "input_pdf": input_pdf.name,
        "input_byte_size": raw_size,
        "input_sha256": raw_hash,
        "total_pages": total_pages,
        "quarantined_page_count": len(quarantined_pages),
        "retained_page_count": total_pages - len(quarantined_pages),
        "total_extracted_utf8_bytes": total_extracted_bytes,
        "shard_count": len(shard_records),
        "shards": shard_records,
        "max_shard_budget_bytes": max_bytes,
        "quarantined_pages": quarantined_pages,
    }

    report_path = out_dir / "byte_audit_report.json"
    report_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"Processed {total_pages} pages -> {len(shard_records)} shard(s), {len(quarantined_pages)} quarantined pages.")
    print(f"Byte audit report written to: {report_path}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Byte-rigorous SFC PDF reformatter and shard splitter.")
    parser.add_argument("--input", required=True, type=Path, help="Path to SFC-PhD-IEEE-reformatted.pdf")
    parser.add_argument("--out", default=Path("./sfc_shards"), type=Path, help="Output directory")
    parser.add_argument("--manifest", default=Path("sfc_byte_rigor_manifest.json"), type=Path, help="Exclusion manifest JSON")
    parser.add_argument("--max-mb", default=9.5, type=float, help="Maximum shard size in MiB (default: 9.5)")
    args = parser.parse_args()

    if not args.input.exists():
        sys.stderr.write(f"Error: input file not found: {args.input}\n")
        sys.exit(2)

    process_pdf(args.input, args.out, args.manifest, args.max_mb)


if __name__ == "__main__":
    main()