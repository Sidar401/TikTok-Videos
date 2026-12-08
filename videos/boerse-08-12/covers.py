"""Börsenrückblick 07.12.: 2 Cover (Foto-Kreis + Logo-Aufkleber, ORANGE, keine Pille)."""
import sys; sys.path.insert(0, "/home/user/tiktok-videos/scripts")
import cover_dark as cd
G, R, O = cd.G, cd.R, cd.O
B = "/home/user/tiktok-videos/brand/"
OUT = "/home/user/tiktok-videos/renders/thumbnails/boerse-08-12-"
m = lambda d: (1080 - d) // 2


def kreis(pfad, farbe=O, pos="50% 50%", d=680, top=620):
    return (f'<div style="position:absolute;left:{m(d)}px;top:{top}px;width:{d}px;height:{d}px;border-radius:50%;overflow:hidden;border:14px solid {farbe};box-shadow:0 0 90px {farbe}88,0 40px 90px #000c;z-index:3">'
            f'<img src="file://{B}{pfad}" style="width:100%;height:100%;object-fit:cover;object-position:{pos}"/></div>')


def aufkleber(datei, x, y, h=70, rot=-6):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;z-index:6;transform:rotate({rot}deg);padding:12px 26px;background:#fff;border-radius:16px;box-shadow:0 16px 40px #000a">'
            f'<img src="file://{B}logos/{datei}" style="height:{h}px;display:block"/></div>')


cd.speichern(cd.BG + cd.kopf([("DAX KOMMT", None), ("NICHT WEITER", O)], y=270, gr=104) + kreis("hintergruende/frei-frankfurt-nacht.jpg", O)
  + aufkleber("flagge-deutschland.svg", 30, 1130, 90, -6) + cd.neon(1500, "&minus;0,16 %", R, 120), OUT + "A.jpg")
cd.speichern(cd.BG + cd.kopf([("THYSSENKRUPP", None), ("BRICHT EIN", O)], y=270, gr=100) + kreis("hintergruende/frei-frankfurt-skyline.jpg" if False else "hintergruende/frankfurt-skyline.jpg", R)
  + aufkleber("thyssenkrupp.svg", 30, 1130, 110, -6) + cd.neon(1500, "&minus;11 %", R, 120), OUT + "B.jpg")
