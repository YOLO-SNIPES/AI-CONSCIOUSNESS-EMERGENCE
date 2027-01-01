#!/usr/bin/env python3
"""Build .src/index.html for the DeepMind Formal Papers audit PDF.

Programmatic build: the appendix (2,905 entries) is parsed from
deepmind-removed-papers.md, never retyped. Body pages are packed into
one .page div per A4 sheet with a height budget, so the geometry gate
(one wrapper per sheet, PDF page count == wrapper count) holds.
"""
import html
import math
import re
import sys
from pathlib import Path

HOME = Path("[local-home]")
AUDIT_DIR = HOME / "workspace/your_files/deepmind-formal-papers-audit"
SRC_DIR = AUDIT_DIR / ".src"
REMOVED_MD = HOME / "workspace/your_files/deepmind-removed-papers.md"

# A4 in points; 2cm padding on every side.
PAGE_W_PT = 595.27
PAGE_H_PT = 841.89
PAD_PT = 56.7
CONTENT_W_PT = PAGE_W_PT - 2 * PAD_PT          # 481.9
USABLE_H_PT = PAGE_H_PT - 2 * PAD_PT           # 728.5
BUDGET_PT = 700.0                              # safety margin under usable

TAG_RE = re.compile(r"<[^>]+>")

def plain(text: str) -> str:
    return TAG_RE.sub("", text)

# ---------------------------------------------------------------- parsing

def parse_removed(md_path: Path):
    """Return (groups, total) where groups is a list of (heading, entries).
    Each entry is (title, authors, path, source_url)."""
    lines = md_path.read_text(encoding="utf-8").splitlines()
    # Full-list section: from "## The full list" to "## Churn".
    start = next(i for i, l in enumerate(lines) if l.startswith("## The full list"))
    end = next(i for i, l in enumerate(lines) if l.startswith("## Churn"))
    groups = []
    current = None
    entry_re = re.compile(
        r"^- \*\*(.+?)\*\* — (.+?)\. `([^`]+)` \(\[source\]\(([^)]+)\)\)$"
    )
    for line in lines[start:end]:
        m = re.match(r"^### (.+?)(?: — (\d+) removed)?$", line)
        if m:
            current = (m.group(1), int(m.group(2)) if m.group(2) else None, [])
            groups.append(current)
            continue
        m = entry_re.match(line)
        if m and current is not None:
            current[2].append((m.group(1), m.group(2), m.group(3), m.group(4)))
    total = sum(len(g[2]) for g in groups)
    return groups, total

# ---------------------------------------------------------------- blocks
# Block = tuple. Types: h1, h2, h3, p, bullet, callout, table, verdict, app_head, app_table

def est_h(block) -> float:
    kind = block[0]
    if kind == "h1":
        return 46.0
    if kind == "h2":
        return 42.0
    if kind == "h3":
        return 32.0
    if kind == "verdict":
        return 30.0
    if kind == "callout":
        n = len(plain(block[1]))
        return math.ceil(n / 82) * 15.0 + 26.0
    if kind in ("p", "bullet"):
        n = len(plain(block[1]))
        lines = max(1, math.ceil(n / 88))
        return lines * 15.0 + (8.0 if kind == "p" else 5.0)
    if kind == "table":
        _, _caption, _headers, rows = block
        # rows: list of (cells, est_lines_per_row)
        h = 20.0 + 15.0 + 12.0  # header + caption + margins
        for _cells, row_lines in rows:
            h += row_lines * 17.0 + 4.0
        return h
    if kind == "app_head":
        return 32.0
    if kind == "app_table":
        # rows: list of (cells, est_lines_per_row); compact 9pt rows.
        h = 17.0 + 6.0  # header + margins
        for _cells, row_lines in block[2]:
            h += row_lines * 11.25 + 6.0
        return h
    raise ValueError(kind)

# Chars per line per appendix-table column at 9pt in the 170mm content
# width: (#, Title, Authors, Repo/year, File path). Column widths:
# 4% / 38% / 19% / 11% / 28%. Calibrated conservative: measured render
# overflow showed real rows run ~12% taller than the first estimates
# (serif averages ~5.2pt/char at 9pt, not 4.4pt), so these values leave
# margin rather than packing to the edge.
APP_CPL = [5, 35, 18, 11, 26]
APP_HEADERS = ["#", "Title", "Authors", "Repo / year", "File path"]
APP_CHUNK_BUDGET_PT = 600.0

def app_row_lines(cells):
    worst = 1
    for j, cell in enumerate(cells):
        lines = max(1, math.ceil(len(plain(cell)) / APP_CPL[j]))
        worst = max(worst, lines)
    return worst

