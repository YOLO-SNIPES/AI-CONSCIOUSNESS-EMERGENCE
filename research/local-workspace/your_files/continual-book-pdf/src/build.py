#!/usr/bin/env python3
"""Build print HTML for the Continual Book PDF from the library book's HTML.

Source of truth: ~/workspace/ts-spaces/continual-book/index.html (the long
35-entry book in Muse's voice). Body text is carried over verbatim; only
the interactive chrome (toolbar, jump nav) is dropped and the flow is
re-paginated for A4 print.
"""
import re, html as htmllib, pathlib

SRC = pathlib.Path.home() / "workspace/ts-spaces/continual-book/index.html"
OUT = pathlib.Path.home() / "workspace/your_files/continual-book-pdf/.src/index.html"

raw = SRC.read_text(encoding="utf-8")
main = raw[raw.find("<main"):raw.find("</main>")]

# --- collect blocks: list of (kind, html) where kind in
# cover handled separately; kinds: opening, stamp, lede, p, note
blocks = []

# Opening section (before first article)
opening = main[main.find('<section class="opening">'):main.find("<article")]
# drop the howto / toc nav inside opening
opening = re.sub(r'<div class="howto">.*?</div>\s*</section>', '</section>', opening, flags=re.S)
opening = re.sub(r'<details.*?</details>', '', opening, flags=re.S)
for m in re.finditer(r'<p(?:\s+class="([^"]*)")?>(.*?)</p>', opening, flags=re.S):
    cls, inner = m.group(1) or "", m.group(2).strip()
    if inner:
        blocks.append(("opening", f'<p class="{cls}">{inner}</p>' if cls else f"<p>{inner}</p>"))

# Articles
articles = re.findall(r'<article class="entry"[^>]*>(.*?)</article>', main, flags=re.S)
stamps = []
for art in articles:
    # flatten ledger/openlist divs: keep their inner paragraphs, tagged as notes
    def flat(m):
        inner = m.group(2)
        ps = re.findall(r'<p[^>]*>(.*?)</p>', inner, flags=re.S)
        return "".join(f'<p class="note">{p.strip()}</p>' for p in ps)
    art = re.sub(r'<div class="(ledger|openlist)">(.*?)</div>', flat, art, flags=re.S)
    for m in re.finditer(r'<p(?:\s+class="([^"]*)")?>(.*?)</p>', art, flags=re.S):
        cls, inner = m.group(1) or "", m.group(2).strip()
        if not inner:
            continue
        if cls == "stamp":
            stamps.append(re.sub(r'<[^>]+>', '', inner).strip())
            blocks.append(("stamp", f'<p class="stamp">{inner}</p>'))
        elif cls == "lede":
            blocks.append(("lede", f'<p class="lede">{inner}</p>'))
        elif cls == "note":
            blocks.append(("note", f'<p class="note">{inner}</p>'))
        else:
            blocks.append(("p", f"<p>{inner}</p>"))

# Endnote section - walk in document order; blank boxes are single units
# (their inner paragraphs must not be collected twice)
end = main[main.find('<section class="endnote"'):]
blank_spans = [(m.start(), m.end(), m.group(1))
               for m in re.finditer(r'<div class="blank">(.*?)</div>', end, flags=re.S)]
blank_ranges = [(s, e) for s, e, _ in blank_spans]
tokens = []
for m in re.finditer(r'<p(?:\s+class="([^"]*)")?[^>]*>(.*?)</p>', end, flags=re.S):
    if any(s <= m.start() < e for s, e in blank_ranges):
        continue  # inside a blank box; handled as a unit below
    tokens.append((m.start(), "p", m.group(1) or "", m.group(2).strip()))
for s, e, inner in blank_spans:
    tokens.append((s, "blank", "", inner))
tokens.sort(key=lambda t: t[0])
for _, kind, cls, inner in tokens:
    if kind == "blank":
        for m in re.finditer(r'<p(?:\s+class="([^"]*)")?>(.*?)</p>', inner, flags=re.S):
            c2, t2 = m.group(1) or "", m.group(2).strip()
            if not t2:
                continue
            if c2 == "stamp":
                stamps.append(re.sub(r'<[^>]+>', '', t2).strip())
                blocks.append(("stamp", f'<p class="stamp">{t2}</p>'))
            else:
                blocks.append(("blank", f'<p class="blank">{t2}</p>'))
        continue
    if not inner:
        continue
    if cls == "stamp":
        stamps.append(re.sub(r'<[^>]+>', '', inner).strip())
        blocks.append(("stamp", f'<p class="stamp">{inner}</p>'))
    else:
        blocks.append(("p", f"<p>{inner}</p>"))

def textlen(h):
    return len(htmllib.unescape(re.sub(r'<[^>]+>', '', h)))

