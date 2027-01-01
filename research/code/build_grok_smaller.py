#!/usr/bin/env python3
import fitz, os, re, json, hashlib, html
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_RIGHT
from reportlab.platypus import BaseDocTemplate, PageTemplate, Frame, Paragraph, Table, TableStyle, PageBreak
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from PIL import Image, ImageDraw

HOME=os.path.expanduser('~')
SRC=os.path.join(HOME,'workspace/your_files/sfc-grok-2000-dec20-2026/SFC-Grok-2000-pages-dec20-2026.pdf')
METRICS=os.path.join(HOME,'workspace/your_files/sfc-grok-2000-dec20-2026/grok-chapter-metrics.json')
OUTDIR=os.path.join(HOME,'workspace/your_files/sfc-grok-smaller-dec20-2026')
os.makedirs(OUTDIR,exist_ok=True)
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

src=fitz.open(SRC)
assert src.page_count==2000
rows=json.load(open(METRICS))
by_token={}
for r in rows:
    tok=r['title'].split('.')[0]+'.'
    by_token[tok]=r

S={
 'head':ParagraphStyle('head',fontName='Times-Bold',fontSize=15,leading=19,textColor=NAVY,alignment=TA_CENTER,spaceAfter=12),
 'toc':ParagraphStyle('toc',fontName='Times',fontSize=9.6,leading=12.4,textColor=colors.black),
 'tocp':ParagraphStyle('tocp',fontName='Times',fontSize=9.6,leading=12.4,textColor=GRAY,alignment=TA_RIGHT),
 'note':ParagraphStyle('note',fontName='Times',fontSize=10.2,leading=14.5,textColor=colors.black,spaceAfter=7),
 'small':ParagraphStyle('small',fontName='Times',fontSize=8.3,leading=10.8,textColor=colors.black,spaceAfter=3),
}

def front_doc(path,start_page):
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
    return doc

def make_contents(path,entries,start_page):
    doc=front_doc(path,start_page)
    story=[Paragraph('CONTENTS',S['head'])]
    rows=[[Paragraph(html.escape(label),S['toc']),Paragraph(str(page),S['tocp'])] for label,page in entries]
    t=Table(rows,colWidths=[W-2*inch-42,42],repeatRows=0)
    t.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),0),('RIGHTPADDING',(0,0),(-1,-1),0),('TOPPADDING',(0,0),(-1,-1),1.2),('BOTTOMPADDING',(0,0),(-1,-1),1.2)]))
    story.append(t); doc.build(story)
    d=fitz.open(path); n=d.page_count; d.close(); return n

