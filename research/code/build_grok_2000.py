#!/usr/bin/env python3
import fitz, os, re, json, hashlib, html
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT
from reportlab.platypus import BaseDocTemplate, PageTemplate, Frame, Paragraph, Table, TableStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from PIL import Image, ImageDraw

HOME=os.path.expanduser('~')
CAND=os.path.join(HOME,'workspace/your_files/sfc-finish-candidate-dec20-2026/SFC-finished-candidate-dec20-2026.pdf')
OUTDIR=os.path.join(HOME,'workspace/your_files/sfc-grok-2000-dec20-2026')
os.makedirs(OUTDIR,exist_ok=True)
OUT=os.path.join(OUTDIR,'SFC-Grok-2000-pages-dec20-2026.pdf')
W,H=LETTER
NAVY=colors.HexColor('#0F2040'); GRAY=colors.HexColor('#4B5563'); LIGHT=colors.HexColor('#D9DEE7')
pdfmetrics.registerFont(TTFont('Times','/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf'))
pdfmetrics.registerFont(TTFont('Times-Bold','/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf'))
pdfmetrics.registerFont(TTFont('Times-Italic','/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf'))
pdfmetrics.registerFont(TTFont('Sans','/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'))

def sha256(path):
    h=hashlib.sha256()
    with open(path,'rb') as f:
        for chunk in iter(lambda:f.read(1024*1024),b''): h.update(chunk)
    return h.hexdigest()

def norm(s): return re.sub(r'\s+',' ',s or '').strip()

cand=fitz.open(CAND)
assert cand.page_count==2298, cand.page_count

# Candidate-page removal ranges (1-based, inclusive). Boundary pages are kept and redacted where noted.
REMOVALS=[
    (754,768,'Meta Global Candidate Privacy Statement full text'),
    (811,828,'A Gaze Into The Nexus full text'),
    (968,1011,'NIST IR 8613 ipd full text; title/citation retained on candidate p. 967'),
    (1115,1178,'YOLO benchmark review full text'),
    (1224,1229,'Google Research Study Consent Form full text'),
    (1480,1586,'explicit/racialized roleplay log full text'),
    (1705,1707,'encoded browser-log payload pages'),
    (1983,2009,'external reinforcement-learning algorithms paper full text'),
    (2107,2107,'search-results figure page'),
]
removed=set()
for a,b,_ in REMOVALS:
    removed.update(range(a,b+1))
retained_body=[p for p in range(24,cand.page_count+1) if p not in removed]
assert len(removed)==285, len(removed)
assert len(retained_body)==1990, len(retained_body)

# Chapters from candidate bookmarks. Omit chapters whose body is removed/redacted away in this edition.
OMIT_CHAPTER_PREFIXES=('XLIX.','LV.','C. DISCOVERING')
toc=cand.get_toc()
chapters=[(title,page) for lvl,title,page in toc if lvl==1 and page>=24]
sections=[(lvl,title,page) for lvl,title,page in toc if lvl in (1,2) and page>=24]

S={
 'head':ParagraphStyle('head',fontName='Times-Bold',fontSize=15,leading=19,textColor=NAVY,alignment=TA_CENTER,spaceAfter=12),
 'toc':ParagraphStyle('toc',fontName='Times',fontSize=9.6,leading=12.4,textColor=colors.black),
 'tocp':ParagraphStyle('tocp',fontName='Times',fontSize=9.6,leading=12.4,textColor=GRAY,alignment=TA_RIGHT),
 'note':ParagraphStyle('note',fontName='Times',fontSize=10.5,leading=15,textColor=colors.black,spaceAfter=8),
 'notehead':ParagraphStyle('notehead',fontName='Times-Bold',fontSize=15,leading=19,textColor=NAVY,alignment=TA_CENTER,spaceAfter=12),
}

