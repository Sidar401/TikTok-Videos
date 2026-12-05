#!/usr/bin/env python3
"""2x3-Szenenbogen (Person + Hund getrennt) schneiden: Teile werden nach ihrer Mitte einer Zelle zugeordnet.
Aufruf: python3 hundewissen/szenen_schneiden.py <bogen.png> n1 n2 n3 n4 n5 n6  [XS=x1,x2 YS=y]"""
import sys, os, numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as nd
src, names = sys.argv[1], sys.argv[2:]
im = Image.open(src).convert('RGB'); a = np.asarray(im).astype(int); H, W = a.shape[:2]
weiss = (a.min(axis=2) > 236) & (a.max(axis=2) - a.min(axis=2) < 18)
lab, _ = nd.label(weiss); rand = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
fg = ~np.isin(lab, list(rand))
l, n = nd.label(fg); s = nd.sum(fg, l, range(1, n + 1)); com = nd.center_of_mass(fg, l, range(1, n + 1))
xs = [int(v) for v in os.environ.get('XS', f'{W//3},{2*W//3}').split(',')]; ys = int(os.environ.get('YS', H // 2))
for k in range(6):
    r, c = divmod(k, 3); keep = np.zeros_like(fg)
    for i in range(n):
        if s[i] < 300: continue
        cy, cx = com[i]; cc = sum(cx > x for x in xs); rr = int(cy > ys)
        if (rr, cc) == (r, c): keep |= (l == i + 1)
    al = Image.fromarray((keep * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8))
    t = im.copy(); t.putalpha(al); t = t.crop(t.getbbox()); t.save(f'brand/aussie/{names[k]}.png'); print(names[k], t.size)
