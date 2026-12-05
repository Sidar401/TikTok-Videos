"""Börsen-Cover im 'Huang-Stil' (Nutzer 05.12.): Foto-Kreis + Logo-Aufkleber + große Neon-Zahl, KEINE orange Pille."""
import sys; sys.path.insert(0, "/home/user/tiktok-videos/scripts")
import cover_dark as cd
G, R, O = cd.G, cd.R, cd.O
B = "/home/user/tiktok-videos/brand/"
OUT = "/home/user/tiktok-videos/renders/thumbnails/boerse-woche-49-"
m = lambda d: (1080 - d) // 2


def kreis(bild, farbe, pos="50% 50%", d=560, top=590):
    return (f'<div style="position:absolute;left:{m(d)}px;top:{top}px;width:{d}px;height:{d}px;border-radius:50%;overflow:hidden;border:14px solid {farbe};box-shadow:0 0 90px {farbe}88,0 40px 90px #000c;z-index:3">'
            f'<img src="file://{B}hintergruende/{bild}" style="width:100%;height:100%;object-fit:cover;object-position:{pos}"/></div>')


def aufkleber(datei, x, y, h=64, rot=-6):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;z-index:6;transform:rotate({rot}deg);padding:12px 26px;background:#fff;border-radius:16px;box-shadow:0 16px 40px #000a">'
            f'<img src="file://{B}logos/{datei}" style="height:{h}px;display:block"/></div>')


cd.speichern(cd.BG_GRUEN + cd.kopf([("DIE BÖRSEN-", None), ("WOCHE", G)], y=270, gr=124) + kreis("frankfurt-skyline.jpg", G)
  + aufkleber("flagge-deutschland.svg", 40, 1010, 64)
  + cd.neon(1230, "+2 %", G, 240) + cd.neon(1510, "Dax &middot; 25.917", "#fff", 70), OUT + "tiktok.jpg")
cd.speichern(cd.BG + cd.kopf([("USA", None), ("WACKELN", R)], y=270, gr=132) + kreis("nyse.jpg", R)
  + aufkleber("nvidia.svg", 40, 1010, 64)
  + cd.neon(1230, "&minus;8 %", R, 240) + cd.neon(1510, "Nvidia &middot; Nasdaq &minus;2,6 %", "#fff", 62), OUT + "B.jpg")
