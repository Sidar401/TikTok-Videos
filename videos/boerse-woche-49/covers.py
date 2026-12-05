import sys; sys.path.insert(0, "/home/user/tiktok-videos/scripts")
import cover_dark as cd
G, R, O = cd.G, cd.R, cd.O
L = "file:///home/user/tiktok-videos/brand/logos/"
OUT = "/home/user/tiktok-videos/renders/thumbnails/boerse-woche-49-"
m = lambda d: (1080 - d) // 2


def chip(datei, x, y, w, h):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:#fff;border-radius:26px;box-shadow:0 0 60px #000c;z-index:4;'
            f'display:flex;align-items:center;justify-content:center"><img src="{L}{datei}" style="max-width:75%;max-height:70%"/></div>')


cd.speichern(cd.BG_GRUEN + cd.kopf([("DIE BÖRSENWOCHE", None), ("IN 60 SEKUNDEN", G)], y=270, gr=104)
  + f'<div style="position:absolute;left:0;top:760px;width:1080px;text-align:center;font-weight:900;font-size:290px;line-height:1;color:{G};text-shadow:0 0 80px {G}bb;z-index:5">+2 %</div>'
  + cd.neon(1150, "Dax · 2. Gewinnwoche", O, 84) + cd.pille(1520, "25.917 PUNKTE"), OUT + "tiktok.jpg")
cd.speichern(cd.BG + cd.kopf([("DAX STEIGT,", None), ("USA WACKELN", R)], y=270, gr=112)
  + chip("nvidia.svg", 100, 640, 400, 190) + chip("nasdaq.svg", 580, 640, 400, 190)
  + cd.neon(920, "Nvidia −8 %", R, 160) + cd.neon(1150, "Nasdaq 100 −2,6 %", R, 88) + cd.pille(1520, "KW 49 · 05.12."), OUT + "B.jpg")