def app_table_chunks(numbered_entries, repo_label):
    """Split one repo group's entries into page-fitting compact tables.
    numbered_entries: list of (num, title, authors, path). Returns a list
    of ("app_table", headers, [(cells, lines), ...]) blocks."""
    chunks = []
    cur_rows = []
    cur_h = 0.0
    for num, title, authors, path in numbered_entries:
        cells = [str(num), esc(title), esc(authors), repo_label, esc(path)]
        lines = app_row_lines(cells)
        row_h = lines * 11.25 + 6.0
        if cur_rows and cur_h + row_h > APP_CHUNK_BUDGET_PT:
            chunks.append(("app_table", APP_HEADERS, cur_rows))
            cur_rows = []
            cur_h = 0.0
        cur_rows.append((cells, lines))
        cur_h += row_h
    if cur_rows:
        chunks.append(("app_table", APP_HEADERS, cur_rows))
    return chunks

def table_block(caption, headers, rows):
    """rows: list of list-of-cell-html. Estimate wrapping per cell at ~col width."""
    # Estimate per-row lines from the longest cell relative to its column.
    ncol = len(headers)
    est = []
    for cells in rows:
        worst = 1
        for j, cell in enumerate(cells):
            # rough chars-per-line per column: proportional share of 88
            cpl = max(18, int(88 * (1.0 / ncol)))
            if j == 0 and ncol > 3:
                cpl = 14
            lines = max(1, math.ceil(len(plain(cell)) / cpl))
            worst = max(worst, lines)
        est.append((cells, worst))
    return ("table", caption, headers, est)

# ---------------------------------------------------------------- packing

class Packer:
    def __init__(self):
        self.pages = []          # list of list-of-blocks
        self.cur = []
        self.cur_h = 0.0
        self.section_starts = {} # section_id -> page index (0-based, body pages)

    def new_page(self):
        self.pages.append(self.cur)
        self.cur = []
        self.cur_h = 0.0

    def add(self, block):
        h = est_h(block)
        # Headings keep with following content: if little room left, break first.
        if block[0] in ("h2", "h3", "app_head") and self.cur and self.cur_h > 0 and (BUDGET_PT - self.cur_h) < 120.0:
            self.new_page()
        # Atomic blocks (tables, callouts): never split; move whole if needed.
        if block[0] in ("table", "callout", "app_table") and self.cur and self.cur_h + h > BUDGET_PT:
            self.new_page()
        if self.cur and self.cur_h + h > BUDGET_PT:
            self.new_page()
        if len(block) > 2 and isinstance(block[2], str) and block[2].startswith("sec:"):
            pass
        self.cur.append(block)
        self.cur_h += h

    def add_section(self, section_id, title, blocks):
        """Add a section; record the body-page index where its h1 lands."""
        # The h1 block carries the section id in block[3].
        h1 = ("h1", title, section_id)
        # If the h1 would not fit, it goes on a fresh page; record after add.
        self.add(h1)
        self.section_starts[section_id] = len(self.pages)  # current page index
        for b in blocks:
            self.add(b)

    def finish(self):
        if self.cur or not self.pages:
            self.pages.append(self.cur)
        return self.pages

# ---------------------------------------------------------------- rendering

