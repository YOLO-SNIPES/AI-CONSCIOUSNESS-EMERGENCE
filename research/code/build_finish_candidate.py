#!/usr/bin/env python3
import fitz, os, re, json, hashlib, html, collections
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT
from reportlab.platypus import BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

HOME=os.path.expanduser('~')
FIRST=os.path.join(HOME,'workspace/your_files/sfc-reformat/SFC-PhD-IEEE-reformatted.pdf')
FINAL=os.path.join(HOME,'workspace/your_files/sfc-reformat/SFC.pdf')
SOURCE=os.path.join(HOME,'workspace/user/files/SFC_261115_122930_0_pkko.PDF')
REFDIR=os.path.join(HOME,'workspace/your_files/sfc-reformat')
OUTDIR=os.path.join(HOME,'workspace/your_files/sfc-finish-candidate-dec20-2026')
os.makedirs(OUTDIR,exist_ok=True)
OUT=os.path.join(OUTDIR,'SFC-finished-candidate-dec20-2026.pdf')
W,H=LETTER
NAVY=colors.HexColor('#0F2040'); GOLD=colors.HexColor('#8C6A2F'); GRAY=colors.HexColor('#4B5563'); LIGHT=colors.HexColor('#D9DEE7')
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

first=fitz.open(FIRST); final=fitz.open(FINAL)
# Media inventory (the equation/figure snapshots and their index)
fig_files=[]
figdir=os.path.join(REFDIR,'figures')
for root,dirs,files in os.walk(figdir):
    for fn in files:
        if fn.lower().endswith('.png'): fig_files.append(os.path.join(root,fn))
content=json.load(open(os.path.join(REFDIR,'content.json')))
event_counts=collections.Counter(); figkind_counts=collections.Counter()
for pd in content:
    for e in pd.get('events',[]):
        event_counts[e.get('kind')]+=1
        if e.get('kind')=='figure': figkind_counts[e.get('figkind')]+=1

# Chapters from first-build bookmarks (level 1), body starts at first p.28
toc=first.get_toc()
chapters=[(title,page) for lvl,title,page in toc if lvl==1 and page>=28]
sections=[(lvl,title,page) for lvl,title,page in toc if lvl in (1,2) and page>=28]

# Figure titles from first-build List of Figures (pages 10-27)
lof_text=' '.join(first[i].get_text() for i in range(9,27))
lof_text=norm(lof_text)
fig_titles={}
for m in re.finditer(r'Fig\. (\d+)\. (.*?) — (?:chart|image) preserved intact from source page (\d+)', lof_text):
    fig_titles[int(m.group(1))]=(norm(m.group(2)), int(m.group(3)))
# Body page for each figure caption in first build
fig_body_page={}
for pno in range(27, first.page_count):
    text=first[pno].get_text()
    for m in re.finditer(r'Fig\. (\d+)\.', text):
        n=int(m.group(1))
        if n in fig_body_page: continue
        snippet=text[m.start():m.start()+520]
        if 'preserved intact' in snippet:
            fig_body_page[n]=pno+1
# Fallback: first body occurrence of the figure label
missing=[]
for n in sorted(fig_titles):
    if n not in fig_body_page:
        found=None
        pat=f'Fig. {n}.'
        for pno in range(27, first.page_count):
            if pat in first[pno].get_text(): found=pno+1; break
        if found: fig_body_page[n]=found
        else: missing.append(n)

S={
 'head':ParagraphStyle('head',fontName='Times-Bold',fontSize=15,leading=19,textColor=NAVY,alignment=TA_CENTER,spaceAfter=12),
 'toc':ParagraphStyle('toc',fontName='Times',fontSize=9.6,leading=12.4,textColor=colors.black),
 'tocp':ParagraphStyle('tocp',fontName='Times',fontSize=9.6,leading=12.4,textColor=GRAY,alignment=TA_RIGHT),
 'lof':ParagraphStyle('lof',fontName='Times',fontSize=8.4,leading=10.6,textColor=colors.black),
 'lofp':ParagraphStyle('lofp',fontName='Times',fontSize=8.4,leading=10.6,textColor=GRAY,alignment=TA_RIGHT),
}

