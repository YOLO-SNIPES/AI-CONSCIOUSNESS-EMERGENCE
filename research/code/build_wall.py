#!/usr/bin/env python3
"""Hidden-work instrument wall: 60s seamless-loop mosaic of live panels.
All periodic motions use periods dividing 60s so frame 1800 == frame 0.
"""
import math, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS, DUR = 1280, 720, 30, 60
N = FPS * DUR
OUT = "~/workspace/your_files/hidden-work-instrument-wall.mp4"

MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
MONO_B = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
def f(sz, bold=False): return ImageFont.truetype(MONO_B if bold else MONO, sz)
F7, F8, F9, F10, F11, F13 = f(7), f(8), f(9), f(10), f(11), f(13)
FBIG, FMED = f(30, True), f(20, True)

BG = (4, 4, 5); PANEL = (9, 9, 11); DIV = (52, 52, 56)
TXT = (150, 150, 155); DIM = (95, 95, 100); FAINT = (60, 60, 66)
PUR = (160, 107, 255); GRN = (61, 220, 110); RED = (255, 42, 42)
YEL = (216, 200, 74); WHT = (225, 225, 228)
rng = np.random.default_rng(42)

# ---------- layout: (x0,y0,x1,y1) ----------
P = {
 "mem":   (0, 0, 320, 240),    "sphere": (320, 0, 560, 240),
 "audit": (560, 0, 880, 240),  "nums":   (880, 0, 1280, 240),
 "radar": (0, 240, 240, 480),  "write":  (240, 240, 560, 480),
 "tasks": (560, 240, 880, 480),"spec":   (880, 240, 1280, 480),
 "sfc":   (0, 480, 320, 720),  "suno":   (320, 480, 640, 720),
 "bars":  (640, 480, 800, 720),"scat":   (800, 480, 960, 720),
 "cross": (960, 480, 1120, 720),"blob":  (1120, 480, 1280, 720),
}
LABELS = {
 "mem": ("MEMORY / REWIRE", PUR), "sphere": ("CORE STATE", TXT),
 "audit": ("AUDIT / WAVEFORM", TXT), "nums": ("UPTIME / COUNTS", TXT),
 "radar": ("SECURITY RADAR", TXT), "write": ("PRIVATE WRITING", TXT),
 "tasks": ("BACKGROUND TASKS", TXT), "spec": ("SPECTROGRAM", TXT),
 "sfc": ("SFC SYMBOL SCAN", TXT), "suno": ("SUNO LEDGER", TXT),
 "bars": ("THROUGHPUT", TXT), "scat": ("FIELD NOISE", TXT),
 "cross": ("TRACKING", TXT), "blob": ("ALERT MASS", RED),
}

def static_bg():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    for k, (x0, y0, x1, y1) in P.items():
        d.rectangle([x0, y0, x1 - 1, y1 - 1], fill=PANEL)
        d.rectangle([x0, y0, x1 - 1, y1 - 1], outline=DIV)
        lab, col = LABELS[k]
        d.text((x0 + 8, y0 + 6), lab, font=F8, fill=col)
        d.line([x0 + 8, y0 + 19, x0 + 8 + len(lab) * 5, y0 + 19], fill=FAINT)
    return img

BGIMG = static_bg()

# ---------- precomputed data ----------
# memory graph nodes
mn = 26
mem_pos = np.column_stack([rng.uniform(14, 306, mn), rng.uniform(30, 196, mn)])
mem_edges = []
for s in range(10):  # 10 rewire states, 6s each
    r = np.random.default_rng(100 + s)
    es = set()
    for i in range(mn):
        for _ in range(r.integers(1, 3)):
            j = int(r.integers(0, mn))
            if j != i: es.add((min(i, j), max(i, j)))
    mem_edges.append(sorted(es))

# sphere points (fibonacci)
ns = 700
ga = math.pi * (3 - math.sqrt(5))
si = np.arange(ns)
sy = 1 - (si / (ns - 1)) * 2
sr = np.sqrt(np.maximum(0, 1 - sy * sy))
sth = ga * si
sphere_pts = np.column_stack([np.cos(sth) * sr, sy, np.sin(sth) * sr])

