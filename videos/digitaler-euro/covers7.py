"""Digitaler Euro – 5 weitere Hochformat-Ideen (v7), ohne Pille, orange Marke."""
import sys; sys.path.insert(0, "/home/user/tiktok-videos/scripts")
import cover_dark as cd
G, R, O = cd.G, cd.R, cd.O
B = "/home/user/tiktok-videos/brand/"
OUT = "/home/user/tiktok-videos/renders/thumbnails/digitaler-euro-v7-"
m = lambda d: (1080 - d) // 2
BG_O = ('<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 40%,#ffa648 0%,#f28a1e 45%,#b85a05 100%);z-index:0"></div>')


def kreis(pfad, farbe=O, pos="50% 50%", d=680, top=620, x=None, z=3):
    x = m(d) if x is None else x
    return (f'<div style="position:absolute;left:{x}px;top:{top}px;width:{d}px;height:{d}px;border-radius:50%;overflow:hidden;border:14px solid {farbe};box-shadow:0 0 90px {farbe}88,0 40px 90px #000c;z-index:{z}">'
            f'<img src="file://{B}{pfad}" style="width:100%;height:100%;object-fit:cover;object-position:{pos}"/></div>')


def aufkleber(datei, x, y, h=70, rot=-6):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;z-index:6;transform:rotate({rot}deg);padding:12px 26px;background:#fff;border-radius:16px;box-shadow:0 16px 40px #000a">'
            f'<img src="file://{B}logos/{datei}" style="height:{h}px;display:block"/></div>')


def txt(y, t, gr, farbe="#fff", glow=True):
    sh = f"text-shadow:0 0 50px {farbe}99" if glow else "text-shadow:0 6px 20px #0006"
    return (f'<div style="position:absolute;left:30px;top:{y}px;width:1020px;text-align:center;z-index:5;font-weight:900;font-size:{gr}px;line-height:1.05;color:{farbe};white-space:nowrap;{sh}">{t}</div>')


# 1: ORANGE Vollfläche
cd.speichern(BG_O + cd.kopf([("DER DIGITALE", None), ("EURO", "#111")], y=270, gr=124).replace("text-shadow:0 8px 30px #000", "text-shadow:0 6px 24px #0006")
  + kreis("hintergruende/frei-smartphone.jpg", "#fff") + aufkleber("ezb.svg", 20, 1150, 70, -6) + aufkleber("flagge-eu.svg", 700, 1200, 70, 5)
  + txt(1500, "Das musst du wissen", 76, "#111", False), OUT + "1.jpg")
# 2: BAR gegen DIGITAL
cd.speichern(cd.BG + cd.kopf([("BAR ODER", None), ("DIGITAL?", O)], y=270, gr=130)
  + kreis("hintergruende/frei-50euro.jpg", "#fff", d=400, top=660, x=40) + kreis("hintergruende/frei-smartphone.jpg", O, d=400, top=660, x=640)
  + txt(790, "VS", 90, O).replace("left:30px", "left:440px").replace("width:1020px", "width:200px")
  + aufkleber("ezb.svg", 380, 1130, 70, -4) + txt(1500, "Der digitale Euro", 76), OUT + "2.jpg")
# 3: Vollbild-Foto
cd.speichern(f'<div style="position:absolute;inset:0;z-index:0;background:url(file://{B}hintergruende/frei-euro.jpg) center/cover"></div><div style="position:absolute;inset:0;z-index:1;background:linear-gradient(180deg,#000c 0%,#0008 45%,#000e 100%)"></div>'
  + txt(380, "BAR-", 230).replace("z-index:5", "z-index:5") + txt(610, "GELD?", 230, O)
  + aufkleber("ezb.svg", 60, 1000, 80, -6) + aufkleber("flagge-eu.svg", 720, 1060, 80, 5) + txt(1400, "Der digitale Euro kommt", 74), OUT + "3.jpg")
# 4: riesiges Fragezeichen
cd.speichern(cd.BG + cd.kopf([("DIGITALER", None), ("EURO", O)], y=270, gr=124)
  + f'<div style="position:absolute;left:0;top:500px;width:1080px;text-align:center;z-index:2;font-weight:900;font-size:1000px;line-height:1;color:{O};opacity:.9;text-shadow:0 0 120px {O}aa">?</div>'
  + kreis("hintergruende/frei-50euro.jpg", "#fff", d=380, top=760, x=m(380)) + aufkleber("ezb.svg", 150, 1090, 70, -6)
  + txt(1500, "Was stimmt wirklich?", 76), OUT + "4.jpg")
# 5: Frankfurt / EZB
cd.speichern(cd.BG + cd.kopf([("DIE EZB BAUT", None), ("NEUES GELD", O)], y=270, gr=112) + kreis("hintergruende/frankfurt-skyline.jpg", O)
  + aufkleber("ezb.svg", 20, 1150, 70, -6) + aufkleber("flagge-eu.svg", 700, 1200, 70, 5)
  + txt(1500, "Was das für dich heißt", 72), OUT + "5.jpg")
