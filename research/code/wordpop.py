#!/usr/bin/env python3
"""Blank-slate word-pop video renderer.

Input: audio file, word timings JSON, optional background image.
Timings JSON format: [{"word":"HELLO","start":0.0,"end":0.4}, ...]
Output: MP4 with big centered words, current word highlighted.
Requires: ffmpeg, Pillow.
"""
import argparse, json, math, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

def load_font(size, path=None):
    candidates=[path,"/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf","/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"]
    for c in candidates:
        if c and os.path.exists(c):
            return ImageFont.truetype(c,size)
    return ImageFont.load_default()

def wrap_words(words, draw, font, max_w):
    lines=[]; cur=[]
    for w in words:
        trial=" ".join(cur+[w["word"]])
        if draw.textlength(trial,font=font)<=max_w or not cur:
            cur.append(w["word"])
        else:
            lines.append(cur); cur=[w["word"]]
    if cur: lines.append(cur)
    return lines

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("audio")
    ap.add_argument("timings")
    ap.add_argument("-o","--output",default="wordpop.mp4")
    ap.add_argument("--background")
    ap.add_argument("--width",type=int,default=1280)
    ap.add_argument("--height",type=int,default=720)
    ap.add_argument("--fps",type=int,default=30)
    ap.add_argument("--font")
    ap.add_argument("--font-size",type=int,default=92)
    ap.add_argument("--words-per-page",type=int,default=7)
    ap.add_argument("--dim",type=float,default=0.22,help="background brightness 0-1")
    ap.add_argument("--zoom",type=float,default=0.08,help="slow zoom amount")
    ap.add_argument("--current",default="#0E9F8A")
    ap.add_argument("--spoken",default="#FFFFFF")
    ap.add_argument("--upcoming",default="#9AA3AD")
    args=ap.parse_args()
    words=json.load(open(args.timings))
    words=[{"word":str(w["word"]).upper(),"start":float(w["start"]),"end":float(w["end"])} for w in words]
    if not words: raise SystemExit("no words")
    duration=max(w["end"] for w in words)+0.5
    pages=[words[i:i+args.words_per_page] for i in range(0,len(words),args.words_per_page)]
    font=load_font(args.font_size,args.font)
    bg=None
    if args.background:
        bg=Image.open(args.background).convert("RGB")
    tmp=tempfile.mkdtemp(prefix="wordpop-")
    bg_cache={}
    total=int(duration*args.fps)
    for frame in range(total):
        t=frame/args.fps
        if bg:
            scale=1+args.zoom*(t/duration if duration else 0)
            bw,bh=int(args.width*scale),int(args.height*scale)
            key=(bw,bh)
            if key not in bg_cache: bg_cache[key]=bg.resize((bw,bh))
            im=bg_cache[key].copy()
            x=(bw-args.width)//2; y=(bh-args.height)//2
            im=im.crop((x,y,x+args.width,y+args.height))
            im=Image.blend(Image.new("RGB",im.size,(0,0,0)),im,args.dim)
        else:
            im=Image.new("RGB",(args.width,args.height),(11,11,18))
        draw=ImageDraw.Draw(im)
        page=pages[-1]
        for p in pages:
            if p[0]["start"]<=t<=p[-1]["end"]+0.35:
                page=p; break
            if t<p[0]["start"]:
                page=p; break
        lines=wrap_words(page,draw,font,args.width-140)
        line_h=args.font_size+18
        y=(args.height-line_h*len(lines))//2
        idx=0
        for line in lines:
            widths=[draw.textlength(w,font=font) for w in line]
            space=draw.textlength(" ",font=font)
            x=(args.width-(sum(widths)+space*(len(line)-1)))//2
            for j,word in enumerate(line):
                w=page[idx]; idx+=1
                color=args.current if w["start"]<=t<w["end"] else args.spoken
                # unique entrance per word, cycling transition types
                global_idx=sum(len(pg) for pg in pages[:pages.index(page)])+idx-1
                if t<w["start"]:
                    x+=widths[j]+space
                    continue
                prog=1.0
                if t<w["end"]: prog=min(1,(t-w["start"])/max(.01,w["end"]-w["start"]))
                ease=1-(1-prog)**3
                kind=global_idx%7
                scale=1.0; dx=0; dy=0; alpha=255; angle=0; squash=1.0
                if prog<1:
                    if kind==0: scale=0.55+0.55*ease  # pop overshoot settles via ease curve below
                    elif kind==1: dy=int(46*(1-ease)); alpha=int(255*ease)  # rise
                    elif kind==2: dx=int(-70*(1-ease)); alpha=int(255*ease)  # slide in
                    elif kind==3: alpha=int(255*ease)  # fade
                    elif kind==4: angle=(-14+14*ease); scale=0.82+0.18*ease  # untwist
                    elif kind==5: squash=max(0.08,ease); alpha=int(255*ease)  # flip open
                    else: scale=1.45-0.45*ease; alpha=int(255*ease)  # slam down
                f=load_font(max(8,int(args.font_size*scale)),args.font)
                ww=draw.textlength(word,font=f)
                layer=Image.new("RGBA",(int(ww)+24,args.font_size+44),(0,0,0,0))
                ld=ImageDraw.Draw(layer)
                ld.text((12,10),word,font=f,fill=color,stroke_width=2,stroke_fill=(0,0,0))
                if squash!=1:
                    layer=layer.resize((layer.width,max(2,int(layer.height*squash))))
                if angle:
                    layer=layer.rotate(angle,expand=True,resample=Image.BICUBIC)
                if alpha<255:
                    a=layer.getchannel("A").point(lambda v:int(v*alpha/255)); layer.putalpha(a)
                im.paste(layer,(int(x-(ww-widths[j])/2+dx-12),int(y+dy-10)),layer)
                draw=ImageDraw.Draw(im)
                x+=widths[j]+space
            y+=line_h
        im.save(os.path.join(tmp,f"{frame:06d}.png"))
    cmd=["ffmpeg","-y","-framerate",str(args.fps),"-i",os.path.join(tmp,"%06d.png"),"-i",args.audio,"-c:v","libx264","-pix_fmt","yuv420p","-c:a","aac","-shortest",args.output]
    subprocess.run(cmd,check=True)
    print(args.output)
if __name__=="__main__": main()