CSS = """
@page { size: A4; margin: 0; }
* { box-sizing: border-box; print-color-adjust: exact; -webkit-print-color-adjust: exact; }
body { margin: 0; font-family: 'Liberation Serif', serif; color: #1a1a1a; }
.page { min-height: 297mm; width: 210mm; padding: 18mm 20mm 20mm 20mm; position: relative; page-break-after: always; }
.page:last-child { page-break-after: auto; }
.footer { position: absolute; left: 20mm; right: 20mm; bottom: 9mm; font-family: 'Liberation Sans', sans-serif; font-size: 8.5pt; color: #666; border-top: 0.5pt solid #bbb; padding-top: 2mm; display: flex; justify-content: space-between; }
.footer .l { text-align: left; } .footer .r { text-align: right; }
h1 { font-family: 'Liberation Sans', sans-serif; font-size: 21pt; line-height: 1.25; color: #1f3a5f; margin: 0 0 6mm 0; }
h2 { font-family: 'Liberation Sans', sans-serif; font-size: 14pt; line-height: 1.3; color: #1f3a5f; margin: 5mm 0 2.5mm 0; }
h3 { font-family: 'Liberation Sans', sans-serif; font-size: 12pt; line-height: 1.3; color: #1f3a5f; margin: 4mm 0 2mm 0; }
p { font-size: 10.5pt; line-height: 1.43; margin: 0 0 3mm 0; text-align: justify; }
ul { margin: 0 0 3mm 0; padding-left: 6mm; }
li { font-size: 10.5pt; line-height: 1.43; margin-bottom: 1.5mm; text-align: justify; }
.callout { border: 0.75pt solid #1f3a5f; border-left: 3pt solid #1f3a5f; background: #f2f5f9; padding: 3mm 4mm; margin: 3mm 0 4mm 0; }
.callout p { margin: 0; font-size: 10.5pt; }
table { border-collapse: collapse; width: 100%; margin: 2mm 0 4mm 0; font-family: 'Liberation Sans', sans-serif; font-size: 9.5pt; line-height: 1.35; }
caption { font-family: 'Liberation Sans', sans-serif; font-size: 9.5pt; font-weight: bold; color: #1f3a5f; text-align: left; margin-bottom: 1.5mm; }
th { background: #1f3a5f; color: #fff; font-weight: bold; text-align: left; padding: 1.6mm 2mm; border: 0.5pt solid #1f3a5f; }
td { padding: 1.5mm 2mm; border: 0.5pt solid #b9c2cc; vertical-align: top; }
tr:nth-child(even) td { background: #f2f5f9; }
code { font-family: 'Liberation Mono', monospace; font-size: 9pt; }
.verdict { font-family: 'Liberation Sans', sans-serif; font-size: 10.5pt; font-weight: bold; margin: 0 0 3mm 0; }
.verdict.match { color: #1e6b34; } .verdict.mismatch { color: #9b1c1c; }
.app-entry { font-size: 10pt; line-height: 1.35; margin: 0 0 2mm 0; text-align: left; }
.app-entry .path { font-family: 'Liberation Mono', monospace; font-size: 8.5pt; color: #444; }
.app-entry .n { font-family: 'Liberation Sans', sans-serif; font-weight: bold; color: #1f3a5f; }
.toc-row { display: flex; justify-content: space-between; font-family: 'Liberation Sans', sans-serif; font-size: 11pt; line-height: 1.5; border-bottom: 0.5pt dotted #999; padding: 1.2mm 0; }
.toc-row .t { text-align: left; } .toc-row .p { text-align: right; white-space: nowrap; }
.cover-title { font-family: 'Liberation Sans', sans-serif; font-size: 28pt; line-height: 1.25; color: #1f3a5f; margin: 22mm 0 6mm 0; }
.cover-sub { font-family: 'Liberation Serif', serif; font-size: 13pt; line-height: 1.5; margin: 0 0 10mm 0; }
.cover-meta { font-family: 'Liberation Sans', sans-serif; font-size: 11pt; line-height: 1.7; }
.cover-rule { border: none; border-top: 1.5pt solid #1f3a5f; margin: 8mm 0; }
.kpi { border: 0.75pt solid #1f3a5f; padding: 4mm; margin: 4mm 0; }
.kpi table { margin: 0; }
.kpi td { border: none; padding: 1mm 2mm; font-size: 10.5pt; }
.kpi td.k { font-weight: bold; color: #1f3a5f; white-space: nowrap; }
.small { font-size: 9.5pt; color: #444; }
table.compact { font-size: 9pt; line-height: 1.25; margin: 1.5mm 0 3mm 0; }
table.compact th { padding: 1mm 1.5mm; font-size: 9pt; }
table.compact td { padding: 0.8mm 1.5mm; }
table.compact td.num { white-space: nowrap; font-weight: bold; color: #1f3a5f; }
table.compact td.path { font-family: 'Liberation Mono', monospace; font-size: 8.5pt; word-break: break-all; }
"""

def esc(text: str) -> str:
    return html.escape(text, quote=False)

