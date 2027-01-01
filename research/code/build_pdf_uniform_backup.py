#!/usr/bin/env python3
import json, os, re, html
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
                                PageBreak, Image, KeepTogether, ListFlowable, ListItem,
                                Preformatted, HRFlowable)
from reportlab.platypus.tableofcontents import TableOfContents
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.pdfmetrics import registerFontFamily

OUTDIR='~/workspace/your_files/sfc-reformat'
CONTENT=os.path.join(OUTDIR,'content.json')
OUT=os.path.join(OUTDIR,'SFC-reformatted-uniform.pdf')

# Fonts
pdfmetrics.registerFont(TTFont('NotoSerif','/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf'))
pdfmetrics.registerFont(TTFont('NotoSerif-Bold','/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf'))
pdfmetrics.registerFont(TTFont('NotoSerif-Italic','/usr/share/fonts/truetype/noto/NotoSerif-Italic.ttf'))
pdfmetrics.registerFont(TTFont('NotoSerif-BoldItalic','/usr/share/fonts/truetype/noto/NotoSerif-BoldItalic.ttf'))
pdfmetrics.registerFont(TTFont('NotoSans','/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf'))
pdfmetrics.registerFont(TTFont('NotoSans-Bold','/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf'))
pdfmetrics.registerFont(TTFont('NotoSans-Italic','/usr/share/fonts/truetype/noto/NotoSans-Italic.ttf'))
pdfmetrics.registerFont(TTFont('DejaVuSansMono','/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'))
registerFontFamily('NotoSerif',normal='NotoSerif',bold='NotoSerif-Bold',italic='NotoSerif-Italic',boldItalic='NotoSerif-BoldItalic')
registerFontFamily('NotoSans',normal='NotoSans',bold='NotoSans-Bold',italic='NotoSans-Italic',boldItalic='NotoSans-Bold')

W,H=A4
NAVY=colors.HexColor('#14213D'); ACCENT=colors.HexColor('#8C6A2F'); GRAY=colors.HexColor('#5A6573'); LIGHT=colors.HexColor('#EEF1F5')

styles={
 'body':ParagraphStyle('body',fontName='NotoSerif',fontSize=10.4,leading=14.6,alignment=TA_JUSTIFY,spaceAfter=5,hyphenationLang='en_GB'),
 'chapter':ParagraphStyle('chapter',fontName='NotoSans-Bold',fontSize=19,leading=23,textColor=NAVY,spaceBefore=10,spaceAfter=12,keepWithNext=1),
 'section':ParagraphStyle('section',fontName='NotoSans-Bold',fontSize=13.2,leading=16.5,textColor=NAVY,spaceBefore=12,spaceAfter=6,keepWithNext=1),
 'subsection':ParagraphStyle('subsection',fontName='NotoSans-Bold',fontSize=11.2,leading=14,textColor=colors.HexColor('#24344E'),spaceBefore=9,spaceAfter=4,keepWithNext=1),
 'list':ParagraphStyle('list',fontName='NotoSerif',fontSize=10.2,leading=14,leftIndent=14,firstLineIndent=0,spaceAfter=3,alignment=TA_LEFT),
 'code':ParagraphStyle('code',fontName='DejaVuSansMono',fontSize=7.6,leading=9.6,leftIndent=8,spaceAfter=6,textColor=colors.HexColor('#1F2937')),
 'source':ParagraphStyle('source',fontName='NotoSans',fontSize=6.8,leading=8,textColor=GRAY,alignment=TA_LEFT,spaceBefore=7,spaceAfter=2),
 'caption':ParagraphStyle('caption',fontName='NotoSans-Italic',fontSize=8.2,leading=10.5,textColor=GRAY,alignment=TA_CENTER,spaceBefore=3,spaceAfter=8),
 'coverTitle':ParagraphStyle('coverTitle',fontName='NotoSans-Bold',fontSize=30,leading=34,textColor=colors.white,alignment=TA_LEFT),
 'coverSub':ParagraphStyle('coverSub',fontName='NotoSans',fontSize=15,leading=20,textColor=colors.HexColor('#D7E3F4'),alignment=TA_LEFT),
 'coverBody':ParagraphStyle('coverBody',fontName='NotoSans',fontSize=10.5,leading=15,textColor=colors.white,alignment=TA_LEFT),
 'toc1':ParagraphStyle('toc1',fontName='NotoSans-Bold',fontSize=10.5,leading=15,textColor=NAVY,leftIndent=0),
 'toc2':ParagraphStyle('toc2',fontName='NotoSans',fontSize=9.2,leading=12.5,textColor=GRAY,leftIndent=14),
}

