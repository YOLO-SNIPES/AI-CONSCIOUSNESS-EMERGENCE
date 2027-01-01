#!/usr/bin/env python3
import fitz, os, re, html, json, math
from collections import Counter, defaultdict
from PIL import Image

SRC='~/workspace/user/files/SFC_261115_122930_0_pkko.PDF'
OUTDIR='~/workspace/your_files/sfc-reformat'
FIGDIR=os.path.join(OUTDIR,'figures')
os.makedirs(FIGDIR,exist_ok=True)
doc=fitz.open(SRC)
PAGE_W, PAGE_H = 595.28, 841.89

MATH_CHARS=set('∑∫√≤≥≠≈∞∂∇∈∉⊂⊃∪∩→←↔⇒⇔±×÷·⋅αβγδεζηθικλμνξπρστυφχψωΓΔΘΛΞΠΣΦΨΩ')
MATH_FONT_HINTS=('CMR','CMMI','CMSY','CMEX','Math','Symbol','Type3','KaTeX')

def rect_area(r): return max(0,r.x1-r.x0)*max(0,r.y1-r.y0)
def rect_union(a,b): return fitz.Rect(min(a.x0,b.x0),min(a.y0,b.y0),max(a.x1,b.x1),max(a.y1,b.y1))
def rect_overlap(a,b):
    x=max(0,min(a.x1,b.x1)-max(a.x0,b.x0)); y=max(0,min(a.y1,b.y1)-max(a.y0,b.y0)); return x*y
def center_inside(r,b):
    cx=(b.x0+b.x1)/2; cy=(b.y0+b.y1)/2
    return r.x0<=cx<=r.x1 and r.y0<=cy<=r.y1

def cluster_rects(rects, pad=8):
    rects=[fitz.Rect(r) for r in rects if rect_area(r)>20]
    changed=True
    while changed:
        changed=False; out=[]
        for r in rects:
            merged=False
            for i,o in enumerate(out):
                exp=fitz.Rect(o.x0-pad,o.y0-pad,o.x1+pad,o.y1+pad)
                if rect_overlap(exp,r)>0 or exp.intersects(r):
                    out[i]=rect_union(o,r); merged=True; changed=True; break
            if not merged: out.append(r)
        rects=out
    return rects

def page_blocks(page):
    d=page.get_text('dict')
    blocks=[]
    for b in d['blocks']:
        if b.get('type')!=0: continue
        lines=[]; fonts=[]; sizes=[]; line_boxes=[]
        for l in b['lines']:
            txt=''.join(s['text'] for s in l['spans'])
            if txt.strip():
                lines.append(txt.rstrip()); line_boxes.append(fitz.Rect(l['bbox']))
                for s in l['spans']:
                    fonts.append(s['font']); sizes.append(s['size'])
        if not lines: continue
        text='\n'.join(lines).strip()
        if not text: continue
        blocks.append({
            'bbox':fitz.Rect(b['bbox']), 'lines':lines, 'line_boxes':line_boxes, 'text':text,
            'fonts':fonts, 'maxsize':max(sizes) if sizes else 10,
            'avgsize':sum(sizes)/len(sizes) if sizes else 10,
        })
    # reading order: detect two columns by block centers, but never drop middle blocks
    if len(blocks)>=6:
        left=[b for b in blocks if (b['bbox'].x0+b['bbox'].x1)/2 < PAGE_W/2]
        right=[b for b in blocks if (b['bbox'].x0+b['bbox'].x1)/2 >= PAGE_W/2]
        # Only use column order when both sides have several narrow blocks; otherwise y-order is safer.
        narrow_left=sum(1 for b in left if (b['bbox'].x1-b['bbox'].x0)<PAGE_W*0.46)
        narrow_right=sum(1 for b in right if (b['bbox'].x1-b['bbox'].x0)<PAGE_W*0.46)
        if narrow_left>=3 and narrow_right>=3:
            return sorted(left,key=lambda b:(b['bbox'].y0,b['bbox'].x0))+sorted(right,key=lambda b:(b['bbox'].y0,b['bbox'].x0))
    return sorted(blocks,key=lambda b:(round(b['bbox'].y0/8), b['bbox'].x0))

