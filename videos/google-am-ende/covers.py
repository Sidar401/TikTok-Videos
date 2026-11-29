import sys; sys.path.insert(0, "/home/user/tiktok-videos/scripts")
import cover_dark as cd
G, R, O = cd.G, cd.R, cd.O
L = "file:///home/user/tiktok-videos/brand/logos/"
OUT = "/home/user/tiktok-videos/renders/thumbnails/google-am-ende-"


def chip(datei, x, y, w, h):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:#fff;border-radius:26px;box-shadow:0 0 60px #000c;z-index:4;'
            f'display:flex;align-items:center;justify-content:center"><img src="{L}{datei}" style="max-width:80%;max-height:70%"/></div>')


# A: Google am Ende?
cd.speichern(cd.BG + cd.kopf([("IST GOOGLE", None), ("AM ENDE?", R)], y=270, gr=118)
  + chip("google.svg", 290, 590, 500, 200)
  + f'<div style="position:absolute;left:0;top:850px;width:1080px;text-align:center;font-weight:900;font-size:300px;line-height:1;color:{R};text-shadow:0 0 80px {R}bb;z-index:5">−34 %</div>'
  + cd.pille(1520, "AKTIE SEIT MAI"), OUT + "tiktok.jpg")
# B: Aktie runter, Cloud hoch
cd.speichern(cd.BG + cd.kopf([("AKTIE ▼ CLOUD ▲", None), ("WAS STIMMT?", O)], y=270, gr=90)
  + cd.neon(660, "Aktie: −34 %", R, 118) + cd.neon(850, "Cloud: +103 %", G, 118)
  + chip("google.svg", 290, 1050, 500, 200) + cd.pille(1520, "GOOGLE · Q3 2026"), OUT + "B.jpg")