def esc(t):
    t=html.escape(t or '')
    # preserve simple emphasis markers minimally: **bold** -> <b>
    t=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',t)
    return t

def header_footer(canvas,doc):
    canvas.saveState()
    if doc.page>2:
        canvas.setFont('NotoSans',7); canvas.setFillColor(GRAY)
        canvas.drawString(18*mm,H-13*mm,'SEMANTIC FIELD CALCULUS')
        canvas.drawRightString(W-18*mm,H-13*mm,'Uniform Reformatted Edition')
        canvas.setStrokeColor(LIGHT); canvas.line(18*mm,H-15*mm,W-18*mm,H-15*mm)
        canvas.drawCentredString(W/2,12*mm,str(doc.page))
    canvas.restoreState()

def cover_footer(canvas,doc):
    canvas.saveState(); canvas.setFillColor(NAVY); canvas.rect(0,0,W,H,stroke=0,fill=1); canvas.restoreState()

class Doc(BaseDocTemplate):
    def afterFlowable(self, flowable):
        if isinstance(flowable, Paragraph):
            style=flowable.style.name
            if style in ('chapter','section'):
                text=flowable.getPlainText()
                level=0 if style=='chapter' else 1
                key=f'{style}-{abs(hash(text))%10**10}-{self.page}'
                self.canv.bookmarkPage(key)
                self.canv.addOutlineEntry(text[:120],key,level=level,closed=False)
                self.notify('TOCEntry',(level,text,self.page,key))

content=json.load(open(CONTENT))
story=[]
# Cover (built as flowables on cover template)
story.append(Spacer(1,42*mm))
story.append(Paragraph('SEMANTIC FIELD<br/>CALCULUS',styles['coverTitle']))
story.append(Spacer(1,8*mm))
story.append(Paragraph('Uniform Reformatted Edition',styles['coverSub']))
story.append(Spacer(1,14*mm))
story.append(Paragraph('Fonts, text size, margins, headings, and page flow standardized throughout. Charts, tables, equations, and figures are kept intact as whole visual units and are not split by page breaks. No source content is pruned; source-page markers preserve traceability to the original 2,607-page PDF.',styles['coverBody']))
story.append(Spacer(1,12*mm))
story.append(Paragraph('Jacob · YOLO SNIPES',styles['coverBody']))
story.append(PageBreak())
# Contents
story.append(Paragraph('Contents',styles['chapter']))
toc=TableOfContents(); toc.levelStyles=[styles['toc1'],styles['toc2']]; toc.dotsMinLevel=0
story.append(toc)
story.append(PageBreak())

