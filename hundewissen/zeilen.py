#!/usr/bin/env python3
"""Zeilen-Zeiten aus alignment.json (ElevenLabs) -> zeilen.json. Aufruf: python3 hundewissen/zeilen.py videos/<name>"""
import json, sys
from pathlib import Path
d = Path(sys.argv[1]); a = json.load(open(d / "alignment.json"))["alignment"]
ch, st, en = a["characters"], a["character_start_times_seconds"], a["character_end_times_seconds"]
Z, cur = [], []
for c, s, e in zip(ch, st, en):
    if c == "\n":
        if cur: Z.append(cur); cur = []
    elif c.strip(): cur.append((s, e))
if cur: Z.append(cur)
zl = [[round(z[0][0], 2), round(z[-1][1], 2)] for z in Z]
(d / "zeilen.json").write_text(json.dumps(zl)); print(len(zl), zl[-1])
