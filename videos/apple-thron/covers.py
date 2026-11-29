import sys; sys.path.insert(0, "/home/user/tiktok-videos/scripts")
import cover_dark as cd
G, R, O = cd.G, cd.R, cd.O
L = "file:///home/user/tiktok-videos/brand/logos/"
OUT = "/home/user/tiktok-videos/renders/thumbnails/apple-thron-"


def chip(datei, x, y, w, h):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:#fff;border-radius:26px;box-shadow:0 0 60px #000c;z-index:4;'
            f'display:flex;align-items:center;justify-content:center"><img src="{L}{datei}" style="max-width:70%;max-height:70%"/></div>')


# A: Thron
cd.speichern(cd.BG + cd.kopf([("APPLE", None), ("NIMMT NVIDIA", None), ("DEN THRON!", O)], y=270, gr=112)
  + chip("apple.svg", 100, 730, 400, 200) + chip("nvidia.svg", 580, 730, 400, 200)
  + f'<div style="position:absolute;left:0;top:990px;width:1080px;text-align:center;font-weight:900;font-size:250px;line-height:1;color:{G};text-shadow:0 0 80px {G}bb;z-index:5">5,08</div>'
  + cd.pille(1330, "BILLIONEN $ BÖRSENWERT"), OUT + "tiktok.jpg")
# B: Vergleich
cd.speichern(cd.BG + cd.kopf([("WER IST", None), ("PLATZ 1?", O)], y=270, gr=130)
  + cd.neon(660, "Apple: 5,08", G, 118) + cd.neon(850, "Nvidia: 4,82", R, 118)
  + chip("apple.svg", 100, 1080, 400, 200) + chip("nvidia.svg", 580, 1080, 400, 200) + cd.pille(1450, "BILLIONEN $ · 20.11."), OUT + "B.jpg")