def math_score(block):
    t=block['text']; score=0
    score += sum(1 for ch in t if ch in MATH_CHARS)*3
    score += sum(1 for f in block['fonts'] if any(h in f for h in MATH_FONT_HINTS))*0.4
    alpha=sum(ch.isalpha() for ch in t); total=max(1,len(t))
    if alpha/total < 0.45 and len(t)<220: score += 4
    if re.search(r'[=<>]\s*[^ ]{0,3}$', t) and len(t)<160: score += 2
    if re.search(r'\b(softmax|argmin|argmax|integral|sum_|prod_)\b', t, re.I): score += 2
    return score

def visual_regions(page, blocks):
    regions=[]
    page_area=PAGE_W*PAGE_H
    page_text_len=len(page.get_text().strip())
    # images
    try:
        for img in page.get_images(full=True):
            xref=img[0]
            for r in page.get_image_rects(xref):
                r=fitz.Rect(r)
                if rect_area(r)<=2500: continue
                # Keep full-page scans only when the page has little/no extractable text.
                if rect_area(r)>0.55*page_area and page_text_len>=80: continue
                regions.append(('image',r))
    except Exception:
        pass
    # drawings: charts/tables only. Ignore page backgrounds, cards, and UI boxes.
    draw_rects=[]; hlines=0; vlines=0
    try:
        for dr in page.get_drawings():
            r=fitz.Rect(dr['rect']); w=r.x1-r.x0; h=r.y1-r.y0
            if rect_area(r)>0.35*page_area: continue
            if w>0.92*PAGE_W and h>0.45*PAGE_H: continue
            if rect_area(r)>60:
                draw_rects.append(r)
                if w>40 and h<3: hlines+=1
                if h>40 and w<3: vlines+=1
    except Exception:
        pass
    for r in cluster_rects(draw_rects,pad=4):
        w=r.x1-r.x0; h=r.y1-r.y0; area=rect_area(r)
        if area>0.40*page_area: continue
        # A chart/table cluster should look like a grid, axes, bars, or dense vector art — not a text card.
        dense = area>9000 and w>110 and h>45
        grid = (hlines>=3 and vlines>=2)
        if dense or grid:
            # reject clusters that are mostly text with only a border: require drawings inside, not just one big rect
            inner=[d for d in draw_rects if rect_overlap(r,d)>0.5*rect_area(d)]
            if len(inner)>=5 or grid:
                regions.append(('chart',r))
    # math blocks as visual regions: cluster nearby equation fragments so formulas stay whole
    math_rects=[]
    for b in blocks:
        fonts=' '.join(b['fonts'])
        if (math_score(b)>=4 or 'KaTeX' in fonts) and len(b['text'])<700:
            r=fitz.Rect(b['bbox']); r.x0=max(24,r.x0-10); r.x1=min(PAGE_W-24,r.x1+10); r.y0=max(24,r.y0-12); r.y1=min(PAGE_H-24,r.y1+12)
            math_rects.append(r)
    for r in cluster_rects(math_rects,pad=16):
        if (r.x1-r.x0)>45 and (r.y1-r.y0)>16:
            # Expand equation clusters vertically so superscripts, fractions, and descenders are not clipped.
            vpad=max(10,0.22*(r.y1-r.y0)); r.y0=max(24,r.y0-vpad); r.y1=min(PAGE_H-24,r.y1+vpad)
            # Expand wide equation clusters to the text column so edge words/symbols are not clipped.
            if (r.x1-r.x0)>70:
                r.x0=42; r.x1=PAGE_W-42; r.y0=max(24,r.y0-6); r.y1=min(PAGE_H-24,r.y1+6)
            # Clip vertical expansion at midpoints to neighboring prose blocks so adjacent lines are not duplicated inside the crop.
            for b in blocks:
                bb=b['bbox']
                if bb.x1<r.x0 or bb.x0>r.x1: continue
                if bb.y1<=r.y0+2:
                    r.y0=max(r.y0,(bb.y1+r.y0)/2)
                elif bb.y0>=r.y1-2:
                    r.y1=min(r.y1,(bb.y0+r.y1)/2)
            regions.append(('math',r))
    # merge overlaps only when the union stays figure-sized
    merged=[]
    for kind,r in regions:
        placed=False
        for i,(k,o) in enumerate(merged):
            u=rect_union(o,r)
            if rect_area(u)>0.48*page_area: continue
            if rect_overlap(o,r) > 0.25*min(rect_area(o),rect_area(r)) or o.intersects(r):
                merged[i]=(k if k in ('chart','image') else kind, u); placed=True; break
        if not placed: merged.append((kind,r))
    out=[]
    for kind,r in merged:
        if (r.x1-r.x0)>70 and (r.y1-r.y0)>24 and rect_area(r)<=0.55*page_area:
            out.append((kind,r))
    return sorted(out,key=lambda x:x[1].y0)

