"""Börsenwoche – weitere Varianten im Huang-Stil (kein Plus-Zeichen, keine Pille)."""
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


# C: Mix – Frankfurt + Nvidia-Aufkleber
cd.speichern(cd.BG_GRUEN + cd.kopf([("DAX STEIGT,", None), ("NVIDIA FÄLLT", R)], y=270, gr=112) + kreis("hintergruende/frankfurt-skyline.jpg", G)
  + aufkleber("nvidia.svg", 40, 1010, 64) + cd.neon(1230, "2 %", G, 240) + cd.neon(1510, "Dax &middot; Woche", "#fff", 70), OUT + "C.jpg")
# D: Jensen Huang
cd.speichern(cd.BG + cd.kopf([("NVIDIA", None), ("BRICHT EIN", R)], y=270, gr=132) + kreis("fotos/jensen-huang.jpg", R, "50% 18%")
  + aufkleber("nvidia.svg", 40, 1010, 64) + cd.neon(1230, "&minus;8 %", R, 240) + cd.neon(1510, "an einem Tag", "#fff", 70), OUT + "D.jpg")
# E: Wall Street
cd.speichern(cd.BG + cd.kopf([("WALL STREET", None), ("WACKELT", R)], y=270, gr=124) + kreis("hintergruende/nyse.jpg", R)
  + aufkleber("nasdaq.svg", 40, 1010, 64) + cd.neon(1230, "&minus;2,6 %", R, 220) + cd.neon(1510, "Nasdaq 100 &middot; Freitag", "#fff", 66), OUT + "E.jpg")
# F: zwei Kreise
cd.speichern(cd.BG + cd.kopf([("DAX STEIGT,", None), ("USA FÄLLT", R)], y=270, gr=112)
  + kreis("hintergruende/frankfurt-skyline.jpg", G, d=420, top=620, x=60) + kreis("hintergruende/nyse.jpg", R, d=420, top=620, x=600)
  + (cd.neon(1130, "2 %", G, 190).replace("left:40px;top", "left:-270px;top")) + (cd.neon(1130, "&minus;2,6 %", R, 150).replace("left:40px;top", "left:300px;top").replace("width:1000px", "width:760px"))
  + cd.neon(1480, "Die Börsenwoche", "#fff", 70), OUT + "F.jpg")
