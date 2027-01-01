#!/usr/bin/env python3
"""Trim partial adjacent text lines from math figure PNG edges.

A partial neighboring line appears as an ink band touching the top/bottom
edge, separated from the equation's main ink by a white gap. Trim only
such edge bands; never touch the main ink cluster.
"""
import glob, os, sys
from PIL import Image

FIGDIR = '~/workspace/your_files/sfc-reformat/figures'

def bands(im):
    g = im.convert('L')
    w, h = g.size
    px = g.load()
    rows = []
    for y in range(h):
        ink = 0
        for x in range(0, w, 2):
            if px[x, y] < 110:
                ink += 1
                if ink > 3:
                    break
        rows.append(ink > 3)
    out = []
    y = 0
    while y < h:
        if rows[y]:
            y0 = y
            while y < h and rows[y]:
                y += 1
            out.append((y0, y - 1))
        else:
            y += 1
    return out, h

def trim(path):
    im = Image.open(path)
    bs, h = bands(im)
    if len(bs) < 2:
        return False
    top, bottom = 0, h
    # top partial band: touches near top, separated by gap >=5, clipped thin band
    if bs[0][0] <= 6 and bs[1][0] - bs[0][1] >= 5 and (bs[0][1] - bs[0][0]) <= 15:
        top = bs[1][0] - 2
    if bs[-1][1] >= h - 7 and bs[-1][0] - bs[-2][1] >= 5 and (bs[-1][1] - bs[-1][0]) <= 15:
        bottom = bs[-2][1] + 3
    if top <= 0 and bottom >= h:
        return False
    top = max(0, top); bottom = min(h, bottom)
    if bottom - top < 12:
        return False
    im.crop((0, top, im.size[0], bottom)).save(path)
    return True

def main():
    import json
    content = json.load(open('~/workspace/your_files/sfc-reformat/content.json'))
    math_files = []
    for p in content:
        for e in p['events']:
            if e.get('kind') == 'figure' and e.get('figkind') == 'math':
                math_files.append(e['file'])
    changed = 0
    for f in math_files:
        try:
            if trim(f):
                changed += 1
        except Exception as e:
            print('skip', f, e, file=sys.stderr)
    # Refresh stored dimensions so the builder scales trimmed images correctly.
    for p in content:
        for e in p['events']:
            if e.get('kind') == 'figure':
                with Image.open(e['file']) as im:
                    e['w'], e['h'] = im.size
    json.dump(content, open('~/workspace/your_files/sfc-reformat/content.json', 'w'), indent=1)
    print(f'trimmed {changed} of {len(math_files)} math figures')

if __name__ == '__main__':
    main()