# Collect page data
pages=[]
for i,page in enumerate(doc):
    blocks=page_blocks(page)
    regs=visual_regions(page,blocks)
    pages.append({'num':i+1,'blocks':blocks,'regions':regs})
    if (i+1)%250==0: print('extracted',i+1)

# Stitch visual regions across page breaks when they touch bottom/top and overlap x
figures=[]  # each: {'parts':[(pageidx,rect)], 'kind':str, 'y':float, 'page':int}
open_fig=None
for pi,pdata in enumerate(pages):
    for kind,r in pdata['regions']:
        touches_bottom = r.y1 > PAGE_H-70
        touches_top = r.y0 < 80
        if open_fig and touches_top:
            prev_page, prev_r = open_fig['parts'][-1]
            xoverlap=max(0,min(prev_r.x1,r.x1)-max(prev_r.x0,r.x0))
            if pi==prev_page+1 and xoverlap>0.45*min(prev_r.x1-prev_r.x0, r.x1-r.x0):
                open_fig['parts'].append((pi,r))
                if not touches_bottom: open_fig=None
                continue
        fig={'parts':[(pi,r)],'kind':kind,'y':r.y0,'page':pi}
        figures.append(fig)
        open_fig=fig if touches_bottom else None

print('figures',len(figures),'stitched',sum(1 for f in figures if len(f['parts'])>1))
# Render figures
for idx,fig in enumerate(figures):
    imgs=[]
    for pi,r in fig['parts']:
        page=doc[pi]
        xpad=6 if fig['kind']=='math' else 8
        ypad=2 if fig['kind']=='math' else 10
        clip=fitz.Rect(max(0,r.x0-xpad),max(0,r.y0-ypad),min(PAGE_W,r.x1+xpad),min(PAGE_H,r.y1+ypad))
        pix=page.get_pixmap(matrix=fitz.Matrix(2,2),clip=clip,alpha=False)
        fn=os.path.join(FIGDIR,f'fig-{idx:04d}-p{pi+1}.png'); pix.save(fn); imgs.append(fn)
    if len(imgs)==1:
        fig['file']=imgs[0]
    else:
        pil=[Image.open(x).convert('RGB') for x in imgs]
        w=max(im.width for im in pil); h=sum(im.height for im in pil)+8*(len(pil)-1)
        canvas=Image.new('RGB',(w,h),'white'); y=0
        for im in pil:
            canvas.paste(im,(0,y)); y+=im.height+8
        fn=os.path.join(FIGDIR,f'fig-{idx:04d}-stitched.png'); canvas.save(fn); fig['file']=fn
    with Image.open(fig['file']) as im:
        fig['w'],fig['h']=im.size