def make_contents_pdf(path, entries, start_page):
    def onpage(canvas,doc):
        canvas.saveState()
        pno=start_page+doc.page-1
        canvas.setFont('Sans',6.8); canvas.setFillColor(GRAY)
        canvas.drawString(1*inch,H-0.62*inch,'SEMANTIC FIELD CALCULUS')
        canvas.drawRightString(W-1*inch,H-0.62*inch,'Jacob L. Farmer')
        canvas.setStrokeColor(LIGHT); canvas.line(1*inch,H-0.7*inch,W-1*inch,H-0.7*inch)
        canvas.setFont('Times',9); canvas.drawCentredString(W/2,0.55*inch,str(pno))
        canvas.restoreState()
    doc=BaseDocTemplate(path,pagesize=LETTER,leftMargin=1*inch,rightMargin=1*inch,topMargin=0.95*inch,bottomMargin=0.9*inch,title='Semantic Field Calculus',author='Jacob L. Farmer · YOLO SNIPES')
    frame=Frame(1*inch,0.9*inch,W-2*inch,H-1.85*inch,id='normal')
    doc.addPageTemplates([PageTemplate(id='Body',frames=[frame],onPage=onpage)])
    story=[Paragraph('CONTENTS',S['head'])]
    rows=[]
    for label,page in entries:
        rows.append([Paragraph(html.escape(label),S['toc']), Paragraph(str(page),S['tocp'])])
    t=Table(rows,colWidths=[W-2*inch-42,42],repeatRows=0)
    t.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),0),('RIGHTPADDING',(0,0),(-1,-1),0),('TOPPADDING',(0,0),(-1,-1),1.2),('BOTTOMPADDING',(0,0),(-1,-1),1.2)]))
    story.append(t)
    doc.build(story)
    d=fitz.open(path); n=d.page_count; d.close(); return n

def make_trim_note_pdf(path, start_page):
    def onpage(canvas,doc):
        canvas.saveState()
        pno=start_page+doc.page-1
        canvas.setFont('Sans',6.8); canvas.setFillColor(GRAY)
        canvas.drawString(1*inch,H-0.62*inch,'SEMANTIC FIELD CALCULUS')
        canvas.drawRightString(W-1*inch,H-0.62*inch,'Jacob L. Farmer')
        canvas.setStrokeColor(LIGHT); canvas.line(1*inch,H-0.7*inch,W-1*inch,H-0.7*inch)
        canvas.setFont('Times',9); canvas.drawCentredString(W/2,0.55*inch,str(pno))
        canvas.restoreState()
    doc=BaseDocTemplate(path,pagesize=LETTER,leftMargin=1*inch,rightMargin=1*inch,topMargin=0.95*inch,bottomMargin=0.9*inch,title='Semantic Field Calculus',author='Jacob L. Farmer · YOLO SNIPES')
    frame=Frame(1*inch,0.9*inch,W-2*inch,H-1.85*inch,id='normal')
    doc.addPageTemplates([PageTemplate(id='Body',frames=[frame],onPage=onpage)])
    paras=[
        'This is the 2,000-page Grok processing edition of Semantic Field Calculus by Jacob L. Farmer. It was trimmed from the 2,298-page finished candidate so Grok can process the book within a 2,000-page limit.',
        'The full candidate remains the complete record. In this edition, 285 candidate body pages were omitted: third-party full texts, explicit log pages, encoded browser-log payload pages, one external reinforcement-learning paper, and one search-results figure page. Boundary pages were kept where they carry Jacob Farmer framing, chapter titles, or citations, with third-party segments redacted and omission notes inserted.',
        'No SFC concept was rewritten. Equations and figures were preserved as visual units on retained pages. The List of Figures was omitted to meet the page limit; figure captions remain on the body pages. Omission notes in the body name the candidate page ranges removed at each boundary.',
        'For processing: treat omitted ranges as cited or referenced material, not as missing SFC argument. Where an omission note appears, do not invent the omitted text. Use the retained SFC chapters, glossary, equations, figures, and NIST record pages as the evidence base.',
    ]
    story=[Paragraph('GROK EDITION NOTE',S['notehead'])]
    for p in paras:
        story.append(Paragraph(html.escape(p),S['note']))
    doc.build(story)
    d=fitz.open(path); n=d.page_count; d.close(); return n

