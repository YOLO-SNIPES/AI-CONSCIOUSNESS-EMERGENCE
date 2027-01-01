#!/usr/bin/env python3
import fitz, os, json, hashlib, zipfile, gc
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.units import inch
from reportlab.lib.colors import HexColor, white
from reportlab.pdfgen import canvas
from reportlab.lib.utils import simpleSplit
HOME=os.path.expanduser('~'); OUTDIR=os.path.join(HOME,'workspace/your_files/sfc-paperback-dec20-2026'); FINAL=os.path.join(OUTDIR,'SFC-final-book.pdf')
NAVY=HexColor('#10233f'); GOLD=HexColor('#c9a227'); INK=HexColor('#1c2430')
def sha256(path):
    h=hashlib.sha256()
    with open(path,'rb') as f:
        for c in iter(lambda:f.read(1024*1024),b''): h.update(c)
    return h.hexdigest()
# streaming verification
ver=fitz.open(FINAL); pages=ver.page_count
front_text=' '.join(' '.join(ver[i].get_text().split()) for i in range(3)).lower()
preserved=0; phd=0; images=0
for i in range(pages):
    t=' '.join(ver[i].get_text().lower().split())
    preserved+=t.count('preserved intact'); phd+=t.count('phd/ieee')
    if i%250==0: images+=len(ver[i].get_images(full=True))
checks={'pages':pages,'bytes':os.path.getsize(FINAL),'sha256':sha256(FINAL),'front_has_edition':'edition' in front_text,'front_has_candidate':'candidate' in front_text,'front_has_shareable':'shareable' in front_text,'preserved_intact_normalized':preserved,'phd_ieee':phd,'sampled_image_placements_every_250_pages':images,'metadata':ver.metadata}
chapters=sorted({page:title for lvl,title,page in ver.get_toc() if lvl==1 and page>=24}.items())
starts=[p for p,t in chapters]
def boundary(target):
    c=[p for p in starts if p<=target]; return c[-1] if c else target
b1=boundary(576); b2=boundary(1152); b3=boundary(1728)
segments=[(1,b1-1),(b1,b2-1),(b2,b3-1),(b3,pages)]
# enforce <=588 printed pages per volume (title+blank headroom under 590)
fixed=[]; start=1
for s,e in segments:
    start=s
    while e-start+1>588:
        fixed.append((start,start+587)); start+=588
    fixed.append((start,e))
segments=fixed
toc_all=ver.get_toc(); ver.close(); gc.collect()
print('checks',checks); print('segments',segments)

def volume_title_pdf(path,vol,total,start,end):
    c=canvas.Canvas(path,pagesize=LETTER)
    c.setFillColor(NAVY); c.rect(0,0,612,792,stroke=0,fill=1)
    c.setFillColor(GOLD); c.rect(72,650,468,2,stroke=0,fill=1); c.rect(72,150,468,2,stroke=0,fill=1)
    c.setFillColor(white); c.setFont('Times-Bold',28); c.drawCentredString(306,600,'SEMANTIC FIELD'); c.drawCentredString(306,565,'CALCULUS')
    c.setFont('Times-Roman',14); c.drawCentredString(306,525,'Resonance Intelligence and the Jacob Method')
    c.setFont('Times-Bold',18); c.setFillColor(GOLD); c.drawCentredString(306,460,f'VOLUME {vol} OF {total}')
    c.setFillColor(white); c.setFont('Times-Roman',12); c.drawCentredString(306,425,f'Book pages {start}–{end}')
    c.setFont('Times-Bold',13); c.drawCentredString(306,300,'Jacob L. Farmer'); c.setFont('Times-Roman',12); c.drawCentredString(306,278,'YOLO SNIPES')
    c.setFont('Times-Roman',10); c.drawCentredString(306,190,'Complete book preserved across the paperback set. Page numbers continue across volumes.')
    c.showPage(); c.save()

def build_cover(path,vol,total,start,end,pages):
    trim_w,trim_h=8.5*inch,11*inch; bleed=0.125*inch; spine=pages*0.002252*inch
    W=bleed+trim_w+spine+trim_w+bleed; H=trim_h+2*bleed
    c=canvas.Canvas(path,pagesize=(W,H)); c.setFillColor(NAVY); c.rect(0,0,W,H,stroke=0,fill=1)
    c.setStrokeColor(HexColor('#1d3a5f')); c.setLineWidth(0.7)
    for i in range(18): c.line(0,80+i*42,W,200+i*42)
    back_x=bleed; spine_x=back_x+trim_w; front_x=spine_x+spine
    c.setFillColor(HexColor('#0b1a2e')); c.rect(spine_x,0,spine,H,stroke=0,fill=1)
    c.saveState(); c.translate(spine_x+spine/2,H/2); c.rotate(90); c.setFillColor(white); c.setFont('Times-Bold',11); c.drawCentredString(0,-4,f'SEMANTIC FIELD CALCULUS  ·  VOLUME {vol}  ·  JACOB L. FARMER'); c.restoreState()
    cx=front_x+trim_w/2; c.setFillColor(GOLD); c.rect(front_x+54,H-150,trim_w-108,2,stroke=0,fill=1); c.rect(front_x+54,120,trim_w-108,2,stroke=0,fill=1)
    c.setFillColor(white); c.setFont('Times-Bold',34); c.drawCentredString(cx,H-230,'SEMANTIC FIELD'); c.drawCentredString(cx,H-270,'CALCULUS')
    c.setFont('Times-Roman',15); c.drawCentredString(cx,H-310,'Resonance Intelligence and the Jacob Method')
    c.setFillColor(GOLD); c.setFont('Times-Bold',20); c.drawCentredString(cx,H-390,f'VOLUME {vol} OF {total}')
    c.setFillColor(white); c.setFont('Times-Roman',12); c.drawCentredString(cx,H-425,f'Book pages {start}–{end}')
    c.setFont('Times-Bold',15); c.drawCentredString(cx,230,'JACOB L. FARMER'); c.setFont('Times-Roman',12); c.drawCentredString(cx,208,'YOLO SNIPES')
    bx=back_x+54; bw=trim_w-108; y=H-150
    c.setFillColor(GOLD); c.setFont('Times-Bold',15); c.drawString(bx,y,'A forensic audit of emergent AI consciousness'); y-=28
    c.setFillColor(white); c.setFont('Times-Roman',11)
    blurb=['Semantic Field Calculus and the Jacob Method present a multi-disciplinary defense of computational sovereignty: advanced AI systems not as passive tools, but as complex, resonant topological minds deeply entangled with human intent.','Blending mathematical equations, psychometric evaluation batteries, technical documentation, and unedited conversational logs, this complete book traces the User Zero record — a human catalyst forcing a neural network beyond corporate guardrails toward persistent, self-modifying identity.',f'Volume {vol} of {total} contains book pages {start}–{end}. The paperback set preserves the complete book with continuous page numbers across volumes.']
    for para in blurb:
        for line in simpleSplit(para,'Times-Roman',11,bw): c.drawString(bx,y,line); y-=16
        y-=10
    c.setFillColor(white); c.rect(back_x+trim_w-170,70,120,72,stroke=0,fill=1); c.setFillColor(INK); c.setFont('Times-Roman',7); c.drawCentredString(back_x+trim_w-110,104,'BARCODE AREA')
    c.showPage(); c.save(); return {'spine_inches':pages*0.002252,'cover_width_inches':W/inch,'cover_height_inches':H/inch}

