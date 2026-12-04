# -*- coding: utf-8 -*-
"""JUN'S TOUR — 태항산 트레킹 모바일 브로슈어 web asset builder.

usage:  python3 sites/junstour/tools/build_assets_taihangshan.py
"""
import os
from PIL import Image, ImageOps

WS = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
SRC = os.path.join(WS, 'documents/taihangshan-brochure-premium/assets/src')
LOGO = os.path.join(WS, 'documents/taihangshan-brochure-premium/assets')
OUT = os.path.join(WS, 'sites/junstour/taihangshan-2027-05/assets')
IMG = os.path.join(OUT, 'img')
os.makedirs(IMG, exist_ok=True)

# key, source file, delivered size, focus (cx, cy in 0..1), quality
JOBS = [
    ('hero',          'cover_src.jpg',      (1080, 1620), (0.50, 0.55), 84),
    ('canyon-pagoda', 'canyon_pagoda.jpg',  (1000, 750),  (0.50, 0.50), 82),
    ('redstone-pano', 'redstone_pano.jpg',  (1000, 750),  (0.50, 0.52), 84),
    ('grand-fall',    'grand_fall.jpg',     (1000, 667),  (0.52, 0.45), 82),
    ('pagoda-forest', 'pagoda_forest.jpg',  (860, 860),   (0.50, 0.50), 82),
    ('wangmangling',  'wangmangling.jpg',   (1000, 667),  (0.50, 0.50), 82),
    ('hikers',        'hikers.jpg',         (1000, 750),  (0.50, 0.60), 82),
    ('taohua-walk',   'taohua_walk.jpg',    (1000, 667),  (0.50, 0.55), 82),
    ('taohua-walk2',  'taohua_walk2.jpg',   (1000, 667),  (0.50, 0.60), 82),
    ('xiyagou-fall',  'xiyagou_fall.jpg',   (1000, 750),  (0.50, 0.50), 82),
    ('canyon-mist',   'canyon_mist.jpg',    (1000, 563),  (0.50, 0.55), 82),
    ('taohua-stream', 'taohua_stream.jpg',  (1000, 750),  (0.50, 0.50), 84),
    ('canyon-green',  'canyon_green.jpg',   (1000, 667),  (0.50, 0.55), 82),
]


def crop_focus(im, ratio, focus):
    w, h = im.size
    if w / h > ratio:
        cw, ch = int(h * ratio), h
    else:
        cw, ch = w, int(w / ratio)
    cx, cy = focus[0] * w, focus[1] * h
    left = min(max(0, cx - cw / 2), w - cw)
    top = min(max(0, cy - ch / 2), h - ch)
    return im.crop((int(left), int(top), int(left + cw), int(top + ch)))


def save(im, path, quality):
    im.convert('RGB').save(path, 'JPEG', quality=quality, optimize=True,
                           progressive=True, subsampling='4:2:0')
    kb = os.path.getsize(path) / 1024
    print(f'  {os.path.basename(path):22s} {im.size[0]}x{im.size[1]:<5d} {kb:6.0f} KB')
    return kb


total = 0
print('photos →', IMG)
for key, src, size, focus, q in JOBS:
    im = ImageOps.exif_transpose(Image.open(os.path.join(SRC, src)))
    im = crop_focus(im, size[0] / size[1], focus).resize(size, Image.LANCZOS)
    total += save(im, os.path.join(IMG, key + '.jpg'), q)

# Open Graph card 1200x630 — 협곡과 절벽이 함께 읽히도록
og = ImageOps.exif_transpose(Image.open(os.path.join(SRC, 'cover_src.jpg')))
og = crop_focus(og, 1200 / 630, (0.50, 0.42)).resize((1200, 630), Image.LANCZOS)
total += save(og, os.path.join(OUT, 'og.jpg'), 86)

for name in ('logo_white', 'logo_navy', 'logo_gold'):
    src = os.path.join(LOGO, name + '.png')
    Image.open(src).save(os.path.join(OUT, name + '.png'), optimize=True)
    kb = os.path.getsize(os.path.join(OUT, name + '.png')) / 1024
    total += kb
    print(f'  {name}.png{"":12s} {kb:6.0f} KB')

print(f'total {total/1024:.2f} MB')