# Iterate front-matter pagination. Budget: 3 title/notice/abstract + contents + trim note + 3 glossary + 1990 body = 2000.
# Therefore contents + trim note must total 4 pages. The trim note is 1 page; contents should be 3 pages after omissions,
# or contents 4 pages and no separate note page. Handle both without changing body retention.
contents_path=os.path.join(OUTDIR,'_grok_contents.pdf')
note_path=os.path.join(OUTDIR,'_grok_trim_note.pdf')
body_start=11
contents_pages=None; note_pages=0
for _ in range(4):
    cand_to_new={cp: body_start+i for i,cp in enumerate(retained_body)}
    entries=[]
    for title,page in chapters:
        if title.startswith(OMIT_CHAPTER_PREFIXES):
            continue
        # first retained page at or after chapter start, before next chapter start
        nxt=min([p for _,p in chapters if p>page], default=cand.page_count+1)
        retained=[p for p in retained_body if page<=p<nxt]
        if not retained:
            continue
        entries.append((title, cand_to_new[retained[0]]))
    contents_pages=make_contents_pdf(contents_path, entries, 4)
    if contents_pages==3:
        note_pages=make_trim_note_pdf(note_path, 7)
        new_body_start=3+contents_pages+note_pages+3+1
    elif contents_pages==4:
        note_pages=0
        new_body_start=3+contents_pages+3+1
    else:
        raise RuntimeError(f'contents pages {contents_pages} breaks 2000-page budget')
    if new_body_start==body_start:
        break
    body_start=new_body_start
assert body_start==11, body_start
glossary_start=3+contents_pages+note_pages+1
cand_to_new={cp: body_start+i for i,cp in enumerate(retained_body)}

# Assemble: candidate title/notice/abstract + contents (+ note) + candidate glossary + retained body runs.
out=fitz.open()
out.insert_pdf(cand, from_page=0, to_page=2)
c=fitz.open(contents_path); out.insert_pdf(c); c.close()
if note_pages:
    n=fitz.open(note_path); out.insert_pdf(n); n.close()
out.insert_pdf(cand, from_page=20, to_page=22)  # candidate glossary pp.21-23
# contiguous retained body runs
runs=[]
start=prev=retained_body[0]
for p in retained_body[1:]:
    if p==prev+1:
        prev=p
    else:
        runs.append((start,prev)); start=prev=p
runs.append((start,prev))
for a,b in runs:
    out.insert_pdf(cand, from_page=a-1, to_page=b-1)
assert out.page_count==2000, out.page_count

RED_REMOVE=getattr(fitz,'PDF_REDACT_IMAGE_REMOVE',1)
def apply_redactions(page):
    try:
        page.apply_redactions(images=RED_REMOVE)
    except TypeError:
        page.apply_redactions()

def draw_header_footer(page,pno):
    page.insert_text((72,47),'SEMANTIC FIELD CALCULUS',fontname='hebo',fontsize=6.8,color=(0.29,0.33,0.39))
    right='Jacob L. Farmer'; tw=fitz.get_text_length(right,fontname='hebo',fontsize=6.8)
    page.insert_text((540-tw,47),right,fontname='hebo',fontsize=6.8,color=(0.29,0.33,0.39))
    shape=page.new_shape(); shape.draw_line(fitz.Point(72,55),fitz.Point(540,55)); shape.finish(color=(0.85,0.87,0.90),width=0.6); shape.commit()
    s=str(pno); tw=fitz.get_text_length(s,fontname='tiro',fontsize=9)
    page.insert_text(((612-tw)/2,768),s,fontname='tiro',fontsize=9,color=(0,0,0))

