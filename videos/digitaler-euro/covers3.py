"""Thumbnails digitaler-euro v3 (04.12.): echte freie Fotos, flache Schilder, KEIN Neon/Glow/Münze."""
import sys
sys.path.insert(0, "/home/user/tiktok-videos/scripts")
import cover_hell as ch
FOTO = "file:///home/user/tiktok-videos/brand/hintergruende/"
OUT = "/home/user/tiktok-videos/renders/thumbnails/digitaler-euro-"
RED, YEL, O = "#e5322d", "#ffd21f", "#f28a1e"


def bild(datei, blur=0, dunkel=0.0, pos="center"):
    f = f"filter:blur({blur}px);transform:scale(1.08);" if blur else ""
    return (f'<img src="{FOTO}{datei}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:{pos};z-index:1;{f}"/>'
            f'<div style="position:absolute;inset:0;background:rgba(0,0,0,{dunkel});z-index:2"></div>')


def verlauf(oben=0.75, unten=0.8):
    return (f'<div style="position:absolute;inset:0;z-index:3;background:linear-gradient(180deg,rgba(0,0,0,{oben}) 0%,rgba(0,0,0,0) 38%,rgba(0,0,0,0) 62%,rgba(0,0,0,{unten}) 100%)"></div>')


def text(t, gr, x=0, y=0, w=None, farbe="#fff", align="center", rot=0):
    ww = f"width:{w}px;" if w else ""
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;{ww}text-align:{align};z-index:6;font-weight:900;font-size:{gr}px;line-height:1;letter-spacing:-2px;'
            f'color:{farbe};-webkit-text-stroke:{gr*0.07:.0f}px #000;paint-order:stroke fill;transform:rotate({rot}deg);white-space:nowrap">{t}</div>')


def box(t, gr, x, y, farbe=RED, schrift="#fff", rot=0, w=None, pad=(14, 40)):
    ww = f"width:{w}px;" if w else ""
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;{ww}z-index:7;transform:rotate({rot}deg);text-align:center"><span style="display:inline-block;padding:{pad[0]}px {pad[1]}px;'
            f'background:{farbe};color:{schrift};font-weight:900;font-size:{gr}px;line-height:1.05;letter-spacing:-1px;box-shadow:0 10px 0 #000;border:6px solid #000;white-space:nowrap">{t}</span></div>')


def hoch(inhalt, ziel):
    ch.speichern(inhalt, ziel)


def quer(inhalt, ziel):
    ch.speichern(inhalt, ziel, quer=True)


# ---------- 9:16 A: Foto Scheine+Münzen ----------
hoch(bild("frei-euro.jpg", 0, 0.12, "40% center") + verlauf(0.85, 0.85)
     + text("BARGELD", 170, 0, 310, 1080) + box("WEG?", 270, 0, 500, RED, w=1080, rot=-4, pad=(10, 50))
     + box("DER DIGITALE EURO", 78, 0, 1480, YEL, "#000", w=1080, pad=(14, 36)), OUT + "A.jpg")
# ---------- 9:16 B: große Zahl auf Handy-Foto ----------
hoch(bild("frei-smartphone.jpg", 10, 0.55, "60% center")
     + text("MAX. GUTHABEN?", 88, 0, 330, 1080)
     + box("3.000 €", 250, 0, 520, YEL, "#000", w=1080, rot=-3, pad=(10, 36))
     + text("pro Person?", 120, 0, 1000, 1080)
     + box("NOCH NICHT BESCHLOSSEN", 62, 0, 1400, RED, w=1080, pad=(14, 30)), OUT + "B.jpg")
import shutil; shutil.copy(OUT + "A.jpg", OUT + "tiktok.jpg")

# ---------- 16:9 ----------
quer(bild("frei-euro.jpg", 0, 0.15, "center") + '<div style="position:absolute;inset:0;z-index:3;background:linear-gradient(90deg,rgba(0,0,0,.82) 0%,rgba(0,0,0,.35) 55%,rgba(0,0,0,0) 100%)"></div>'
     + text("BARGELD", 230, 110, 150, None, align="left") + box("WEG?", 330, 110, 420, RED, rot=-3, pad=(10, 60))
     + box("DER DIGITALE EURO", 84, 110, 880, YEL, "#000"), OUT + "quer-A.jpg")
quer(bild("frei-smartphone.jpg", 10, 0.55, "center")
     + text("MAX. GUTHABEN?", 120, 0, 120, 1920)
     + box("3.000 €", 380, 0, 300, YEL, "#000", w=1920, rot=-3, pad=(10, 70))
     + box("NOCH NICHT BESCHLOSSEN", 70, 0, 880, RED, w=1920, pad=(14, 36)), OUT + "quer-B.jpg")
print("ok")
