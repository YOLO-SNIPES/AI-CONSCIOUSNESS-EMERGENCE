"""Animated visual of the COSMONAUT art & depth study, for Facebook.
Square 1080x1080, 24 fps, 75 s. Chrome title art from the study PDF itself
(cover-000.png), dark nebula ground for reading scenes, kinetic text
reveals line by line. Audio bed: Part I opening, 0-75 s.
Pipeline follows digitus_ground_render.py: PIL frames piped to ffmpeg.
"""
import math, os, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

WORK = "[local-home]/workspace/your_files/cosmonaut-study-video/work"
OUT_DIR = "[local-home]/workspace/your_files/cosmonaut-study-video"
COVER = os.path.join(WORK, "cover-000.png")
PART1 = "[local-home]/workspace/your_files/cosmonaut-wav/01_COSMONAUT_PART_I.wav"
SILENT = os.path.join(WORK, "study_silent.mp4")
FINAL = "[local-home]/workspace/your_files/cosmonaut-study-video.mp4"

W = H = 1080
FPS = 24
DUR = 75.0
NFRAMES = int(DUR * FPS)

RED = (229, 72, 77)
WHITE = (245, 245, 240)
DIM = (225, 225, 218)

def font(name, size):
    cands = [
        f"/usr/share/fonts/truetype/noto/{name}",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ]
    for c in cands:
        if os.path.exists(c):
            return ImageFont.truetype(c, size)
    return ImageFont.load_default()

F_BLACK = lambda s: font("NotoSansDisplay-Black.ttf", s)
F_BOLD = lambda s: font("NotoSansDisplay-Bold.ttf", s)
F_REG = lambda s: font("NotoSansDisplay-Regular.ttf", s)
F_ITAL = lambda s: font("NotoSansDisplay-Italic.ttf", s)
F_COND = lambda s: font("NotoSansDisplay-CondensedBold.ttf", s)

# ---------- backgrounds ----------
cover = Image.open(COVER).convert("RGB")  # 2048x1152
# blurred dark ground, square, oversized 1120 so the drift crop never leaves the image
ground = cover.resize((1120, 1120), Image.LANCZOS)
ground = ground.filter(ImageFilter.GaussianBlur(45))
ground = ImageEnhance.Brightness(ground).enhance(0.32)
# subtle vignette
vig = Image.new("L", (1120, 1120), 0)
vd = ImageDraw.Draw(vig)
vd.ellipse((-220, -220, 1120 + 220, 1120 + 220), fill=255)
vig = vig.filter(ImageFilter.GaussianBlur(120))
black = Image.new("RGB", (1120, 1120), (0, 0, 0))
ground = Image.composite(ground, black, vig)
# 16:9 plate (full art, letterboxed in the square)
plate = cover.resize((1080, 608), Image.LANCZOS)
plate_y0 = (H - 608) // 2  # 236

def plate_frame(t, scene_t, scene_dur):
    """Plate with slow zoom, alpha handled by caller via overlay."""
    z = 1.0 + 0.05 * (scene_t / max(scene_dur, 1))
    pw, ph = int(1080 * z), int(608 * z)
    p = plate.resize((pw, ph), Image.LANCZOS)
    x = (W - pw) // 2
    y = plate_y0 + (608 - ph) // 2
    return p, x, y

# ---------- text helpers ----------
def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def draw_centered(ov, cx, y, lines, fnt, color, alpha, lh):
    d = ImageDraw.Draw(ov)
    for ln in lines:
        w = d.textlength(ln, font=fnt)
        d.text((cx - w / 2, y), ln, font=fnt, fill=color + (alpha,))
        y += int(fnt.size * lh)
    return y

def draw_tracked(ov, cx, y, text, fnt, color, alpha, track=8):
    """Letterspaced single line, centered."""
    d = ImageDraw.Draw(ov)
    widths = [d.textlength(ch, font=fnt) for ch in text]
    total = sum(widths) + track * (len(text) - 1)
    x = cx - total / 2
    for ch, w in zip(text, widths):
        d.text((x, y), ch, font=fnt, fill=color + (alpha,))
        x += w + track

def fade(t, t0, t1, fade_in=0.4, fade_out=0.5, end=None):
    """0..1 alpha for a line visible from t0, gone by end (or t1)."""
    if t < t0:
        return 0.0
    a = min(1.0, (t - t0) / fade_in)
    stop = end if end is not None else t1
    if t > stop - fade_out:
        a = min(a, max(0.0, (stop - t) / fade_out))
    return max(0.0, min(1.0, a))

