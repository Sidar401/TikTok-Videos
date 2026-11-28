import sys; sys.path.insert(0, "/home/user/tiktok-videos/scripts")
import cover_dark as cd
G, R, O = cd.G, cd.R, cd.O
L = "file:///home/user/tiktok-videos/brand/logos/"
OUT = "/home/user/tiktok-videos/renders/thumbnails/amazon-black-friday-"


def chip(datei, x, y, w, h):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:#fff;border-radius:26px;box-shadow:0 0 60px #000c;z-index:4;'
            f'display:flex;align-items:center;justify-content:center"><img src="{L}{datei}" style="max-width:80%;max-height:70%"/></div>')


UP = [(0.0, 0.95), (0.2, 0.8), (0.35, 0.86), (0.55, 0.55), (0.7, 0.62), (0.85, 0.3), (1.0, 0.06)]
# A: Amazon +4 %
cd.speichern(cd.BG_GRUEN + cd.kopf([("AMAZON GEWINNT", None), ("BLACK FRIDAY!", G)], y=270, gr=88)
  + chip("amazon.svg", 290, 590, 500, 200)
  + f'<div style="position:absolute;left:0;top:840px;width:1080px;text-align:center;font-weight:900;font-size:300px;line-height:1;color:{G};text-shadow:0 0 80px {G}bb;z-index:5">+4 %</div>'
  + cd.pille(1520, "AKTIE AM FREITAG"), OUT + "tiktok.jpg")
# B: 12,9 Mrd.
cd.speichern(cd.BG + cd.kopf([("BLACK FRIDAY", None), ("RIESEN-UMSATZ?", O)], y=270, gr=90)
  + cd.coin(340, 640, 400, zeichen="$")
  + cd.neon(1100, "12,9 Mrd. $", G, 130) + cd.neon(1260, "Prognose Online-Umsatz", "#cbd5e1", 54) + cd.pille(1520, "NUR IN DEN USA"), OUT + "B.jpg")