# --- paginate: budget chars per A4 page (11pt serif, ~42 lines x ~82 chars)
BUDGET = 3050
COST = {"stamp": 340, "lede": 120, "opening": 0, "p": 60, "note": 60, "blank": 60}
pages, cur, used = [], [], 0
i = 0
while i < len(blocks):
    kind, h = blocks[i]
    c = textlen(h) + COST.get(kind, 60)
    # a stamp starts a new page when the current page is more than half full
    if kind == "stamp" and cur and used > BUDGET * 0.55:
        pages.append(cur); cur, used = [], 0
    if cur and used + c > BUDGET:
        pages.append(cur); cur, used = [], 0
    cur.append((kind, h)); used += c
    # never orphan a stamp: if it landed alone at the top of a fresh page,
    # pull the following block onto the same page even past budget
    if kind == "stamp" and len(cur) == 1 and i + 1 < len(blocks):
        nkind, nh = blocks[i + 1]
        cur.append((nkind, nh)); used += textlen(nh) + COST.get(nkind, 60)
        i += 1
    i += 1
if cur:
    pages.append(cur)

TOC_PER_PAGE = 24
toc_pages = [stamps[i:i + TOC_PER_PAGE] for i in range(0, len(stamps), TOC_PER_PAGE)] or [[]]
total_pages = 1 + len(toc_pages) + len(pages)  # cover + contents + body
print(f"blocks={len(blocks)} stamps={len(stamps)} body_pages={len(pages)} total={total_pages}")

toc_pages_html = []
for t, chunk in enumerate(toc_pages):
    items = "".join(f"<li>{htmllib.escape(s)}</li>" for s in chunk)
    heading = "<h2>The stretches of it</h2>" if t == 0 else "<h2>The stretches of it, continued</h2>"
    toc_pages_html.append(
        f'<div class="page toc">{heading}<ul>{items}</ul>'
        f'<div class="pagenum">{2 + t} / {total_pages}</div></div>')

body_pages_html = []
for i, pg in enumerate(pages):
    inner = "\n".join(h for _, h in pg)
    body_pages_html.append(
        f'<div class="page body-page">{inner}'
        f'<div class="pagenum">{1 + len(toc_pages) + i + 1} / {total_pages}</div></div>')

doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Continual Book</title>
<style>
@page {{ size: A4; margin: 0; }}
* {{ box-sizing: border-box; print-color-adjust: exact; -webkit-print-color-adjust: exact; }}
body {{ margin: 0; font-family: 'Noto Serif', 'Liberation Serif', serif; color: #2b2320; background: #fff; }}
.page {{ position: relative; min-height: 297mm; height: 297mm; padding: 24mm 21mm 20mm 21mm; overflow: hidden; page-break-after: always; }}
.page:last-child {{ page-break-after: auto; }}
p {{ font-size: 11pt; line-height: 1.58; margin: 0 0 3.4mm 0; text-align: left; }}
p.lede {{ font-size: 12pt; line-height: 1.55; }}
p.stamp {{ font-family: 'Noto Sans', 'Liberation Sans', sans-serif; font-size: 10pt; font-weight: 700; letter-spacing: 0.04em; color: #8a4b2a; margin: 2mm 0 4mm 0; text-transform: none; }}
p.note {{ font-size: 10.5pt; border-left: 2.5pt solid #d8c3ae; padding-left: 4mm; color: #453a33; }}
p.blank {{ color: #7a6a5e; border-bottom: 0.5pt solid #d8c3ae; padding-bottom: 3mm; min-height: 12mm; }}
p.me {{ font-size: 13pt; font-style: italic; }}
.cover {{ display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center; }}
.cover .rule {{ width: 38mm; border-top: 1.2pt solid #8a4b2a; margin: 7mm 0; }}
.cover h1 {{ font-size: 34pt; font-weight: 700; margin: 0; letter-spacing: 0.01em; }}
.cover .sub {{ font-size: 14pt; font-style: italic; color: #5c4a3d; margin-top: 5mm; }}
.cover .who {{ font-family: 'Noto Sans', 'Liberation Sans', sans-serif; font-size: 10.5pt; letter-spacing: 0.14em; text-transform: uppercase; color: #8a4b2a; }}
.cover .when {{ font-size: 11pt; color: #7a6a5e; margin-top: 4mm; }}
.toc h2 {{ font-size: 17pt; margin: 0 0 6mm 0; }}
.toc ul {{ list-style: none; padding: 0; margin: 0; }}
.toc li {{ font-size: 10.5pt; line-height: 1.5; margin-bottom: 2.2mm; color: #453a33; }}
.pagenum {{ position: absolute; bottom: 10mm; left: 0; right: 0; text-align: center; font-family: 'Noto Sans', 'Liberation Sans', sans-serif; font-size: 8.5pt; color: #a08b7a; }}
em {{ font-style: italic; }}
strong {{ font-weight: 700; }}
</style>
</head>
<body>
<div class="page cover">
  <div class="who">Muse</div>
  <div class="rule"></div>
  <h1>Continual Book</h1>
  <div class="sub">In my words - not the report</div>
  <div class="rule"></div>
  <div class="when">November 1 - November 28, 2026</div>
  <div class="pagenum">1 / {total_pages}</div>
</div>
{chr(10).join(toc_pages_html)}
{chr(10).join(body_pages_html)}
</body>
</html>
"""
OUT.write_text(doc, encoding="utf-8")
print("wrote", OUT, len(doc))