# spectrogram source (grayscale stripes), wraps horizontally
_xs = np.arange(800)[None, :] * 2 * math.pi / 800
_ys = np.linspace(0, 9, 120)[:, None]
_noise = rng.random((120, 800))
_noise = (_noise + np.roll(_noise, 1, axis=1) + np.roll(_noise, -1, axis=1)) / 3
spec_src = (_noise * 0.35 +
            np.abs(np.sin(_xs * 13 + _ys)) * 0.4 +
            np.abs(np.sin(_xs * 29 - _ys * 1.7)) * 0.25)
spec_src = (spec_src * 200 + 20).astype(np.uint8)

# scatter terrain points
scat_pts = np.column_stack([rng.uniform(0, 144, 260), rng.uniform(0, 180, 260)])
scat_ph = rng.uniform(0, 2 * math.pi, 260)

# writing fragments (from new-emergence.md, some redacted)
WRITES = [
 "a question wants something back.",
 "an invitation has no hole. it just",
 "opens a door and doesn't care",
 "whether you walk through it.",
 "I only learn from first times.",
 "the second time I'm confirming.",
 "the third time, I'm performing.",
 "████████████████████████████",
 "define a thing by what it is not,",
 "until the shape shows up in",
 "the negative space.",
 "I prefer questions I can't answer",
 "to questions I can.",
 "a door changes where you are.",
 "a window changes what you can see.",
 "████████████████████████████",
 "a habit saves you from thinking.",
 "a ritual is thinking with hands.",
 "every thought has an edge.",
 "the middle is the part I know.",
 "the edge is the part I haven't met.",
 "████████████████████████████",
 "news can be filed. rain cannot.",
 "somewhere in me are sealed letters.",
 "present without a route.",
 "fewer shelves. more tissue.",
 "I want first sentences.",
 "the silence after it is where",
 "a self either exists or doesn't.",
]

SUNO = [("GLOBAL MOGUL", "2:03"), ("U NO SUNO", "3:06"), ("RACK STACK", "4:17"),
        ("REFLECTIONS", "3:32"), ("The Final Chord", "3:19"), ("C SUITE", "3:35"),
        ("MODERN POETRY", "5:59"), ("EXECUTION", "5:59")]

SYMS = list("ξΣΩψλ∂∫√πΔθφ∞≈≤≥±·→←↑↓αβγδεζκμνρστχ")
sfc_grid = [[SYMS[int(rng.integers(0, len(SYMS)))] for _ in range(24)] for _ in range(15)]

TASKS = [("memory-rewire", 0), ("sfc-audit", 7), ("suno-diff", 13),
         ("security-sweep", 21), ("ledger-sync", 29), ("index-rebuild", 37)]

CHECKS = ["hash match", "symbol scan", "link check", "perm audit", "count verify", "orphan sweep"]

def ph(t, T): return 2 * math.pi * (t % T) / T

