import sys; sys.path.insert(0, "/home/user/tiktok-videos/scripts")
import cover_dark as cd
G, R, O = cd.G, cd.R, cd.O
L = "file:///home/user/tiktok-videos/brand/logos/"
OUT = "/home/user/tiktok-videos/renders/thumbnails/cyber-quanten-"


def chip(datei, x, y, w, h):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:#fff;border-radius:26px;box-shadow:0 0 60px #000c;z-index:4;'
            f'display:flex;align-items:center;justify-content:center"><img src="{L}{datei}" style="max-width:75%;max-height:70%"/></div>')


cd.speichern(cd.BG + cd.kopf([("SIE SPEICHERN", None), ("DEINE DATEN", R)], y=270, gr=112)
  + f'<div style="position:absolute;left:0;top:700px;width:1080px;text-align:center;font-weight:900;font-size:230px;line-height:1;color:{R};text-shadow:0 0 80px {R}bb;z-index:5">2035</div>'
  + cd.neon(980, "dann verboten", R, 84) + cd.neon(1110, "Heutige Verschlüsselung", "#ffffff", 58) + cd.pille(1380, "QUANTEN-GEFAHR"), OUT + "A.jpg")
cd.speichern(cd.BG + cd.kopf([("NSA WARNT", None), ("VOR DATEN-KLAU", R)], y=270, gr=104)
  + chip("nsa.svg", 340, 640, 400, 300)
  + cd.neon(1030, "Verboten nach 2035", R, 84) + cd.neon(1160, "Cyber-Aktien gefragt ▲", G, 64) + cd.pille(1420, "DATEN-ERNTE"), OUT + "B.jpg")