# Map figures to insertion page/y (first part)
fig_by_page=defaultdict(list)
for fig in figures: fig_by_page[fig['page']].append(fig)

# Build content JSON for builder
def clean_text(t):
    t=t.replace('\u00ad','')
    t=re.sub(r'-\n(?=[a-z])','',t)
    t=t.replace('\n',' ')
    t=re.sub(r'\s+',' ',t).strip()
    return t

def classify(block, first_on_page=False):
    t=clean_text(block['text'])
    maxsize=block['maxsize']; fonts=' '.join(block['fonts']); y=block['bbox'].y0
    mono = fonts.count('Mono')>=max(1,len(block['fonts'])//2)
    if mono and len(t)>40: return 'code'
    is_time=bool(re.fullmatch(r'\d{1,2}:\d{2}\s*(AM|PM)?',t,re.I))
    is_ui=t.strip().lower() in {'google gemini','show standard path (toggle)','simulation logic:','attention mechanism'}
    # Chapters: only true document starts near the top, title-like, not chat/UI furniture.
    if first_on_page and y<155 and maxsize>=15.2 and 16<=len(t)<=170 and not is_time and not is_ui:
        if not re.search(r'[.!?]$',t) or len(t)>45:
            return 'chapter'
    if maxsize>=13.0 and 8<=len(t)<=180 and not is_time: return 'section'
    if maxsize>=11.5 and 8<=len(t)<=150 and ('Bold' in fonts or maxsize>=12.0): return 'subsection'
    if re.match(r'^([•\-–—*]|\d+[.)]|[A-Za-z][.)])\s+', t): return 'list'
    return 'para'

content=[]
for pi,pdata in enumerate(pages):
    events=[]
    regs=[r for _,r in pdata['regions']]
    first_text=True
    for b in pdata['blocks']:
        # suppress text inside visual regions (chart labels/equations preserved in figure)
        inside=False
        for r in regs:
            if rect_area(r)>0.55*PAGE_W*PAGE_H: continue
            if center_inside(r,b['bbox']) and rect_overlap(r,b['bbox'])>0.55*rect_area(b['bbox']):
                inside=True; break
        if inside: continue
        # Drop individual lines already visible inside a math crop so they are not duplicated as body text.
        keep_lines=[]
        for line,lb in zip(b.get('lines',[]), b.get('line_boxes',[])):
            if any(ch in MATH_CHARS for ch in line):
                keep_lines.append(line); continue
            dup=False
            for kind_r,r in pdata['regions']:
                if kind_r!='math': continue
                if center_inside(r,lb) and rect_overlap(r,lb)>0.35*rect_area(lb):
                    dup=True; break
            if not dup: keep_lines.append(line)
        if keep_lines:
            b=dict(b); b['lines']=keep_lines; b['text']='\n'.join(keep_lines)
        kind=classify(b,first_on_page=first_text); t=clean_text(b['text'])
        first_text=False
        if not t: continue
        # skip lone page numbers / tiny artifacts only if clearly pagination
        if re.fullmatch(r'\d{1,4}',t) and (b['bbox'].y0>760 or b['bbox'].y0<60): continue
        events.append({'y':b['bbox'].y0,'kind':kind,'text':t,'page':pi+1,'size':round(b['maxsize'],1)})
    for fig in fig_by_page.get(pi,[]):
        events.append({'y':fig['y'],'kind':'figure','file':fig['file'],'w':fig['w'],'h':fig['h'],'figkind':fig['kind'],'page':pi+1,'parts':len(fig['parts'])})
    events.sort(key=lambda e:e['y'])
    content.append({'page':pi+1,'events':events})

json.dump(content,open(os.path.join(OUTDIR,'content.json'),'w'),indent=1)
stats=Counter(e['kind'] for p in content for e in p['events'])
print(stats)
print('words',sum(len(e.get('text','').split()) for p in content for e in p['events']))