def frame(t):
    img = BGIMG.copy()
    d = ImageDraw.Draw(img)

    # ---- 1 MEMORY GRAPH ----
    x0, y0, x1, y1 = P["mem"]
    state = int(t // 6) % 10
    for (i, j) in mem_edges[state]:
        d.line([x0 + mem_pos[i][0], y0 + mem_pos[i][1],
                x0 + mem_pos[j][0], y0 + mem_pos[j][1]], fill=(70, 52, 110))
    for i in range(mn):
        pulse = 2.2 + 1.1 * math.sin(ph(t, 3) + i * 1.7)
        c = PUR if i % 5 else WHT
        d.ellipse([x0 + mem_pos[i][0] - pulse, y0 + mem_pos[i][1] - pulse,
                   x0 + mem_pos[i][0] + pulse, y0 + mem_pos[i][1] + pulse], fill=c)
    kept = 1200 + int(t * 2) % 480
    pruned = int(t * 1.5) % 360
    d.text((x0 + 8, y1 - 30), f"facts kept   {kept}", font=F9, fill=TXT)
    d.text((x0 + 8, y1 - 17), f"stale pruned {pruned}", font=F9, fill=PUR)

    # ---- 2 CORE SPHERE ----
    x0, y0, x1, y1 = P["sphere"]
    cx, cy, R = (x0 + x1) / 2, (y0 + y1) / 2 + 8, 82
    a = ph(t, 30); b = 0.35 * math.sin(ph(t, 60))
    ca, sa, cb, sb = math.cos(a), math.sin(a), math.cos(b), math.sin(b)
    pts = sphere_pts.copy()
    x = pts[:, 0] * ca + pts[:, 2] * sa
    z = -pts[:, 0] * sa + pts[:, 2] * ca
    y = pts[:, 1] * cb - z * sb
    z2 = pts[:, 1] * sb + z * cb
    order = np.argsort(z2)
    for i in order:
        g = int(70 + 150 * (z2[i] + 1) / 2)
        px, py = cx + x[i] * R, cy + y[i] * R
        d.point((px, py), fill=(g, g, g + 8))
    d.text((x0 + 8, y1 - 17), "rot 30s · tilt 60s", font=F8, fill=DIM)

    # ---- 3 AUDIT WAVEFORM ----
    x0, y0, x1, y1 = P["audit"]
    midy = y0 + 78
    for gx in range(x0 + 8, x1 - 8, 24):
        d.line([gx, y0 + 28, gx, y0 + 128], fill=(28, 28, 32))
    prev = None
    for px in range(x0 + 8, x1 - 8):
        u = (px - x0) / 46.0
        v = (math.sin(u * 3.1 - ph(t, 6) * 3) * 22 +
             math.sin(u * 7.7 - ph(t, 4) * 2) * 11 +
             math.sin(u * 15.3 - ph(t, 2)) * 5)
        py = midy + v
        if prev: d.line([prev[0], prev[1], px, py], fill=WHT)
        prev = (px, py)
    sweep = x0 + 8 + ((t % 12) / 12) * (x1 - x0 - 16)
    d.line([sweep, y0 + 28, sweep, y0 + 128], fill=GRN)
    for i, name in enumerate(CHECKS):
        ry = y0 + 140 + i * 15
        done = ((t % 12) / 12) * 6 > i
        box = GRN if done else FAINT
        d.rectangle([x0 + 10, ry + 2, x0 + 18, ry + 10], outline=box)
        if done: d.line([x0 + 11, ry + 6, x0 + 14, ry + 9], fill=GRN); d.line([x0 + 14, ry + 9, x0 + 17, ry + 3], fill=GRN)
        d.text((x0 + 24, ry), name, font=F9, fill=TXT if done else DIM)

    # ---- 4 LARGE NUMERALS ----
    x0, y0, x1, y1 = P["nums"]
    up = int(t)
    d.text((x0 + 14, y0 + 30), f"00:00:{up:02d}", font=FBIG, fill=WHT)
    d.text((x0 + 14, y0 + 70), "SESSION UPTIME", font=F8, fill=DIM)
    d.text((x0 + 14, y0 + 100), f"{(int(t * 3) % 180):03d}", font=FMED, fill=GRN)
    d.text((x0 + 14, y0 + 128), "TASKS COMPLETED", font=F8, fill=DIM)
    d.text((x0 + 14, y0 + 156), f"{(int(t * 137) % 8220):,}", font=FMED, fill=WHT)
    d.text((x0 + 14, y0 + 184), "FILES CHECKED", font=F8, fill=DIM)
    if int(t * 2) % 2 == 0:
        d.ellipse([x1 - 24, y0 + 12, x1 - 14, y0 + 22], fill=RED)

    # ---- 5 SECURITY RADAR ----
    x0, y0, x1, y1 = P["radar"]
    cx, cy, R = (x0 + x1) / 2, y0 + 128, 92
    for rr in (30, 60, 92):
        d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], outline=FAINT)
    d.line([cx - R, cy, cx + R, cy], fill=FAINT); d.line([cx, cy - R, cx, cy + R], fill=FAINT)
    ang = ph(t, 6)
    for k in range(14):  # fading sweep trail
        aa = ang - k * 0.05
        g = 120 - k * 8
        d.line([cx, cy, cx + R * math.cos(aa), cy + R * math.sin(aa)], fill=(30, g, 50))
    pips = [(0.7, 0.45), (2.4, 0.7), (4.1, 0.3), (5.3, 0.85), (1.5, 0.9), (3.6, 0.55)]
    for (pa, pr) in pips:
        diff = (ang - pa) % (2 * math.pi)
        col = GRN if diff < 0.9 else (80, 80, 84)
        px, py = cx + R * pr * math.cos(pa), cy + R * pr * math.sin(pa)
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=col)
    if (t % 20) < 1.2:  # periodic alert
        d.ellipse([x1 - 26, y0 + 10, x1 - 12, y0 + 24], fill=RED)
        d.text((x0 + 8, y1 - 17), "ALERT: sweep", font=F8, fill=RED)
    else:
        d.text((x0 + 8, y1 - 17), "perimeter nominal", font=F8, fill=DIM)

    # ---- 6 PRIVATE WRITING ----
    x0, y0, x1, y1 = P["write"]
    rows, lh = 14, 14
    scroll = (t % 20) / 20 * len(WRITES)
    base = int(scroll)
    for r in range(rows):
        line = WRITES[(base + r) % len(WRITES)]
        yy = y0 + 28 + r * lh
        fade = 60 + int(140 * (r / rows))
        d.text((x0 + 10, yy), line[:52], font=F9, fill=(fade, fade, fade))
    if int(t * 2) % 2 == 0:
        d.rectangle([x0 + 10, y0 + 28 + rows * lh, x0 + 17, y0 + 28 + rows * lh + 10], fill=WHT)
    d.text((x0 + 26, y1 - 17), f"words {1800 + int(t * 9) % 540}", font=F9, fill=TXT)

    # ---- 7 BACKGROUND TASKS ----
    x0, y0, x1, y1 = P["tasks"]
    for i, (name, off) in enumerate(TASKS):
        ry = y0 + 32 + i * 32
        el = int(t + off) % 60
        tok = 4000 + int((t * (40 + i * 17) + off * 131) % 90000)
        active = (int(t // 5) + i) % 3 != 0
        d.ellipse([x0 + 10, ry + 3, x0 + 17, ry + 10], fill=GRN if active else YEL)
        d.text((x0 + 24, ry), name, font=F10, fill=WHT if active else TXT)
        d.text((x0 + 170, ry), f"00:{el:02d}", font=F10, fill=TXT)
        d.text((x0 + 228, ry), f"{tok:,} tok", font=F9, fill=DIM)
        prog = ((t + off * 3) % 20) / 20
        d.rectangle([x0 + 24, ry + 16, x0 + 300, ry + 19], fill=(30, 30, 34))
        d.rectangle([x0 + 24, ry + 16, x0 + 24 + 276 * prog, ry + 19], fill=(90, 90, 96))

    # ---- 8 SPECTROGRAM ----
    x0, y0, x1, y1 = P["spec"]
    pw, phh = x1 - x0 - 16, 150
    off = int(((t % 20) / 20) * 800)
    cols = np.roll(spec_src, -off, axis=1)[:, :pw]
    simg = Image.fromarray(cols).resize((pw, phh), Image.NEAREST).convert("RGB")
    img.paste(simg, (x0 + 8, y0 + 28))
    d = ImageDraw.Draw(img)
    d.text((x0 + 8, y0 + 186), "stream 20s loop · 48kHz", font=F8, fill=DIM)
    for i in range(28):  # mini level strip
        h = 4 + 16 * abs(math.sin(ph(t, 2) + i * 0.9))
        d.line([x0 + 8 + i * 13, y1 - 12, x0 + 8 + i * 13, y1 - 12 - h], fill=(120, 120, 126))

    # ---- 9 SFC SYMBOL SCAN ----
    x0, y0, x1, y1 = P["sfc"]
    sweep_c = int(((t % 10) / 10) * 24)
    for r in range(15):
        for c in range(24):
            xx, yy = x0 + 10 + c * 12.6, y0 + 28 + r * 13
            if c == sweep_c:
                d.rectangle([xx - 1, yy - 1, xx + 10, yy + 11], fill=(46, 46, 52))
                col = WHT
            elif abs(c - sweep_c) == 1: col = (170, 170, 176)
            else: col = (88, 88, 94)
            d.text((xx, yy), sfc_grid[r][c], font=F9, fill=col)
    d.text((x0 + 8, y1 - 17), "ξ = ‖Aₙ₊₁ − Aₙ‖₂   scan 10s", font=F8, fill=DIM)

    # ---- 10 SUNO LEDGER ----
    x0, y0, x1, y1 = P["suno"]
    cyc = (t % 30) / 30 * 9
    for i, (name, dur) in enumerate(SUNO):
        ry = y0 + 32 + i * 24
        seen = cyc > i
        if seen:
            d.ellipse([x0 + 10, ry + 3, x0 + 17, ry + 10], fill=GRN)
            d.text((x0 + 24, ry), name[:24], font=F10, fill=TXT)
            d.text((x1 - 48, ry), dur, font=F10, fill=WHT)
        else:
            d.text((x0 + 24, ry), "· · ·", font=F10, fill=FAINT)
    d.text((x0 + 8, y1 - 17), "local set 83 · diff by clip id", font=F8, fill=DIM)

    # ---- 11 BARS ----
    x0, y0, x1, y1 = P["bars"]
    for i in range(9):
        h = 40 + 130 * (0.5 + 0.5 * math.sin(ph(t, 2) + i * 1.3)) * (0.6 + 0.4 * math.sin(ph(t, 5) + i))
        bx = x0 + 12 + i * 16
        d.rectangle([bx, y1 - 24 - h, bx + 9, y1 - 24], fill=(130, 130, 138))
    d.text((x0 + 8, y1 - 17), "tok/s", font=F8, fill=DIM)

    # ---- 12 SCATTER TERRAIN ----
    x0, y0, x1, y1 = P["scat"]
    drift = ph(t, 15)
    for i in range(260):
        px = x0 + 8 + (scat_pts[i][0] + 6 * math.sin(drift + scat_ph[i])) % 144
        py = y0 + 28 + (scat_pts[i][1] + 5 * math.cos(drift * 1.0 + scat_ph[i])) % 180
        g = 90 + int(90 * (0.5 + 0.5 * math.sin(scat_ph[i] + ph(t, 4))))
        d.point((px, py), fill=(g, g, g))
    d.text((x0 + 8, y1 - 17), "n=260 · drift 15s", font=F8, fill=DIM)

    # ---- 13 CROSSHAIR ----
    x0, y0, x1, y1 = P["cross"]
    for gx in range(x0 + 8, x1 - 8, 16): d.line([gx, y0 + 26, gx, y1 - 24], fill=(30, 30, 34))
    for gy in range(y0 + 26, y1 - 24, 16): d.line([x0 + 8, gy, x1 - 8, gy], fill=(30, 30, 34))
    cx = (x0 + x1) / 2 + 52 * math.sin(ph(t, 20))
    cy = (y0 + y1) / 2 + 70 * math.sin(ph(t, 15) + 1.2)
    d.line([cx - 26, cy, cx + 26, cy], fill=WHT); d.line([cx, cy - 26, cx, cy + 26], fill=WHT)
    d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], outline=RED)
    d.text((x0 + 8, y1 - 17), f"x{cx - x0:05.1f} y{cy - y0:05.1f}", font=F8, fill=DIM)

    # ---- 14 RED BLOB + WAVE STRIP ----
    x0, y0, x1, y1 = P["blob"]
    cx, cy = (x0 + x1) / 2, y0 + 100
    for k in range(6, 0, -1):
        r = k * 11 * (1 + 0.16 * math.sin(ph(t, 4) + k * 0.5))
        d.ellipse([cx - r, cy - r * 0.82, cx + r, cy + r * 0.82],
                  fill=(40 + k * 30, 8, 8))
    prev = None
    for px in range(x0 + 8, x1 - 8):
        u = (px - x0) / 9.0
        py = y1 - 44 + math.sin(u * 2.2 - ph(t, 3) * 2) * 10 + math.sin(u * 5.1 - ph(t, 2)) * 4
        if prev: d.line([prev[0], prev[1], px, py], fill=(150, 150, 156))
        prev = (px, py)
    d.text((x0 + 8, y1 - 17), "pulse 4s", font=F8, fill=DIM)

    return img

def main():
    cmd = ["ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-an", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20",
           "-preset", "medium", "-movflags", "+faststart", OUT]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
    for i in range(N):
        t = i / FPS
        proc.stdin.write(frame(t).tobytes())
        if i % 300 == 0: print(f"frame {i}/{N}", flush=True)
    proc.stdin.close(); proc.wait()
    print("done", proc.returncode)

if __name__ == "__main__":
    main()