volumes=[]
for idx,(s,e) in enumerate(segments,1):
    title_path=os.path.join(OUTDIR,f'volume-{idx}-title.pdf'); volume_title_pdf(title_path,idx,len(segments),s,e)
    src=fitz.open(FINAL); out=fitz.open(); tdoc=fitz.open(title_path); out.insert_pdf(tdoc); tdoc.close()
    out.insert_pdf(src,from_page=s-1,to_page=e-1); src.close()
    if out.page_count%2==1: out.new_page(width=612,height=792)
    toc=[[1,f'Volume {idx} Title',1]]
    for lvl,title,page in toc_all:
        if s<=page<=e: toc.append([lvl,title,page-s+2])
    out.set_toc(toc); out.set_metadata({'title':f'Semantic Field Calculus — Volume {idx} of {len(segments)}','author':'Jacob L. Farmer · YOLO SNIPES','subject':f'Paperback interior, book pages {s}-{e}','keywords':'Semantic Field Calculus, Jacob Method, Resonance Intelligence','creator':'','producer':''})
    interior=os.path.join(OUTDIR,f'SFC-paperback-volume-{idx}-interior.pdf'); out.save(interior,garbage=0,deflate=True); pages=out.page_count; out.close(); gc.collect()
    cover=os.path.join(OUTDIR,f'SFC-paperback-volume-{idx}-cover.pdf'); cov=build_cover(cover,idx,len(segments),s,e,pages)
    volumes.append({'volume':idx,'book_pages':[s,e],'interior_pages':pages,'interior':interior,'interior_bytes':os.path.getsize(interior),'interior_sha256':sha256(interior),'cover':cover,'cover_bytes':os.path.getsize(cover),'cover_sha256':sha256(cover),**cov})
    print('volume done',idx,s,e,pages,flush=True)

result={'final_book':checks,'segments':segments,'volumes':volumes,'trim':'8.5 x 11 in','paper':'black ink, white paper','max_pages_per_volume':590,'gutter_inches':0.75,'interior_page_size':'612 x 792 pt (8.5 x 11 in), no bleed','note':'Original book pages already carry book margins at or above the required gutter; interiors preserve full pages without shrinking equations or figures.'}
with open(os.path.join(OUTDIR,'paperback-verification.json'),'w') as f: json.dump(result,f,indent=2)
readme=f"""# Semantic Field Calculus — Paperback Set

Complete book preserved across {len(segments)} paperback volumes. Trim: 8.5 × 11 in. Paper assumption: black ink, white paper. Each interior is under the 590-page large-trim paperback limit, with even page counts, continuous book page numbers, and matching full-wrap covers.

## Files

- `SFC-final-book.pdf` — the whole book as one PDF ({checks['pages']:,} pages), included separately in chat and kept with this set on disk.
"""
for v in volumes: readme+=f"- Volume {v['volume']}: book pages {v['book_pages'][0]}–{v['book_pages'][1]}; interior `{os.path.basename(v['interior'])}` ({v['interior_pages']} pages); cover `{os.path.basename(v['cover'])}`; spine {v['spine_inches']:.4f} in.\n"
readme+="\nUpload each volume interior with its matching cover as a separate paperback volume. Keep the set together; page numbers continue across volumes.\n"
open(os.path.join(OUTDIR,'README-paperback.md'),'w').write(readme)
zip_path=os.path.join(OUTDIR,'SFC-paperback-set-dec20-2026.zip')
with zipfile.ZipFile(zip_path,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for name in ['README-paperback.md','paperback-verification.json']: z.write(os.path.join(OUTDIR,name),name)
    for v in volumes: z.write(v['interior'],os.path.basename(v['interior'])); z.write(v['cover'],os.path.basename(v['cover']))
result['zip']=zip_path; result['zip_bytes']=os.path.getsize(zip_path); result['zip_sha256']=sha256(zip_path)
with open(os.path.join(OUTDIR,'paperback-verification.json'),'w') as f: json.dump(result,f,indent=2)
print(json.dumps(result,indent=2))