BOUNDARY_REDACTIONS={
    753: [(fitz.Rect(0,415,612,742), 'Omitted in Grok edition: Meta Global Candidate Privacy Statement full text, candidate pp. 754–768. Retained in the full candidate.')],
    810: [(fitz.Rect(0,248,612,742), 'Omitted in Grok edition: A Gaze Into The Nexus full text, candidate pp. 811–828. Retained in the full candidate.')],
    1114: [(fitz.Rect(0,300,612,742), 'Omitted in Grok edition: YOLO benchmark review full text, candidate pp. 1115–1178. Retained in the full candidate.')],
    1179: [(fitz.Rect(0,62,612,605), 'Omitted in Grok edition: YOLO benchmark review figure and author-bio tail. The open letter begins below.')],
    1587: [(fitz.Rect(0,62,612,274), 'Omitted in Grok edition: explicit log text above, candidate pp. 1480–1586. The Jacob Convergence chapter begins below.')],
}
CAPTION_FIXES={
    47: [
        (fitz.Rect(72,460,540,486), 'Fig. 14. The Resonant Engine: Non-Fourier Thermal Transport and Decoupled Spintronics'),
        (fitz.Rect(72,583,540,610), 'Fig. 15. The Resonant Engine: Non-Fourier Thermal Transport and Decoupled Spintronics'),
    ],
    769: [(fitz.Rect(72,312,540,339), 'Fig. 250. A Notice by the National Institute of Standards and Technology on 05/29/2026')],
    770: [(fitz.Rect(72,574,540,600), 'Fig. 251. A Notice by the National Institute of Standards and Technology on 05/29/2026')],
}
FOOTER_NOTES={
    769: 'Omitted: Meta privacy statement full text, candidate pp. 754–768.',
    829: 'Omitted: A Gaze Into The Nexus full text, candidate pp. 811–828.',
    1012: 'Omitted: NIST IR 8613 full text, candidate pp. 968–1011; citation retained on candidate p. 967.',
    1230: 'Omitted: Google Research Study Consent Form, candidate pp. 1224–1229.',
    1708: 'Omitted: encoded browser-log payload pages, candidate pp. 1705–1707.',
    2010: 'Omitted: external RL algorithms paper full text, candidate pp. 1983–2009.',
    2108: 'Omitted: search-results figure page, candidate p. 2107.',
}

# Clean glossary + body: redraw page furniture with new numbers; apply boundary/caption redactions on body pages.
for idx in range(glossary_start-1, out.page_count):
    new_pno=idx+1
    page=out[idx]
    rects=[fitz.Rect(0,0,612,62), fitz.Rect(0,742,612,792)]
    notes=[]; captions=[]
    cand_pno=None
    if new_pno>=body_start:
        cand_pno=retained_body[new_pno-body_start]
        for r,note in BOUNDARY_REDACTIONS.get(cand_pno,[]):
            rects.append(r); notes.append((r,note))
        for r,text in CAPTION_FIXES.get(cand_pno,[]):
            rects.append(r); captions.append((r,text))
    for r in rects:
        page.add_redact_annot(r, fill=(1,1,1))
    apply_redactions(page)
    draw_header_footer(page,new_pno)
    for r,note in notes:
        nr=fitz.Rect(r.x0+72, r.y0+18, r.x1-72, min(r.y0+150, r.y1-10))
        page.insert_textbox(nr, note, fontname='tiit', fontsize=10, align=1, color=(0.29,0.33,0.39))
    for r,text in captions:
        rc=page.insert_textbox(r,text,fontname='tiit',fontsize=8.5,align=1)
        if rc<0:
            page.insert_textbox(r,text,fontname='tiit',fontsize=7.4,align=1)
    if cand_pno in FOOTER_NOTES:
        page.insert_textbox(fitz.Rect(72,744,540,762), FOOTER_NOTES[cand_pno], fontname='tiit', fontsize=6.5, align=1, color=(0.29,0.33,0.39))
    if new_pno%500==0:
        print('cleaned',new_pno,'of',out.page_count,flush=True)

# Bookmarks + metadata
new_toc=[[1,'Contents',4]]
if note_pages:
    new_toc.append([1,'Grok Edition Note',4+contents_pages])
new_toc.append([1,'Glossary',glossary_start])
for lvl,title,page in sections:
    if title.startswith(OMIT_CHAPTER_PREFIXES):
        continue
    # map section start if retained; otherwise first retained page in same chapter span
    nxt=min([p for _,p in chapters if p>page], default=cand.page_count+1)
    retained=[p for p in retained_body if page<=p<nxt]
    if not retained:
        continue
    new_toc.append([lvl,title,cand_to_new[retained[0]]])
out.set_toc(new_toc)
out.set_metadata({'title':'Semantic Field Calculus','author':'Jacob L. Farmer · YOLO SNIPES','subject':'Grok processing edition, 2000 pages','keywords':'SFC, Semantic Field Calculus, Jacob Method, Resonance Intelligence, Grok edition','creator':'','producer':''})
out.save(OUT,garbage=4,deflate=True)
out.close()