def make_front_pdf(path, heading, entries, start_page, kind):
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
    story=[Paragraph(heading,S['head'])]
    rows=[]
    for label,page in entries:
        style=S['toc'] if kind=='toc' else S['lof']; pstyle=S['tocp'] if kind=='toc' else S['lofp']
        rows.append([Paragraph(html.escape(label),style), Paragraph(str(page),pstyle)])
    t=Table(rows,colWidths=[W-2*inch-42,42],repeatRows=0)
    t.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),0),('RIGHTPADDING',(0,0),(-1,-1),0),('TOPPADDING',(0,0),(-1,-1),1.2),('BOTTOMPADDING',(0,0),(-1,-1),1.2)]))
    story.append(t)
    doc.build(story)
    d=fitz.open(path); n=d.page_count; d.close(); return n

# Iterate front-matter pagination until stable
body_start=28
contents_path=os.path.join(OUTDIR,'_contents.pdf'); lof_path=os.path.join(OUTDIR,'_lof.pdf')
for _ in range(4):
    toc_entries=[(title, body_start+(page-28)) for title,page in chapters]
    lof_entries=[]
    for n in sorted(fig_titles):
        title,spage=fig_titles[n]
        bp=fig_body_page.get(n)
        cp=body_start+(bp-28) if bp else '—'
        lof_entries.append((f'Fig. {n}. {title}', cp))
    cpages=make_front_pdf(contents_path,'CONTENTS',toc_entries,4,'toc')
    lpages=make_front_pdf(lof_path,'LIST OF FIGURES',lof_entries,4+cpages,'lof')
    new_body_start=3+cpages+lpages+3+1
    if new_body_start==body_start: break
    body_start=new_body_start
glossary_start=3+cpages+lpages+1  # 1-based candidate page

# Assemble candidate: final title/notice/abstract + regenerated contents/LoF + final glossary + first-build body
out=fitz.open()
out.insert_pdf(final, from_page=0, to_page=2)
c=fitz.open(contents_path); out.insert_pdf(c); c.close()
l=fitz.open(lof_path); out.insert_pdf(l); l.close()
out.insert_pdf(final, from_page=21, to_page=23)
out.insert_pdf(first, from_page=27, to_page=first.page_count-1)

RED_NONE=getattr(fitz,'PDF_REDACT_IMAGE_NONE',0)
def apply_redactions(page):
    try:
        page.apply_redactions(images=RED_NONE)
    except TypeError:
        page.apply_redactions()

def draw_header_footer(page,pno):
    # header
    page.insert_text((72,47),'SEMANTIC FIELD CALCULUS',fontname='hebo',fontsize=6.8,color=(0.29,0.33,0.39))
    right='Jacob L. Farmer'; tw=fitz.get_text_length(right,fontname='hebo',fontsize=6.8)
    page.insert_text((540-tw,47),right,fontname='hebo',fontsize=6.8,color=(0.29,0.33,0.39))
    shape=page.new_shape(); shape.draw_line(fitz.Point(72,55),fitz.Point(540,55)); shape.finish(color=(0.85,0.87,0.90),width=0.6); shape.commit()
    # footer page number
    s=str(pno); tw=fitz.get_text_length(s,fontname='tiro',fontsize=9)
    page.insert_text(((612-tw)/2,768),s,fontname='tiro',fontsize=9,color=(0,0,0))

def clean_page(page,pno,is_body):
    rects=[fitz.Rect(0,0,612,62), fitz.Rect(0,742,612,792)]
    captions=[]
    if is_body:
        # source markers via words
        words=page.get_text('words')
        i=0
        while i<len(words):
            w=words[i][4]
            if w.startswith('[Source') or (w=='Source' and i>0 and words[i-1][4]=='['):
                j=i; r=fitz.Rect(words[i][:4])
                while j<len(words) and j<i+6:
                    r=r|fitz.Rect(words[j][:4])
                    if words[j][4].endswith(']'): break
                    j+=1
                rects.append(fitz.Rect(r.x0-2,r.y0-2,r.x1+2,r.y1+2)); i=j+1; continue
            i+=1
        # captions containing process phrase
        d=page.get_text('dict')
        for b in d.get('blocks',[]):
            if b.get('type')!=0: continue
            txt=norm(' '.join(span.get('text','') for line in b.get('lines',[]) for span in line.get('spans',[])))
            if 'preserved intact from source page' in txt:
                m=re.search(r'Fig\. (\d+)\. (.*?) — (?:chart|image) preserved intact from source page \d+', txt)
                if m:
                    r=fitz.Rect(b['bbox']); r=fitz.Rect(r.x0-3,r.y0-3,r.x1+3,r.y1+3)
                    rects.append(r); captions.append((r,f'Fig. {m.group(1)}. {norm(m.group(2))}'))
    for r in rects:
        page.add_redact_annot(r, fill=(1,1,1))
    apply_redactions(page)
    draw_header_footer(page,pno)
    for r,text in captions:
        rc=page.insert_textbox(r,text,fontname='tiit',fontsize=8.5,align=1)
        if rc<0:
            page.insert_textbox(r,text,fontname='tiit',fontsize=7.4,align=1)
    return len(captions)

