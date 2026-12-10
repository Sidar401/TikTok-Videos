"""Börsenrückblick 07.12.: 2 Cover (Foto-Kreis + Logo-Aufkleber, ORANGE, keine Pille)."""
import sys; sys.path.insert(0, "/home/user/tiktok-videos/scripts")
import cover_dark as cd
G, R, O = cd.G, cd.R, cd.O
B = "/home/user/tiktok-videos/brand/"
OUT = "/home/user/tiktok-videos/renders/thumbnails/boerse-10-12-"
m = lambda d: (1080 - d) // 2


def kreis(pfad, farbe=O, pos="50% 50%", d=680, top=620):
    return (f'<div style="position:absolute;left:{m(d)}px;top:{top}px;width:{d}px;height:{d}px;border-radius:50%;overflow:hidden;border:14px solid {farbe};box-shadow:0 0 90px {farbe}88,0 40px 90px #000c;z-index:3">'
            f'<img src="file://{B}{pfad}" style="width:100%;height:100%;object-fit:cover;object-position:{pos}"/></div>')


def aufkleber(datei, x, y, h=70, rot=-6):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;z-index:6;transform:rotate({rot}deg);padding:12px 26px;background:#fff;border-radius:16px;box-shadow:0 16px 40px #000a">'
            f'<img src="file://{B}logos/{datei}" style="height:{h}px;display:block"/></div>')


cd.speichern(cd.BG + cd.kopf([("DAX RUTSCHT", None), ("KRÄFTIG AB", O)], y=270, gr=112) + kreis("hintergruende/frei-frankfurt-nacht.jpg", R)
  + aufkleber("flagge-deutschland.svg", 30, 1130, 90, -6) + cd.neon(1500, "&minus;1,43 %", R, 120), OUT + "A.jpg")
cd.speichern(cd.BG + cd.kopf([("ZINS- &amp; KI-SORGEN", None), ("DRÜCKEN DEN DAX", O)], y=270, gr=84) + kreis("hintergruende/frankfurt-skyline.jpg", O)
  + aufkleber("sap.svg", 30, 1150, 90, -6) + aufkleber("fed.png", 700, 1190, 90, 5) + cd.neon(1500, "SAP &minus;3,4 %", R, 100), OUT + "B.jpg")