def render_block(block) -> str:
    kind = block[0]
    if kind == "h1":
        return f"<h1>{block[1]}</h1>"
    if kind == "h2":
        return f"<h2>{block[1]}</h2>"
    if kind == "h3":
        return f"<h3>{block[1]}</h3>"
    if kind == "p":
        return f"<p>{block[1]}</p>"
    if kind == "bullet":
        return f"<ul><li>{block[1]}</li></ul>"
    if kind == "callout":
        return f"<div class=\"callout\"><p>{block[1]}</p></div>"
    if kind == "verdict":
        cls = "match" if block[1] == "MATCH" else "mismatch"
        return f"<p class=\"verdict {cls}\">Verdict: {block[1]}</p>"
    if kind == "table":
        _, caption, headers, rows = block
        th = "".join(f"<th>{h}</th>" for h in headers)
        trs = ""
        for cells, _lines in rows:
            tds = "".join(f"<td>{c}</td>" for c in cells)
            trs += f"<tr>{tds}</tr>"
        return f"<table><caption>{caption}</caption><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table>"
    if kind == "app_head":
        return f"<h3>{block[1]}</h3>"
    if kind == "app_table":
        _, headers, rows = block
        th = "".join(f"<th>{h}</th>" for h in headers)
        trs = ""
        for cells, _lines in rows:
            tds = (
                f"<td class=\"num\">{cells[0]}</td>"
                f"<td><b>{cells[1]}</b></td>"
                f"<td>{cells[2]}</td>"
                f"<td>{cells[3]}</td>"
                f"<td class=\"path\">{cells[4]}</td>"
            )
            trs += f"<tr>{tds}</tr>"
        return (
            "<table class=\"compact\"><colgroup>"
            "<col style=\"width:4%\"><col style=\"width:38%\"><col style=\"width:19%\">"
            "<col style=\"width:11%\"><col style=\"width:28%\"></colgroup>"
            f"<thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table>"
        )
    raise ValueError(kind)

def render_page(blocks, page_no, total_pages, footer_left):
    inner = "\n".join(render_block(b) for b in blocks)
    return (
        f"<div class=\"page\">\n{inner}\n"
        f"<div class=\"footer\"><span class=\"l\">{esc(footer_left)}</span>"
        f"<span class=\"r\">Page {page_no} of {total_pages}</span></div>\n</div>"
    )

# ---------------------------------------------------------------- assembly