caption_cleaned=0
for idx in range(glossary_start-1, out.page_count):
    is_body = idx >= body_start-1
    caption_cleaned += clean_page(out[idx], idx+1, is_body)
    if (idx+1)%500==0: print('cleaned',idx+1,'of',out.page_count,flush=True)

# Bookmarks + metadata
new_toc=[[1,'Contents',4],[1,'List of Figures',4+cpages],[1,'Glossary',glossary_start]]
for lvl,title,page in sections:
    new_toc.append([lvl,title,body_start+(page-28)])
out.set_toc(new_toc)
out.set_metadata({'title':'Semantic Field Calculus','author':'Jacob L. Farmer · YOLO SNIPES','subject':'Resonance Intelligence and the Jacob Method','keywords':'SFC, Semantic Field Calculus, Jacob Method, Resonance Intelligence','creator':'','producer':''})
out.save(OUT,garbage=4,deflate=True)
out.close()

# Verification
ver=fitz.open(OUT)
imgs=0; xrefs=set(); phd=0; preserved=0; srcmark=0; eqnums=[]; fignums=[]
for p in ver:
    im=p.get_images(full=True); imgs+=len(im); xrefs.update(x[0] for x in im)
    t=p.get_text(); phd+=t.count('PhD / IEEE'); preserved+=t.lower().count('preserved intact'); srcmark+=t.count('[Source p.')
    eqnums += [int(x) for x in re.findall(r'\((\d{1,4})\)',t)]; fignums += [int(x) for x in re.findall(r'Fig\. (\d+)\.',t)]
# contact sheet: title, contents start, opening body pages, first p54 equivalent
from PIL import Image, ImageDraw
pages=[0,1,2,3,body_start-1,body_start,body_start+1,body_start+2,body_start+26]
imgs_list=[]
for pno in pages:
    pix=ver[pno].get_pixmap(matrix=fitz.Matrix(0.55,0.55),alpha=False)
    img=Image.frombytes('RGB',[pix.width,pix.height],pix.samples)
    label=Image.new('RGB',(img.width,24),'white'); d=ImageDraw.Draw(label); d.text((4,4),f'candidate p{pno+1}',fill='black')
    combo=Image.new('RGB',(img.width,img.height+24),'white'); combo.paste(label,(0,0)); combo.paste(img,(0,24)); imgs_list.append(combo)
cols=3; rows=(len(imgs_list)+cols-1)//cols; Wd=max(i.width for i in imgs_list); Hd=max(i.height for i in imgs_list)
sheet=Image.new('RGB',(cols*Wd,rows*Hd),'white')
for k,img in enumerate(imgs_list): sheet.paste(img,((k%cols)*Wd,(k//cols)*Hd))
contact=os.path.join(OUTDIR,'candidate-opening-contact.jpg'); sheet.save(contact,quality=88)

result={
 'output':OUT,'pages':ver.page_count,'bytes':os.path.getsize(OUT),'sha256':sha256(OUT),
 'body_start':body_start,'contents_pages':cpages,'lof_pages':lpages,'glossary_start':glossary_start,
 'chapters':len(chapters),'figure_titles_parsed':len(fig_titles),'figure_body_pages_mapped':len(fig_body_page),'figure_missing':missing,
 'captions_cleaned':caption_cleaned,'image_placements':imgs,'unique_image_xrefs':len(xrefs),
 'phd_ieee_count':phd,'preserved_intact_count':preserved,'source_marker_count':srcmark,
 'fig_label_max':max(fignums) if fignums else None,'eq_label_max':max(eqnums) if eqnums else None,'eq_labels_regex':len(eqnums),
 'metadata':ver.metadata,'contact_sheet':contact,
 'inputs':{p:{'pages':fitz.open(p).page_count,'bytes':os.path.getsize(p),'sha256':sha256(p)} for p in [SOURCE,FIRST,FINAL]},
 'media_inventory':{'figure_png_files':len(fig_files),'figure_png_bytes':sum(os.path.getsize(x) for x in fig_files),'content_events':dict(event_counts),'content_figure_kinds':dict(figkind_counts)},
}
json.dump(result,open(os.path.join(OUTDIR,'verification.json'),'w'),indent=2)
print(json.dumps(result,indent=2))
