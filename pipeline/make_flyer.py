#!/usr/bin/env python3
"""Flyer card: reads flyer.txt (line 1 = headline, lines 2-4 = short points; \\n allowed) and writes
assets/card.png (1080x1920 RGBA): a bright rounded card between the logo and the WhatsApp CTA band.
Run from the pipeline folder after build_overlay.py (which makes assets/overlay.png)."""
from PIL import Image, ImageDraw
import build_overlay as bo  # reuses fonts + mixed Devanagari/Latin text helpers (also rebuilds overlay.png)

W, H = 1080, 1920
lines = [l.rstrip('\n') for l in open('flyer.txt', encoding='utf-8') if l.strip()]
head, points = lines[0], lines[1:4]

c = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
def fit(t, sz, maxw):
    while bo.mw(t, sz) > maxw and sz > 30: sz -= 2
    return sz
hs = fit(head, 76, 900); ps = min(fit(p, 52, 860) for p in points) if points else 52
hh = int(hs * 1.5); ph = int(ps * 1.55)
th = 50 + hh + 30 + ph * len(points) + 40
y0 = 1350 - th
d.rounded_rectangle((60, y0, 1020, y0 + th), 44, fill=(255, 248, 225, 242), outline=(232, 160, 20, 255), width=6)
d.rounded_rectangle((60, y0, 1020, y0 + 50 + hh), 44, fill=(8, 70, 42, 245))
bo.mtext(d, (W - bo.mw(head, hs)) / 2, y0 + 26, head, hs, (255, 214, 64, 255))
y = y0 + 50 + hh + 24
for p in points:
    t = '✓ ' + p if not p.startswith('₹') else p
    bo.mtext(d, (W - bo.mw(t, ps)) / 2, y, t, ps, (20, 40, 30, 255)); y += ph
c.save('assets/card.png')
print('card top', y0, 'height', th)
