import sys; sys.path.insert(0, "/home/user/tiktok-videos/scripts")
import cover_dark as cd
G, R, O = cd.G, cd.R, cd.O
L = "file:///home/user/tiktok-videos/brand/logos/"
OUT = "/home/user/tiktok-videos/renders/thumbnails/boerse-03-12-"


def chip(datei, x, y, w, h):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:#fff;border-radius:26px;box-shadow:0 0 60px #000c;z-index:4;'
            f'display:flex;align-items:center;justify-content:center"><img src="{L}{datei}" style="max-width:75%;max-height:70%"/></div>')


cd.speichern(cd.BG + cd.kopf([("BÖRSE HEUTE", None), ("DAX BREMST AB", O)], y=270, gr=104)
  + f'<div style="position:absolute;left:0;top:700px;width:1080px;text-align:center;font-weight:900;font-size:240px;line-height:1;color:{O};text-shadow:0 0 80px {O}bb;z-index:5">+0,04 %</div>'
  + cd.neon(1020, "Gewinne abgegeben", R, 84) + cd.pille(1330, "25.813 PUNKTE"), OUT + "tiktok.jpg")
cd.speichern(cd.BG + cd.kopf([("CYBER-WARNUNG", None), ("DRÜCKT DEN DAX", R)], y=270, gr=92)
  + chip("infineon.svg", 100, 640, 400, 190) + chip("siemens-energy.svg", 580, 640, 400, 190)
  + cd.neon(900, "Gefragt: Infineon ▲", G, 80) + cd.neon(1050, "NSA warnt: Verschlüsselung", R, 60) + cd.pille(1380, "DAX · 03.12."), OUT + "B.jpg")
