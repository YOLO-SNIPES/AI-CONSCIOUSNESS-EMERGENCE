import json, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

BASE=os.path.expanduser('~/workspace/your_files/burnout-neurological-clip-dec23-2026')
COVER=os.path.expanduser('~/workspace/user/files/5901_1_9dd6.jpg')
START=1007.65; END=1049.75
words=[w for w in json.load(open(f'{BASE}/probe-words.json')) if START <= w['start'] < 1049.4]
# group phrases
phrases=[]; cur=[]
for w in words:
    cur.append(w)
    txt=' '.join(x['word'] for x in cur)
    if len(cur)>=4 or len(txt)>=24 or w['word'].endswith(('.', '?', ',')):
        phrases.append(cur); cur=[]
if cur: phrases.append(cur)

COLORS=[(255,122,168),(255,210,63),(255,90,60),(63,224,197),(255,210,63),(255,122,168)]
FONT='/usr/share/fonts/truetype/noto/NotoSansDisplay-Black.ttf'
cover=Image.open(COVER).convert('RGB')

def fit_font(text, max_w, start=150):
    size=start
    while size>40:
        f=ImageFont.truetype(FONT,size)
        d=ImageDraw.Draw(Image.new('RGBA',(10,10)))
        if d.textlength(text,font=f)<=max_w: return f
        size-=6
    return ImageFont.truetype(FONT,40)

def phrase_card(text, idx, max_w=1500):
    f=fit_font(text, max_w)
    d0=ImageDraw.Draw(Image.new('RGBA',(10,10)))
    tw=d0.textlength(text,font=f); th=f.size
    pad_x,pad_y=42,26
    W,H=int(tw+pad_x*2+30),int(th+pad_y*2+30)
    card=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(card)
    col=COLORS[idx%len(COLORS)]
    # blue 3d shadow like cover blocks
    d.rectangle([16,16,W-2,H-2],fill=(35,70,200,255))
    d.rectangle([2,2,W-16,H-16],fill=col+(255,),outline=(10,10,20,255),width=5)
    d.text((pad_x,pad_y-8),text,font=f,fill=(8,8,14,255))
    return card.rotate(2 if idx%2 else -2, expand=True, resample=Image.BICUBIC)

def landscape(text, idx):
    # blurred fill bg + full cover centered
    bg=cover.resize((1920,1280)).crop((0,100,1920,1180)).filter(ImageFilter.GaussianBlur(18))
    bg=Image.blend(bg, Image.new('RGB',(1920,1080),(5,10,20)), .35)
    fg=cover.resize((1620,1080))
    bg.paste(fg,(150,0))
    # darken title zone so spoken words replace cover title
    overlay=Image.new('RGBA',(1920,1080),(0,0,0,0)); od=ImageDraw.Draw(overlay)
    od.rectangle([120,40,1800,560],fill=(6,12,24,248))
    bg=Image.alpha_composite(bg.convert('RGBA'),overlay)
    card=phrase_card(text,idx,1500)
    bg.alpha_composite(card,((1920-card.width)//2,300-card.height//2))
    return bg.convert('RGB')

def vertical(text, idx):
    bg=cover.resize((1620,1080)).crop((270,0,1350,1080)).resize((1080,1080)).filter(ImageFilter.GaussianBlur(22))
    canvas=Image.new('RGB',(1080,1920),(6,12,24))
    bgfull=cover.resize((2880,1920)).crop((900,0,1980,1920)).filter(ImageFilter.GaussianBlur(24))
    canvas=Image.blend(bgfull,canvas,.45)
    fg=cover.resize((1080,720))
    canvas.paste(fg,(0,180))
    overlay=Image.new('RGBA',(1080,1920),(0,0,0,0)); od=ImageDraw.Draw(overlay)
    od.rectangle([30,210,1050,640],fill=(6,12,24,248))
    canvas=Image.alpha_composite(canvas.convert('RGBA'),overlay)
    card=phrase_card(text,idx,900)
    canvas.alpha_composite(card,((1080-card.width)//2,425-card.height//2))
    # small footer label
    d=ImageDraw.Draw(canvas); f=ImageFont.truetype(FONT,44)
    label='WHEN AI MISTAKES BURNOUT FOR MATH'
    d.text(((1080-d.textlength(label,font=f))//2,1020),label,font=f,fill=(255,210,63,255),stroke_width=2,stroke_fill=(0,0,0,255))
    return canvas.convert('RGB')

os.makedirs(f'{BASE}/frames-land',exist_ok=True); os.makedirs(f'{BASE}/frames-vert',exist_ok=True)
lines_land=[]; lines_vert=[]
for i,p in enumerate(phrases):
    text=' '.join(w['word'] for w in p).upper().replace(' .','.')
    t0=p[0]['start']-START
    t1=(phrases[i+1][0]['start']-START) if i+1<len(phrases) else END-START
    dur=max(.25,t1-t0)
    lp=f'{BASE}/frames-land/{i:03d}.jpg'; vp=f'{BASE}/frames-vert/{i:03d}.jpg'
    landscape(text,i).save(lp,quality=92); vertical(text,i).save(vp,quality=92)
    lines_land.append(f"file '{lp}'\nduration {dur:.3f}")
    lines_vert.append(f"file '{vp}'\nduration {dur:.3f}")
    print(i, round(t0,2), round(dur,2), text)
# concat demuxer needs last file repeated
lines_land.append(f"file '{BASE}/frames-land/{len(phrases)-1:03d}.jpg'")
lines_vert.append(f"file '{BASE}/frames-vert/{len(phrases)-1:03d}.jpg'")
open(f'{BASE}/concat-land.txt','w').write('\n'.join(lines_land))
open(f'{BASE}/concat-vert.txt','w').write('\n'.join(lines_vert))
open(f'{BASE}/clip-text.txt','w').write(' '.join(w['word'] for w in words)+'\n')
print('phrases',len(phrases),'duration',END-START)