def build():
    groups, total = parse_removed(REMOVED_MD)
    assert total == 2905, f"appendix entry count is {total}, expected 2905"
    for heading, expected, entries in groups:
        assert len(entries) == expected, f"{heading}: {len(entries)} != {expected}"

    import content as C

    packer = Packer()

    # Keep a part title off the bottom of a page: never start a section
    # with less than 180pt of room left.
    orig_add_section = packer.add_section
    def add_section(section_id, title, blocks):
        if packer.cur and (BUDGET_PT - packer.cur_h) < 180.0:
            packer.new_page()
        orig_add_section(section_id, title, blocks)
    packer.add_section = add_section

    packer.add_section("exec", "Executive summary", C.EXEC_SUMMARY)
    packer.add_section("part1", "Part I \u2014 The dump: what DeepMind published", C.PART1)
    packer.add_section("part2", "Part II \u2014 Removed-papers audit: which papers vanished", C.PART2)

    # Part III: intro, then the fifteen papers, then tail.
    packer.add_section("part3", "Part III \u2014 Lean statement verification: do the statements say what the papers say?", C.PART3_INTRO)
    for heading, verdict, paras in C.PAPERS:
        packer.add(("h3", heading))
        packer.add(("verdict", verdict))
        for b in paras:
            packer.add(b)
    for b in C.PART3_TAIL:
        packer.add(b)

    packer.add_section("part4", "Part IV \u2014 License: the permissive-license claim against the arXiv data", C.PART4)
    packer.add_section("sources", "Sources and credits", C.SOURCES)

    # Appendix A: one compact table row per paper (title, authors,
    # repo/year, file path), grouped by repository and year, alphabetical
    # by file path within each group. Tables are chunked to fit one page.
    packer.add_section("appendix", "Appendix A \u2014 The full removed-papers list (2,905 papers)", [
        ("p", "One row per paper: title, authors, repository and year, and the file path of the removed <code>formalization.yaml</code> as it stood in DeepMind's repositories. Grouped by repository and year, alphabetical by file path within each group. Titles and authors are as recorded in DeepMind's own <code>formalization.yaml</code> for each paper. Rows are numbered 1 to 2,905 in the order they appear in the removed-papers audit of December 9, 2026."),
    ])
    n = 0
    for heading, _expected, entries in groups:
        # heading looks like "fp-2026 (2026)"; repo label for the table column.
        m = re.match(r"^(fp-\S+) \((\d{4})\)", heading)
        repo_label = f"{m.group(1)} ({m.group(2)})" if m else heading
        packer.add(("app_head", heading))
        numbered = []
        for title, authors, path, _url in entries:
            n += 1
            numbered.append((n, title, authors, path))
        for chunk in app_table_chunks(numbered, repo_label):
            packer.add(chunk)
    assert n == 2905, f"appendix emitted {n} entries"

    packer.add_section("limits", "Limits and what could not be verified", C.LIMITS)

    body_pages = packer.finish()
    starts = packer.section_starts
    total_pages = 2 + len(body_pages)

    def overall(body_idx):
        return 3 + body_idx

    toc_rows = [
        ("Executive summary", overall(starts["exec"])),
        ("Part I \u2014 The dump: what DeepMind published", overall(starts["part1"])),
        ("Part II \u2014 Removed-papers audit: which papers vanished", overall(starts["part2"])),
        ("Part III \u2014 Lean statement verification", overall(starts["part3"])),
        ("Part IV \u2014 License", overall(starts["part4"])),
        ("Sources and credits", overall(starts["sources"])),
        ("Appendix A \u2014 The full removed-papers list (2,905 papers)", overall(starts["appendix"])),
        ("Limits and what could not be verified", overall(starts["limits"])),
    ]
    toc_html = "<h1>Contents</h1>\n" + "\n".join(
        f"<div class=\"toc-row\"><span class=\"t\">{esc(t)}</span><span class=\"p\">{p}</span></div>"
        for t, p in toc_rows
    )
    toc_html += (
        "<p class=\"small\" style=\"margin-top:6mm;\">Appendix A lists all 2,905 removed papers, "
        "numbered 1 to 2,905. Page numbers in this table are the printed page numbers of this document.</p>"
    )

    title_html = (
        "<div class=\"cover-title\">DeepMind Formal Papers:<br>Audit of Removed Papers and Lean Statement Verification</div>"
        "<div class=\"cover-sub\">An independent audit of Google DeepMind's Formal Papers release \u2014 which papers were removed from the collection, whether the Lean formalizations say what their source papers say, and whether the claim that only permissively licensed works were formalized survives the licensing facts.</div>"
        "<hr class=\"cover-rule\">"
        "<div class=\"cover-meta\">Prepared for <b>Jacob (YOLO SNIPES)</b><br>"
        "December 9, 2026<br>"
        "Audit basis: git-tree comparison of all 42 period repositories (snapshots of December 5, December 8 and December 9, 2026); hand-check of 15 formalizations against their arXiv source papers (December 8, 2026); DeepMind's own README; public arXiv license records.</div>"
        "<div class=\"kpi\"><table>"
        "<tr><td class=\"k\">Papers verified removed</td><td><b>2,905</b> \u2014 every one named in Appendix A</td></tr>"
        "<tr><td class=\"k\">Lean statements checked</td><td>15 papers: <b>6 match, 9 mismatch</b></td></tr>"
        "<tr><td class=\"k\">Collection size</td><td>27,939 (Dec 5 count) \u2192 <b>25,017</b> (Dec 9)</td></tr>"
        "<tr><td class=\"k\">Reason given for any removal</td><td><b>None</b>, anywhere in the repositories</td></tr>"
        "<tr><td class=\"k\">Human review of any entry</td><td><b>None</b> \u2014 every entry agent-reviewed only</td></tr>"
        "</table></div>"
        "<p class=\"small\">This document states what was verified, what was inferred, and what could not be verified \u2014 and labels each as such. Counts are dated wherever they appear, because the collection changed every day it existed.</p>"
    )

    footer_left = "DeepMind Formal Papers \u2014 Audit"
    pages_html = []
    pages_html.append(render_page_raw(title_html, 1, total_pages, "Prepared for Jacob (YOLO SNIPES) \u2022 December 9, 2026"))
    pages_html.append(render_page_raw(toc_html, 2, total_pages, footer_left))
    for i, blocks in enumerate(body_pages):
        pages_html.append(render_page(blocks, overall(i), total_pages, footer_left))

    doc = (
        "<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n"
        "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n"
        "<title>DeepMind Formal Papers: Audit of Removed Papers and Lean Statement Verification</title>\n"
        f"<style>{CSS}</style>\n</head>\n<body>\n"
        + "\n".join(pages_html)
        + "\n</body>\n</html>\n"
    )
    out = SRC_DIR / "index.html"
    out.write_text(doc, encoding="utf-8")
    print(f"wrote {out}")
    print(f"body pages: {len(body_pages)}; total pages: {total_pages}")
    print(f"appendix entries: {n}")
    print("section starts (overall pages): " + ", ".join(
        f"{k}={overall(v)}" for k, v in starts.items()))
    return total_pages

def render_page_raw(inner_html, page_no, total_pages, footer_left):
    return (
        f"<div class=\"page\">\n{inner_html}\n"
        f"<div class=\"footer\"><span class=\"l\">{esc(footer_left)}</span>"
        f"<span class=\"r\">Page {page_no} of {total_pages}</span></div>\n</div>"
    )

if __name__ == "__main__":
    build()
