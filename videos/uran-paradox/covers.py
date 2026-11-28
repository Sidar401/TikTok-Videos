import sys; sys.path.insert(0, "/home/user/tiktok-videos/scripts")
import cover_dark as cd
G, R, O = cd.G, cd.R, cd.O
L = "file:///home/user/tiktok-videos/brand/logos/"
OUT = "/home/user/tiktok-videos/renders/thumbnails/uran-paradox-"


def chip(datei, x, y, w=420, h=170):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:#fff;border-radius:24px;box-shadow:0 0 60px #000c;z-index:4;'
            f'display:flex;align-items:center;justify-content:center"><img src="{L}{datei}" style="max-width:80%;max-height:70%"/></div>')


# A: Rekordpreis, Aktien fallen
cd.speichern(cd.BG + cd.kopf([("URAN-REKORD", G), ("AKTIEN FALLEN!", None)], y=270, gr=96)
  + f'<div style="position:absolute;left:0;top:640px;width:1080px;text-align:center;font-weight:900;font-size:250px;line-height:1;color:{G};text-shadow:0 0 70px {G}99;z-index:5">99 $</div>'
  + cd.neon(920, "pro Pfund", "#cbd5e1", 60)
  + f'<div style="position:absolute;left:0;top:1060px;width:1080px;text-align:center;font-weight:900;font-size:210px;line-height:1;color:{R};text-shadow:0 0 70px {R}99;z-index:5">−23 %</div>'
  + cd.pille(1520, "URAN-AKTIEN-FONDS"), OUT + "tiktok.jpg")
# B: Cameco + Kazatomprom
cd.speichern(cd.BG + cd.kopf([("URAN-PARADOX", None), ("WARUM FALLEN SIE?", O)], y=270, gr=90)
  + chip("cameco.svg", 90, 650) + chip("kazatomprom.svg", 570, 650)
  + cd.neon(960, "Preis: Rekord", G, 100) + cd.neon(1120, "Aktien: ▼", R, 100) + cd.pille(1520, "CAMECO · KAZATOMPROM"), OUT + "B.jpg")