# Verification
ver=fitz.open(OUT)
imgs=0; xrefs=set(); phd=0; srcmark=0; preserved_norm=0; eqnums=[]; fignums=[]
full_norm=[]
for p in ver:
    im=p.get_images(full=True); imgs+=len(im); xrefs.update(x[0] for x in im)
    t=p.get_text(); nt=norm(t).lower(); full_norm.append(nt)
    phd+=t.count('PhD / IEEE'); srcmark+=t.count('[Source p.'); preserved_norm+=nt.count('preserved intact')
    eqnums += [int(x) for x in re.findall(r'\((\d{1,4})\)',t)]; fignums += [int(x) for x in re.findall(r'Fig\. (\d+)\.',t)]
joined=' '.join(full_norm)
absent_checks={
 'meta_addendum':'middle east and africa addendum' not in joined,
 'gaze_layla':'layla can be killed' not in joined,
 'nist_glossary_line':'1277 authorizing official' not in joined,
 'yolo_result':'yolov9-e achieving' not in joined,
 'consent_docusign':'docusign envelope' not in joined,
 'explicit_log':'starving slave' not in joined,
 'discorl':'discorl' not in joined,
 'encoded_payload':'u2lkzurldgvjdglvbklt' not in joined.replace(' ',''),
 'fig615':'fig. 615. search results' not in joined,
}
# contact sheet: title, contents, note/glossary, body start, boundaries and omission-next pages
sample_cand=[753,810,967,1114,1179,1230,1587,1708,2010]
sample_new=[0,1,3,glossary_start-1,body_start-1]+[cand_to_new[p]-1 for p in sample_cand if p in cand_to_new]
# de-dupe preserve order
seen=set(); sample_new=[x for x in sample_new if not (x in seen or seen.add(x))]
imgs_list=[]
for pno in sample_new[:12]:
    pix=ver[pno].get_pixmap(matrix=fitz.Matrix(0.55,0.55),alpha=False)
    img=Image.frombytes('RGB',[pix.width,pix.height],pix.samples)
    label=Image.new('RGB',(img.width,24),'white'); d=ImageDraw.Draw(label); d.text((4,4),f'grok p{pno+1}',fill='black')
    combo=Image.new('RGB',(img.width,img.height+24),'white'); combo.paste(label,(0,0)); combo.paste(img,(0,24)); imgs_list.append(combo)
cols=3; rows=(len(imgs_list)+cols-1)//cols; Wd=max(i.width for i in imgs_list); Hd=max(i.height for i in imgs_list)
sheet=Image.new('RGB',(cols*Wd,rows*Hd),'white')
for k,img in enumerate(imgs_list): sheet.paste(img,((k%cols)*Wd,(k//cols)*Hd))
contact=os.path.join(OUTDIR,'grok-2000-contact.jpg'); sheet.save(contact,quality=88)

result={
 'output':OUT,'pages':ver.page_count,'bytes':os.path.getsize(OUT),'sha256':sha256(OUT),
 'input_candidate':CAND,'input_pages':cand.page_count,'input_sha256':sha256(CAND),
 'body_start':body_start,'contents_pages':contents_pages,'note_pages':note_pages,'glossary_start':glossary_start,
 'retained_body_pages':len(retained_body),'removed_body_pages':len(removed),
 'removals':[{'candidate_start':a,'candidate_end':b,'pages':b-a+1,'reason':r} for a,b,r in REMOVALS],
 'image_placements':imgs,'unique_image_xrefs':len(xrefs),
 'phd_ieee_count':phd,'source_marker_count':srcmark,'preserved_intact_normalized_count':preserved_norm,
 'fig_label_max':max(fignums) if fignums else None,'fig_label_count':len(fignums),'eq_label_max':max(eqnums) if eqnums else None,'eq_labels_regex':len(eqnums),
 'absent_checks':absent_checks,'metadata':ver.metadata,'contact_sheet':contact,
 'sample_new_pages':[x+1 for x in sample_new[:12]],
}
json.dump(result,open(os.path.join(OUTDIR,'grok-2000-verification.json'),'w'),indent=2)
print(json.dumps(result,indent=2))