frame_w=W-36*mm; frame_h=H-34*mm
fig_count=0
for pdata in content:
    story.append(Paragraph(f'SOURCE PAGE {pdata["page"]}',styles['source']))
    pending_list=[]
    def flush_list():
        global pending_list
        if pending_list:
            items=[ListItem(Paragraph(esc(x),styles['list']),leftIndent=14) for x in pending_list]
            story.append(ListFlowable(items,bulletType='bullet',start='•',leftIndent=14,bulletFontSize=8))
            pending_list=[]
    # Merge line-blocks into real paragraphs: consecutive paras close together on the source page are one paragraph.
    merged_events=[]; buf=None
    for e in pdata['events']:
        if e['kind']=='para':
            if buf is not None and e['y']-buf['last_y']<32:
                buf['text']=(buf['text'].rstrip()+' '+e['text'].strip()).strip(); buf['last_y']=e['y']
            else:
                if buf is not None: merged_events.append(buf)
                buf={'y':e['y'],'kind':'para','text':e['text'],'page':e['page'],'last_y':e['y']}
        else:
            if buf is not None: merged_events.append(buf); buf=None
            merged_events.append(e)
    if buf is not None: merged_events.append(buf)
    for e in merged_events:
        kind=e['kind']
        if kind=='list':
            # Lettered/numbered mini-headings are headings, not bullets.
            if re.match(r'^([A-Z]\.|[IVX]+\.)\s+[A-Z]', e['text']) and len(e['text'])<110:
                flush_list(); story.append(Paragraph(esc(e['text']),styles['subsection'])); continue
            txt=re.sub(r'^([•\-–—*]|\d+[.)]|[A-Za-z][.)])\s+','',e['text'])
            pending_list.append(txt); continue
        flush_list()
        if kind=='chapter':
            # Avoid a blank page for every chapter: start new page only if previous content exists and heading is major
            story.append(Paragraph(esc(e['text']),styles['chapter']))
            story.append(HRFlowable(width='100%',thickness=0.7,color=ACCENT,spaceAfter=8,spaceBefore=0))
        elif kind=='section':
            story.append(Paragraph(esc(e['text']),styles['section']))
        elif kind=='subsection':
            story.append(Paragraph(esc(e['text']),styles['subsection']))
        elif kind=='code':
            txt=e['text']
            # wrap long code lines manually
            wrapped=[]
            for line in txt.split('\n'):
                while len(line)>105:
                    wrapped.append(line[:105]); line=line[105:]
                wrapped.append(line)
            story.append(Preformatted('\n'.join(wrapped),styles['code']))
        elif kind=='figure':
            fig_count+=1
            iw,ih=e['w'],e['h']
            maxw=frame_w; maxh=frame_h-18*mm
            scale=min(maxw/iw, maxh/ih)
            # never upscale tiny math too much
            if e.get('figkind')=='math': scale=min(scale,1.15)
            img=Image(e['file'],width=iw*scale,height=ih*scale)
            img.hAlign='CENTER'
            if e.get('figkind')=='math':
                story.append(KeepTogether([img,Spacer(1,4)]))
            else:
                cap=f"Figure {fig_count} · {e.get('figkind','figure')} preserved intact from source page {e['page']}" + (f" · stitched across {e['parts']} source pages" if e.get('parts',1)>1 else '')
                story.append(KeepTogether([img,Paragraph(cap,styles['caption'])]))
        else:
            story.append(Paragraph(esc(e['text']),styles['body']))
    flush_list()

doc=Doc(OUT,pagesize=A4,leftMargin=18*mm,rightMargin=18*mm,topMargin=18*mm,bottomMargin=16*mm,
        title='Semantic Field Calculus — Uniform Reformatted Edition',author='Jacob · YOLO SNIPES',
        subject='Uniform reformatted edition with intact charts, tables, equations, and figures',keywords='SFC, Semantic Field Calculus, Jacob Method')
cover_frame=Frame(18*mm,16*mm,W-36*mm,H-32*mm,id='cover')
normal_frame=Frame(18*mm,16*mm,W-36*mm,H-34*mm,id='normal')
doc.addPageTemplates([PageTemplate(id='Cover',frames=[cover_frame],onPage=cover_footer),PageTemplate(id='Body',frames=[normal_frame],onPage=header_footer)])
# switch after cover: insert NextPageTemplate via story manipulation
from reportlab.platypus import NextPageTemplate
story.insert(6,NextPageTemplate('Body'))
doc.multiBuild(story)
print(OUT, os.path.getsize(OUT), 'figures', fig_count)
