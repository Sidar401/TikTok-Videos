#!/usr/bin/env python3
"""Schneidet ein 3x2-Raster (ChatGPT, weißer Hintergrund) in 6 transparente PNGs.
Hintergrund = alles Helle, das vom Bildrand aus OHNE die dunkle Umrandung erreichbar ist
(entfernt weißen Sticker-Rand, Boden-Schatten und Funken). Alle 6 PNGs bekommen dieselbe
Leinwand, Füße unten mittig ausgerichtet.
Aufruf: maskottchen_schneiden.py <bild> <ausgabeordner> name1,name2,...,name6 [schliessen=0..3]"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter, ImageOps
from scipy import ndimage as ndi

CW, CH = 560, 900          # Leinwand je Motiv
ANKER_Y = CH - 20          # Fußlinie


def schneiden(bild, out, namen, schliessen=0):
    out = Path(out); out.mkdir(parents=True, exist_ok=True)
    P = 30
    im = ImageOps.expand(Image.open(bild).convert("RGB"), border=P, fill=(255, 255, 255))
    a = np.array(im).astype(int)
    lum = 0.299 * a[:, :, 0] + 0.587 * a[:, :, 1] + 0.114 * a[:, :, 2]
    hell = lum > 112
    if schliessen < 0:   # Weiß-Modus: nur fast weiße Pixel zählen als Hintergrund (Orange/Fell bleibt Objekt)
        hell = a.min(axis=2) > 170
    elif schliessen:   # Lücken in der schwarzen Umrandung schließen (sonst läuft der Hintergrund ins Gesicht)
        hell = ~ndi.binary_dilation(~hell, iterations=schliessen)
    lab, n = ndi.label(hell)
    rand = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    bg = np.isin(lab, list(rand))
    obj = ndi.binary_fill_holes(~bg)
    obj = ndi.binary_opening(obj, iterations=1)
    l2, m = ndi.label(obj)
    sizes = ndi.sum(obj, l2, range(1, m + 1))
    Hh, Ww = obj.shape
    zellen = {k: np.zeros_like(obj) for k in range(6)}
    for i in range(m):
        if sizes[i] < 150:
            continue
        cy, cx = ndi.center_of_mass(obj, l2, i + 1)
        k = (0 if cy < Hh / 2 else 3) + min(2, int(cx / (Ww / 3)))
        zellen[k] |= (l2 == i + 1)
    res = []
    rgb = np.array(im)
    for k, nm in enumerate(namen):
        m_ = ndi.binary_erosion(zellen[k], iterations=1)
        # Zusatzteile (kleine Objekte) nicht durch Erosion verlieren: Original-Maske ohne Erosion für kleine Teile
        ys, xs = np.where(m_)
        yb = ys.max()
        fuss = m_[yb - 90:yb + 1]
        cx = np.where(fuss.any(axis=0))[0]
        res.append((nm, m_, yb, (cx.min() + cx.max()) / 2))
    for nm, m_, yb, cxm in res:
        al = Image.fromarray((m_ * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8))
        col = Image.fromarray(rgb).convert("RGBA"); col.putalpha(al)
        canvas = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
        canvas.paste(col, (int(round(CW / 2 - cxm)), int(round(ANKER_Y - yb))), col)
        canvas.save(out / f"{nm}.png")
    print("fertig:", [r[0] for r in res])


if __name__ == "__main__":
    schneiden(sys.argv[1], sys.argv[2], sys.argv[3].split(","), int(sys.argv[4]) if len(sys.argv) > 4 else 0)
