#!/usr/bin/env python3
"""Findet Bilder mit geradem Schnitt-Rand (abgeschnittene Person/Hund). Aufruf: python3 hundewissen/schnitt_check.py [dateien...]"""
import sys, glob, numpy as np
from PIL import Image
fs = sys.argv[1:] or sorted(glob.glob("brand/aussie/*.png") + glob.glob("brand/themen/*.png"))
for f in fs:
    a = np.asarray(Image.open(f).convert("RGBA"))[:, :, 3] > 60
    h, w = a.shape; bad = []
    for name, line, n in [("links", a[:, :4].any(1), h), ("rechts", a[:, -4:].any(1), h), ("oben", a[:4].any(0), w), ("unten", a[-4:].any(0), w)]:
        run = m = 0
        for v in line: run = run + 1 if v else 0; m = max(m, run)
        if m > 0.12 * n and name != "unten": bad.append(f"{name} {m}px")
    if bad: print("SCHNITT:", f, ", ".join(bad))
