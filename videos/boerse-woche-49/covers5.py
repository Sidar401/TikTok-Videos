"""Börsenwoche – 4 Varianten OHNE Zahlen, oben 'DIE BÖRSENWOCHE' (Nutzer 05.12.)."""
import sys; sys.path.insert(0, "/home/user/tiktok-videos/scripts")
import cover_dark as cd
G, R, O = cd.G, cd.R, cd.O
B = "/home/user/tiktok-videos/brand/"
OUT = "/home/user/tiktok-videos/renders/thumbnails/boerse-woche-49-"
m = lambda d: (1080 - d) // 2


def kreis(pfad, farbe, pos="50% 50%", d=680, top=620, x=None):
    x = m(d) if x is None else x
    return (f'<div style="position:absolute;left:{x}px;top:{top}px;width:{d}px;height:{d}px;border-radius:50%;overflow:hidden;border:14px solid {farbe};box-shadow:0 0 90px {farbe}88,0 40px 90px #000c;z-index:3">'
            f'<img src="file://{B}{pfad}" style="width:100%;height:100%;object-fit:cover;object-position:{pos}"/></div>')


def aufkleber(datei, x, y, h=70, rot=-6):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;z-index:6;transform:rotate({rot}deg);padding:12px 26px;background:#fff;border-radius:16px;box-shadow:0 16px 40px #000a">'
            f'<img src="file://{B}logos/{datei}" style="height:{h}px;display:block"/></div>')


def kopf(farbe):
    return cd.kopf([("DIE BÖRSEN-", None), ("WOCHE", farbe)], y=270, gr=124)


# K: Wall Street + zwei Logos
cd.speichern(cd.BG + kopf(O) + kreis("hintergruende/nyse.jpg", O)
  + aufkleber("nasdaq.svg", 20, 1060, 70, -6) + aufkleber("nvidia.svg", 560, 1150, 70, 5)
  + cd.neon(1500, "Wall Street &middot; Nvidia", "#fff", 80), OUT + "K.jpg")
# L: Frankfurt nachts
cd.speichern(cd.BG_GRUEN + kopf(G) + kreis("hintergruende/frei-frankfurt-nacht.jpg", G)
  + aufkleber("flagge-deutschland.svg", 40, 1100, 70, -6) + cd.neon(1500, "Was im Dax passiert ist", "#fff", 76), OUT + "L.jpg")
# M: Jensen Huang groß
cd.speichern(cd.BG + kopf(R) + kreis("fotos/jensen-huang.jpg", R, "50% 18%")
  + aufkleber("nvidia.svg", 40, 1100, 70, -6) + cd.neon(1500, "Der Absturz von Nvidia", "#fff", 76), OUT + "M.jpg")
# N: zwei Kreise mit Flaggen
cd.speichern(cd.BG + kopf(O)
  + kreis("hintergruende/frei-frankfurt-nacht.jpg", G, d=440, top=620, x=50) + kreis("hintergruende/nyse.jpg", R, d=440, top=620, x=590)
  + aufkleber("flagge-deutschland.svg", 80, 1100, 64, -6) + aufkleber("flagge-usa.svg", 780, 1100, 64, 6)
  + cd.neon(1500, "Dax gegen Wall Street", "#fff", 76), OUT + "N.jpg")
