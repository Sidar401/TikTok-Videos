import sys; sys.path.insert(0, "/home/user/tiktok-videos/scripts")
import cover_dark as cd
G, R, O = cd.G, cd.R, cd.O
L = "file:///home/user/tiktok-videos/brand/logos/"
OUT = "/home/user/tiktok-videos/renders/thumbnails/boerse-02-12-"


def chip(datei, x, y, w, h):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:#fff;border-radius:26px;box-shadow:0 0 60px #000c;z-index:4;'
            f'display:flex;align-items:center;justify-content:center"><img src="{L}{datei}" style="max-width:75%;max-height:70%"/></div>')


cd.speichern(cd.BG + cd.kopf([("BÖRSE HEUTE", None), ("DAX ERHOLT SICH", G)], y=270, gr=96)
  + f'<div style="position:absolute;left:0;top:700px;width:1080px;text-align:center;font-weight:900;font-size:230px;line-height:1;color:{G};text-shadow:0 0 80px {G}bb;z-index:5">+0,95 %</div>'
  + cd.neon(1020, "über 50-Tage-Linie", O, 80) + cd.pille(1330, "25.801 PUNKTE"), OUT + "tiktok.jpg")
cd.speichern(cd.BG + cd.kopf([("AIRBUS", None), ("HEBT AB!", G)], y=270, gr=118)
  + chip("airbus.svg", 290, 600, 500, 200)
  + f'<div style="position:absolute;left:0;top:850px;width:1080px;text-align:center;font-weight:900;font-size:230px;line-height:1;color:{G};text-shadow:0 0 80px {G}bb;z-index:5">+6,4 %</div>'
  + cd.pille(1330, "GRÖSSTER DAX-GEWINNER"), OUT + "B.jpg")
