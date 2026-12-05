"""Börsenwoche – 4 Varianten, OBEN immer 'DIE BÖRSENWOCHE' (Nutzer 05.12.)."""
import sys; sys.path.insert(0, "/home/user/tiktok-videos/scripts")
import cover_dark as cd
G, R, O = cd.G, cd.R, cd.O
B = "/home/user/tiktok-videos/brand/"
OUT = "/home/user/tiktok-videos/renders/thumbnails/boerse-woche-49-"
m = lambda d: (1080 - d) // 2


def kreis(pfad, farbe, pos="50% 50%", d=560, top=590, x=None):
    x = m(d) if x is None else x
    return (f'<div style="position:absolute;left:{x}px;top:{top}px;width:{d}px;height:{d}px;border-radius:50%;overflow:hidden;border:14px solid {farbe};box-shadow:0 0 90px {farbe}88,0 40px 90px #000c;z-index:3">'
            f'<img src="file://{B}{pfad}" style="width:100%;height:100%;object-fit:cover;object-position:{pos}"/></div>')


def aufkleber(datei, x, y, h=64, rot=-6):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;z-index:6;transform:rotate({rot}deg);padding:12px 26px;background:#fff;border-radius:16px;box-shadow:0 16px 40px #000a">'
            f'<img src="file://{B}logos/{datei}" style="height:{h}px;display:block"/></div>')


def kopf(farbe):
    return cd.kopf([("DIE BÖRSEN-", None), ("WOCHE", farbe)], y=270, gr=124)


# G: Frankfurt bei Nacht, Dax
cd.speichern(cd.BG_GRUEN + kopf(G) + kreis("hintergruende/frei-frankfurt-nacht.jpg", G)
  + aufkleber("flagge-deutschland.svg", 40, 1010, 64) + cd.neon(1230, "2 %", G, 240) + cd.neon(1510, "Dax &middot; 2. Gewinnwoche", "#fff", 66), OUT + "G.jpg")
# H: Wall Street, Nasdaq
cd.speichern(cd.BG + kopf(R) + kreis("hintergruende/nyse.jpg", R)
  + aufkleber("nasdaq.svg", 40, 1010, 64) + cd.neon(1230, "&minus;2,6 %", R, 220) + cd.neon(1510, "Nasdaq 100 &middot; Freitag", "#fff", 66), OUT + "H.jpg")
# I: Huang / Nvidia
cd.speichern(cd.BG + kopf(R) + kreis("fotos/jensen-huang.jpg", R, "50% 18%")
  + aufkleber("nvidia.svg", 40, 1010, 64) + cd.neon(1230, "&minus;8 %", R, 240) + cd.neon(1510, "Nvidia &middot; Freitag", "#fff", 66), OUT + "I.jpg")
# J: zwei Kreise
cd.speichern(cd.BG + kopf(O)
  + kreis("hintergruende/frankfurt-skyline.jpg", G, d=420, top=620, x=60) + kreis("hintergruende/nyse.jpg", R, d=420, top=620, x=600)
  + (cd.neon(1130, "2 %", G, 190).replace("left:40px;top", "left:-270px;top")) + (cd.neon(1130, "&minus;2,6 %", R, 150).replace("left:40px;top", "left:300px;top").replace("width:1000px", "width:760px"))
  + cd.neon(1480, "Dax &middot; Nasdaq", "#fff", 66), OUT + "J.jpg")
