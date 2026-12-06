"""Digitaler Euro – 3 Hochformat-Cover im Wochenend-/Huang-Stil (Foto-Kreis + Logo-Aufkleber, ORANGE Akzente, keine Pille)."""
import sys; sys.path.insert(0, "/home/user/tiktok-videos/scripts")
import cover_dark as cd
G, R, O = cd.G, cd.R, cd.O
B = "/home/user/tiktok-videos/brand/"
OUT = "/home/user/tiktok-videos/renders/thumbnails/digitaler-euro-v6-"
m = lambda d: (1080 - d) // 2


def kreis(pfad, farbe=O, pos="50% 50%", d=680, top=620, x=None):
    x = m(d) if x is None else x
    return (f'<div style="position:absolute;left:{x}px;top:{top}px;width:{d}px;height:{d}px;border-radius:50%;overflow:hidden;border:14px solid {farbe};box-shadow:0 0 90px {farbe}88,0 40px 90px #000c;z-index:3">'
            f'<img src="file://{B}{pfad}" style="width:100%;height:100%;object-fit:cover;object-position:{pos}"/></div>')


def aufkleber(datei, x, y, h=70, rot=-6):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;z-index:6;transform:rotate({rot}deg);padding:12px 26px;background:#fff;border-radius:16px;box-shadow:0 16px 40px #000a">'
            f'<img src="file://{B}logos/{datei}" style="height:{h}px;display:block"/></div>')


# 1: Euro-Münzen/Scheine
cd.speichern(cd.BG + cd.kopf([("DER DIGITALE", None), ("EURO", O)], y=270, gr=124) + kreis("hintergruende/frei-euro.jpg")
  + aufkleber("ezb.svg", 20, 1150, 70, -6) + aufkleber("flagge-eu.svg", 700, 1200, 70, 5)
  + cd.neon(1500, "Was wird aus Bargeld?", "#fff", 72), OUT + "1.jpg")
# 2: Geldschein
cd.speichern(cd.BG + cd.kopf([("BARGELD", None), ("WEG?", O)], y=270, gr=150) + kreis("hintergruende/frei-50euro.jpg")
  + aufkleber("ezb.svg", 20, 1150, 70, -6) + cd.neon(1500, "Der digitale Euro", "#fff", 76), OUT + "2.jpg")
# 3: Smartphone
cd.speichern(cd.BG + cd.kopf([("DAS PLANT", None), ("DIE EZB", O)], y=270, gr=124) + kreis("hintergruende/frei-smartphone.jpg")
  + aufkleber("ezb.svg", 20, 1150, 70, -6) + aufkleber("flagge-eu.svg", 700, 1200, 70, 5)
  + cd.neon(1500, "Haltegrenze &middot; Datenschutz", "#fff", 64), OUT + "3.jpg")
