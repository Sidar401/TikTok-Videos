import sys; sys.path.insert(0, "/home/user/tiktok-videos/scripts")
import cover_dark as cd
G, R, O = cd.G, cd.R, cd.O
L = "file:///home/user/tiktok-videos/brand/logos/"
OUT = "/home/user/tiktok-videos/renders/thumbnails/boerse-30-11-"


def chip(datei, x, y, w, h):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:#fff;border-radius:26px;box-shadow:0 0 60px #000c;z-index:4;'
            f'display:flex;align-items:center;justify-content:center"><img src="{L}{datei}" style="max-width:75%;max-height:70%"/></div>')


# A: Dax + November
cd.speichern(cd.BG + cd.kopf([("BÖRSE HEUTE", None), ("DAX IM MINUS", R)], y=270, gr=112)
  + f'<div style="position:absolute;left:0;top:700px;width:1080px;text-align:center;font-weight:900;font-size:240px;line-height:1;color:{R};text-shadow:0 0 80px {R}bb;z-index:5">−0,3 %</div>'
  + cd.neon(1020, "November: −1,7 %", R, 90) + cd.pille(1330, "25.374 PUNKTE"), OUT + "tiktok.jpg")
# B: Chip-Werte
cd.speichern(cd.BG + cd.kopf([("CHIP-WERTE", None), ("STÜTZEN DEN DAX", G)], y=270, gr=90)
  + chip("infineon.svg", 100, 640, 400, 190) + chip("siemens-energy.svg", 580, 640, 400, 190)
  + cd.neon(900, "Infineon +2,1 %", G, 96) + cd.neon(1060, "MTU −5 %", R, 110) + cd.pille(1380, "DAX · 30.11."), OUT + "B.jpg")
