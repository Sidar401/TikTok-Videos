"""Digitaler Euro – gewählt: Nr. 1 (orange Fläche), Hochformat + Querformat."""
import sys; sys.path.insert(0, "/home/user/tiktok-videos/scripts")
import shutil
import cover_dark as cd, cover_hell as ch
O = cd.O
B = "/home/user/tiktok-videos/brand/"
T = "/home/user/tiktok-videos/renders/thumbnails/digitaler-euro-"
BG_O = ('<div style="position:absolute;left:0;top:0;width:{w}px;height:{h}px;background:radial-gradient(ellipse at 50% 40%,#ffa648 0%,#f28a1e 45%,#b85a05 100%);z-index:0"></div>')


def kreis(pfad, farbe, d, top, x):
    return (f'<div style="position:absolute;left:{x}px;top:{top}px;width:{d}px;height:{d}px;border-radius:50%;overflow:hidden;border:14px solid {farbe};box-shadow:0 0 90px {farbe}88,0 40px 90px #000c;z-index:3">'
            f'<img src="file://{B}{pfad}" style="width:100%;height:100%;object-fit:cover;object-position:50% 50%"/></div>')


def aufkleber(datei, x, y, h=70, rot=-6):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;z-index:6;transform:rotate({rot}deg);padding:12px 26px;background:#fff;border-radius:16px;box-shadow:0 16px 40px #000a">'
            f'<img src="file://{B}logos/{datei}" style="height:{h}px;display:block"/></div>')


def txt(x, y, w, t, gr, farbe):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;text-align:center;z-index:5;font-weight:900;font-size:{gr}px;line-height:1.05;color:{farbe};white-space:nowrap;text-shadow:0 6px 20px #0006">{t}</div>')


SCH = "text-shadow:0 8px 30px #000"
hoch = (BG_O.format(w=1080, h=1920) + cd.kopf([("DER DIGITALE", None), ("EURO", "#111")], y=270, gr=124).replace(SCH, "text-shadow:0 6px 24px #0006")
        + kreis("hintergruende/frei-smartphone.jpg", "#fff", 680, 620, 200) + aufkleber("ezb.svg", 20, 1150, 70, -6) + aufkleber("flagge-eu.svg", 700, 1200, 70, 5)
        + txt(30, 1500, 1020, "Das musst du wissen", 76, "#111"))
ch.speichern(hoch, T + "A.jpg")
shutil.copy(T + "A.jpg", T + "tiktok.jpg")
# Querformat
links = ('<div style="position:absolute;left:0;top:0;width:1080px;height:1080px;z-index:5">'
         + cd.kopf([("DER DIGITALE", None), ("EURO", "#111")], y=230, gr=130).replace(SCH, "text-shadow:0 6px 24px #0006")
         + txt(30, 620, 1020, "Das musst du wissen", 80, "#111") + '</div>')
quer = (BG_O.format(w=1920, h=1080) + links + kreis("hintergruende/frei-smartphone.jpg", "#fff", 700, 190, 1060)
        + aufkleber("ezb.svg", 1000, 780, 80, -6) + aufkleber("flagge-eu.svg", 1560, 840, 80, 5))
ch.speichern(quer, T + "quer-A.jpg", quer=True)
shutil.copy(T + "quer-A.jpg", T + "quer-tiktok.jpg")