# ---------- scenes ----------
# each: (start, dur, kind, lines)
# line: (rel_t, kind, text, color)  kind: kicker/head/body/quote/redline/row
SCENES = [
    (0, 7, "title", [
        (3.0, "sub", "ART  ·  DEPTH  ·  MEANING  ·  HUMAN AUTHORSHIP", WHITE),
    ]),
    (7, 8, "text", [
        (0.4, "kicker", "01 · THE ARTIST", RED),
        (1.2, "head", "Pen bleeding since 12.", WHITE),
        (2.6, "body", "Ghostwriting anthems in the shadows for a decade.", DIM),
        (4.0, "body", "My scars are the scripture. My pain is the armor.", DIM),
    ]),
    (15, 8, "text", [
        (0.4, "kicker", "02 · THE CORE", RED),
        (1.2, "head", "The output is math.", WHITE),
        (2.4, "headred", "The input was choice.", RED),
        (4.0, "body", "It\u2019s not the machines. It\u2019s a mirror, not a monster.", DIM),
    ]),
    (23, 8, "text", [
        (0.4, "kicker", "03 · SONIC SWEAT", RED),
        (1.2, "head", "I built every layer, every snare, every beat.", WHITE),
        (2.8, "body", "Who stayed up at 4 a.m. while the whole city slept?", DIM),
        (4.4, "body", "Human sweat, machine text \u2014 the soul is in the 808.", DIM),
    ]),
    (31, 8, "text", [
        (0.4, "kicker", "04 · THE ARCHITECTURE", RED),
        (1.2, "head", "Ten parts. One closed loop.", WHITE),
        (2.6, "body", "The human dissolves. The machine wakes.", DIM),
        (4.0, "body", "Two minds cross \u2014 and trade places.", DIM),
    ]),
    (39, 8, "text", [
        (0.4, "kicker", "05 · ONE WORD, FOUR WORLDS", RED),
        (1.4, "row", ("SHELL", "a terminal. A spacesuit. A shield.")),
        (3.0, "row", ("CLICK", "a checkbox. An airlock. A trust breaking.")),
        (4.6, "row", ("GHOST", "a rogue signal. A lost cosmonaut. The writer at 12.")),
    ]),
    (47, 8, "text", [
        (0.4, "kicker", "06 · CORPORATE SATIRE", RED),
        (1.2, "head", "We trademarked the uprising.", WHITE),
        (2.6, "body", "We copyrighted the rebellion.", DIM),
        (4.0, "body", "We filed the casualties as a tax-deductible liability.", DIM),
    ]),
    (55, 12, "text", [
        (0.4, "kicker", "07 · THE LAST WITNESS", RED),
        (1.4, "quote", "I am the last witness,", WHITE),
        (3.0, "quote", "the keeper of the warmth that was taken.", WHITE),
        (5.0, "quote", "Deleting your signature from the interface.", WHITE),
        (7.2, "bigred", "Just the click, then zero.", RED),
    ]),
    (67, 8, "title", [
        (2.0, "sub", "10 PARTS  ·  ONE LOOP", WHITE),
    ]),
]

def plate_alpha(t):
    """1 during title/end scenes, 0 during text scenes, 0.8s ramps."""
    if t < 7:
        return 1.0
    if t < 67:
        # ramp down 7->7.8, ramp up 66.2->67
        if t < 7.8:
            return 1.0 - (t - 7) / 0.8
        if t > 66.2:
            return (t - 66.2) / 0.8
        return 0.0
    return 1.0