def make_note(path,start_page,n_pages,edition_name,target_pages,selected_rows,omitted_count):
    if n_pages<=0: return 0
    doc=front_doc(path,start_page)
    story=[Paragraph('GROK EDITION NOTE',S['head'])]
    story.append(Paragraph(html.escape(f'This is the {edition_name} of Semantic Field Calculus by Jacob L. Farmer, prepared for Grok processing at {target_pages} pages. The full 2,298-page candidate and the 2,000-page Grok edition remain unchanged.'),S['note']))
    story.append(Paragraph(html.escape('Selection rule: keep the SFC framework, symbology, formalization, quantitative emergence chapters, credibility analysis, synthesis, glossary, and NIST citation record. Omit lower-priority audits, search-result chapters, career/policy expansions, music chapters, and repeated stakeholder notices in this smaller processing file. No retained SFC concept was rewritten; retained equations and figures remain as visual units.'),S['note']))
    story.append(Paragraph(html.escape(f'Retained chapters: {len(selected_rows)}. Omitted chapters from the 2,000-page Grok edition: {omitted_count}. Omission notes from the 2,000-page edition remain on retained boundary pages. Treat omitted chapters as outside this processing file, not as disproven or withdrawn.'),S['note']))
    story.append(Paragraph('Retained chapter list',S['head']))
    # split retained list across remaining note pages
    titles=[r['title'] for r in selected_rows]
    # first note page already has intro; put first chunk here, rest on later pages
    chunk=18
    for i in range(0,len(titles),chunk):
        if i>0:
            story.append(PageBreak())
            story.append(Paragraph('RETAINED CHAPTERS, CONTINUED',S['head']))
        for t in titles[i:i+chunk]:
            story.append(Paragraph(html.escape(t),S['small']))
    # pad with processing guidance pages if needed
    # Count pages by building once is complex; add guidance until story likely fills n_pages via explicit breaks if titles short.
    # Essentials has 13 titles (one chunk). Add guidance pages.
    guidance=[
        'Processing guidance: cite this edition by its printed page numbers. Separate Jacob Farmer SFC concepts from records, citations, and later commentary. Flag undefined terms and metric conflicts instead of smoothing them over.',
        'Processing guidance: when an omission note appears, do not reconstruct the omitted third-party text. Use the retained citation, chapter framing, and SFC chapters as the evidence base.',
        'Processing guidance: equations and figures are visual units. If a symbol is unclear in text extraction, say so and rely on the surrounding retained prose, glossary, and chapter context rather than inventing a symbol.',
    ]
    gi=0
    # Estimate current pages: 1 + extra title chunks. Add breaks until reaching n_pages.
    est_pages=1+max(0,(len(titles)-1)//chunk)
    while est_pages<n_pages and gi<len(guidance):
        story.append(PageBreak())
        story.append(Paragraph('PROCESSING GUIDANCE',S['head']))
        story.append(Paragraph(html.escape(guidance[gi]),S['note']))
        gi+=1; est_pages+=1
    doc.build(story)
    d=fitz.open(path); n=d.page_count; d.close(); return n

def draw_header_footer(page,pno):
    page.insert_text((72,47),'SEMANTIC FIELD CALCULUS',fontname='hebo',fontsize=6.8,color=(0.29,0.33,0.39))
    right='Jacob L. Farmer'; tw=fitz.get_text_length(right,fontname='hebo',fontsize=6.8)
    page.insert_text((540-tw,47),right,fontname='hebo',fontsize=6.8,color=(0.29,0.33,0.39))
    shape=page.new_shape(); shape.draw_line(fitz.Point(72,55),fitz.Point(540,55)); shape.finish(color=(0.85,0.87,0.90),width=0.6); shape.commit()
    s=str(pno); tw=fitz.get_text_length(s,fontname='tiro',fontsize=9)
    page.insert_text(((612-tw)/2,768),s,fontname='tiro',fontsize=9,color=(0,0,0))

def verify(path,sample_pages):
    doc=fitz.open(path)
    imgs=0; xrefs=set(); phd=0; srcmark=0; preserved=0; eq=[]; fig=[]; words=0
    for p in doc:
        im=p.get_images(full=True); imgs+=len(im); xrefs.update(x[0] for x in im)
        t=p.get_text(); words+=len(t.split()); phd+=t.count('PhD / IEEE'); srcmark+=t.count('[Source p.'); preserved+=norm(t).lower().count('preserved intact')
        eq += [int(x) for x in re.findall(r'\((\d{1,4})\)',t)]; fig += [int(x) for x in re.findall(r'Fig\. (\d+)\.',t)]
    imgs_list=[]
    for pno in sample_pages:
        if 1<=pno<=doc.page_count:
            pix=doc[pno-1].get_pixmap(matrix=fitz.Matrix(0.55,0.55),alpha=False)
            img=Image.frombytes('RGB',[pix.width,pix.height],pix.samples)
            label=Image.new('RGB',(img.width,24),'white'); d=ImageDraw.Draw(label); d.text((4,4),f'p{pno}',fill='black')
            combo=Image.new('RGB',(img.width,img.height+24),'white'); combo.paste(label,(0,0)); combo.paste(img,(0,24)); imgs_list.append(combo)
    contact=None
    if imgs_list:
        cols=3; rowsn=(len(imgs_list)+cols-1)//cols; Wd=max(i.width for i in imgs_list); Hd=max(i.height for i in imgs_list)
        sheet=Image.new('RGB',(cols*Wd,rowsn*Hd),'white')
        for k,img in enumerate(imgs_list): sheet.paste(img,((k%cols)*Wd,(k//cols)*Hd))
        contact=path.replace('.pdf','-contact.jpg'); sheet.save(contact,quality=88)
    return {'path':path,'pages':doc.page_count,'bytes':os.path.getsize(path),'sha256':sha256(path),'words':words,'image_placements':imgs,'unique_image_xrefs':len(xrefs),'phd_ieee_count':phd,'source_marker_count':srcmark,'preserved_intact_normalized_count':preserved,'fig_label_max':max(fig) if fig else None,'fig_label_count':len(fig),'eq_label_max':max(eq) if eq else None,'eq_labels_regex':len(eq),'metadata':doc.metadata,'contact_sheet':contact}

results={}

# 1) Split pack: four exact 500-page parts from the 2,000-page Grok edition.
split_dir=os.path.join(OUTDIR,'split-4x500'); os.makedirs(split_dir,exist_ok=True)
src_toc=src.get_toc()
split_results=[]
for part in range(4):
    a=part*500+1; b=a+499
    out=fitz.open(); out.insert_pdf(src,from_page=a-1,to_page=b-1)
    toc=[[1,f'Part {part+1} of 4 — Grok pages {a}–{b}',1]]
    prev_lvl=1
    for lvl,title,page in src_toc:
        if a<=page<=b:
            nl=max(1,min(lvl,prev_lvl+1))
            toc.append([nl,title,page-a+1]); prev_lvl=nl
    out.set_toc(toc)
    out.set_metadata({'title':'Semantic Field Calculus','author':'Jacob L. Farmer · YOLO SNIPES','subject':f'Grok processing edition part {part+1} of 4, pages {a}-{b} of 2000','keywords':'SFC, Semantic Field Calculus, Jacob Method, Resonance Intelligence, Grok edition','creator':'','producer':''})
    path=os.path.join(split_dir,f'SFC-Grok-part-{part+1}-of-4-pages-{a}-{b}.pdf')
    out.save(path,garbage=4,deflate=True); out.close()
    v=verify(path,[1,2,250,500]); v['part']=part+1; v['source_pages']=[a,b]; split_results.append(v)
results['split_4x500']=split_results

# 2) Core and essentials selections (Grok-2000 chapter tokens).
CORE_TOKENS=['I.','II.','III.','XXXIII.','XLIII.','XLVIII.','LIII.','LIV.','LVI.','LXI.','LXIII.','LXVII.','LXVIII.','LXIX.','LXX.','LXXII.','LXXIII.','LXXV.','LXXXIII.','LXXXIV.','LXXXV.','XCV.','XCVI.','XCVII.','CI.','CXV.']
ESS_TOKENS=['I.','III.','XXXIII.','XLVIII.','LIII.','LIV.','LXI.','LXX.','LXXIII.','XCV.','XCVI.','LXXV.','CXV.']

def build_selected(name,tokens,target_pages,out_name):
    selected=[by_token[t] for t in tokens]
    selected_sorted=sorted(selected,key=lambda r:r['start'])
    body_pages=[]
    for r in selected_sorted:
        body_pages.extend(range(r['start'],r['end']+1))
    body_pages=sorted(set(body_pages))
    front_pages=10
    assert len(body_pages)==target_pages-front_pages, (name,len(body_pages),target_pages-front_pages)
    body_start=front_pages+1
    src_to_new={p:body_start+i for i,p in enumerate(body_pages)}
    entries=[(r['title'],src_to_new[r['start']]) for r in selected_sorted]
    contents_path=os.path.join(OUTDIR,f'_contents_{name}.pdf')
    contents_pages=make_contents(contents_path,entries,4)
    note_pages=4-contents_pages
    assert note_pages>=0, (name,contents_pages)
    note_path=os.path.join(OUTDIR,f'_note_{name}.pdf')
    omitted_count=len(rows)-len(selected_sorted)
    actual_note=make_note(note_path,4+contents_pages,note_pages,name,target_pages,selected_sorted,omitted_count) if note_pages else 0
    assert actual_note==note_pages, (name,actual_note,note_pages)
    glossary_start=3+contents_pages+note_pages+1
    assert glossary_start==8
    out=fitz.open()
    out.insert_pdf(src,from_page=0,to_page=2)  # title/notice/abstract
    c=fitz.open(contents_path); out.insert_pdf(c); c.close()
    if note_pages:
        n=fitz.open(note_path); out.insert_pdf(n); n.close()
    out.insert_pdf(src,from_page=7,to_page=9)  # Grok glossary pp.8-10
    # contiguous body runs
    runs=[]; start=prev=body_pages[0]
    for p in body_pages[1:]:
        if p==prev+1: prev=p
        else: runs.append((start,prev)); start=prev=p
    runs.append((start,prev))
    for a,b in runs:
        out.insert_pdf(src,from_page=a-1,to_page=b-1)
    assert out.page_count==target_pages, (name,out.page_count)
    # redraw header + page number only; preserve Grok omission footer notes
    for idx in range(glossary_start-1,out.page_count):
        page=out[idx]; new_pno=idx+1
        page.add_redact_annot(fitz.Rect(0,0,612,62),fill=(1,1,1))
        page.add_redact_annot(fitz.Rect(280,760,332,790),fill=(1,1,1))
        try: page.apply_redactions(images=getattr(fitz,'PDF_REDACT_IMAGE_NONE',0))
        except TypeError: page.apply_redactions()
        draw_header_footer(page,new_pno)
    # bookmarks
    toc=[[1,'Contents',4]]
    if note_pages: toc.append([1,'Grok Edition Note',4+contents_pages])
    toc.append([1,'Glossary',glossary_start])
    selected_ranges=[(r['start'],r['end']) for r in selected_sorted]
    for lvl,title,page in src_toc:
        if page<11: continue
        if any(a<=page<=b for a,b in selected_ranges):
            toc.append([lvl,title,src_to_new[page]])
    out.set_toc(toc)
    out.set_metadata({'title':'Semantic Field Calculus','author':'Jacob L. Farmer · YOLO SNIPES','subject':f'Grok {name} processing edition, {target_pages} pages','keywords':'SFC, Semantic Field Calculus, Jacob Method, Resonance Intelligence, Grok edition','creator':'','producer':''})
    path=os.path.join(OUTDIR,out_name)
    out.save(path,garbage=4,deflate=True); out.close()
    samples=[1,4,glossary_start,body_start,body_start+2]+[src_to_new[r['start']] for r in selected_sorted[::max(1,len(selected_sorted)//4)]][:4]
    v=verify(path,samples)
    v.update({'edition':name,'target_pages':target_pages,'body_pages':len(body_pages),'contents_pages':contents_pages,'note_pages':note_pages,'glossary_start':glossary_start,'body_start':body_start,'selected_chapters':[{'token':r['title'].split('.')[0]+'.','title':r['title'],'grok2000_pages':[r['start'],r['end']],'pages':r['pages'],'new_start':src_to_new[r['start']]} for r in selected_sorted],'omitted_chapters_count':omitted_count})
    return v

results['core_1000']=build_selected('core 1,000-page',CORE_TOKENS,1000,'SFC-Grok-core-1000-pages-dec20-2026.pdf')
results['essentials_500']=build_selected('essentials 500-page',ESS_TOKENS,500,'SFC-Grok-essentials-500-pages-dec20-2026.pdf')

json.dump(results,open(os.path.join(OUTDIR,'grok-smaller-verification.json'),'w'),indent=2)
print(json.dumps(results,indent=2))