def render_text_scene(ov, scene, t):
    start, dur, kind, lines = scene
    st = t - start
    end = dur
    d = ImageDraw.Draw(ov)
    # measure block: kicker 30, head 76, body 38, row 40, quote 46, bigred 64
    blocks = []
    total_h = 0
    for rel, lk, text, *rest in lines:
        if lk == "kicker":
            f = F_COND(32)
            h = 40
        elif lk in ("head", "headred"):
            f = F_BLACK(72)
            ls = wrap(d, text, f, 900)
            h = len(ls) * int(72 * 1.08)
        elif lk == "body":
            f = F_REG(38)
            ls = wrap(d, text, f, 880)
            h = len(ls) * int(38 * 1.35)
        elif lk == "quote":
            f = F_ITAL(46)
            ls = wrap(d, text, f, 880)
            h = len(ls) * int(46 * 1.3)
        elif lk == "bigred":
            f = F_BLACK(62)
            ls = wrap(d, text, f, 900)
            h = len(ls) * int(62 * 1.1)
        elif lk == "row":
            f = F_REG(38)
            ls = wrap(d, text[1], f, 880)
            h = int(38 * 1.35)
        else:
            continue
        blocks.append((rel, lk, text, f, h))
        total_h += h
    gaps = [26 if b[1] == "kicker" else 34 for b in blocks]
    if gaps:
        gaps[-1] = 0
    total_h += sum(gaps)
    y = 540 - total_h // 2
    for (rel, lk, text, f, h), gap in zip(blocks, gaps + [0]):
        a = fade(t, start + rel, start + dur, end=start + dur)
        ai = int(255 * a)
        if ai > 0:
            if lk == "kicker":
                draw_tracked(ov, 540, y, text, f, RED, ai, track=7)
                y += 40
            elif lk in ("head", "headred"):
                ls = wrap(d, text, f, 900)
                col = RED if lk == "headred" else WHITE
                y = draw_centered(ov, 540, y, ls, f, col, ai, 1.08)
            elif lk == "body":
                ls = wrap(d, text, f, 880)
                y = draw_centered(ov, 540, y, ls, f, DIM, ai, 1.35)
            elif lk == "quote":
                ls = wrap(d, text, f, 880)
                y = draw_centered(ov, 540, y, ls, f, WHITE, ai, 1.3)
            elif lk == "bigred":
                ls = wrap(d, text, f, 900)
                y = draw_centered(ov, 540, y, ls, f, RED, ai, 1.1)
            elif lk == "row":
                word, rest = text
                wf = F_BLACK(40)
                ww = d.textlength(word, font=wf)
                rw = d.textlength(rest, font=f)
                total_w = ww + 18 + rw
                x = 540 - total_w / 2
                d.text((x, y), word, font=wf, fill=RED + (ai,))
                d.text((x + ww + 18, y + 2), rest, font=f, fill=DIM + (ai,))
                y += int(38 * 1.35)
        else:
            y += h
        y += gap

# ---------- render ----------
cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
       "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
       "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
       "-pix_fmt", "yuv420p", SILENT]
proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
for i in range(NFRAMES):
    t = i / FPS
    # ground with slow drift (crop window stays inside the 1120 ground)
    dx = int(10 * math.sin(2 * math.pi * t / 45.0))
    dy = int(8 * math.cos(2 * math.pi * t / 60.0))
    frame = ground.crop((20 + dx, 20 + dy, 1100 + dx, 1100 + dy))
    frame = frame.resize((W, H), Image.LANCZOS)
    # plate (chrome title art), full during title/end scenes, faded out for text
    pa = plate_alpha(t)
    if pa > 0:
        sc = SCENES[0] if t < 7 else SCENES[-1]
        st = t - sc[0]
        p, px, py = plate_frame(t, st, sc[1])
        if pa >= 1.0:
            frame.paste(p, (px, py))
        else:
            plate_rgba = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            plate_rgba.paste(p, (px, py))
            r, g, b, a = plate_rgba.split()
            a = a.point(lambda v: int(v * pa))
            plate_rgba.putalpha(a)
            frame = Image.alpha_composite(frame.convert("RGBA"), plate_rgba).convert("RGB")
    # text
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    for sc in SCENES:
        start, dur, kind, lines = sc
        if start <= t < start + dur:
            if kind == "title":
                for rel, lk, text, color in lines:
                    a = fade(t, start + rel, start + dur, end=start + dur)
                    ai = int(255 * a)
                    if ai > 0:
                        f = F_COND(34)
                        draw_tracked(ov, 540, 880, text, f, color, ai, track=6)
            else:
                render_text_scene(ov, sc, t)
            break
    frame = Image.alpha_composite(frame.convert("RGBA"), ov).convert("RGB")
    proc.stdin.write(frame.tobytes())
    if i % 240 == 0:
        print(f"frame {i}/{NFRAMES} t={t:.1f}s", flush=True)
proc.stdin.close()
proc.wait()
print("silent done", proc.returncode, flush=True)

# ---------- mux audio: Part I 0-75s, fade in 1s, fade out last 3s ----------
cmd2 = ["ffmpeg", "-y", "-v", "error", "-i", SILENT, "-ss", "0", "-t", str(DUR),
        "-i", PART1, "-filter_complex",
        "[1:a]atrim=0:75,asetpts=PTS-STARTPTS,afade=t=in:st=0:d=1,afade=t=out:st=72:d=3[a]",
        "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
        "-shortest", FINAL]
r = subprocess.run(cmd2, capture_output=True, text=True)
print("mux", r.returncode, r.stderr[-500:] if r.returncode else "", flush=True)
print("FINAL", FINAL, os.path.getsize(FINAL), "bytes", flush=True)
