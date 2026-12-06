"""Bitcoin-Angst: Mittags-Cover (Foto-Kreis + Logo-Aufkleber, ORANGE, keine Pille)."""
import sys; sys.path.insert(0, "/home/user/tiktok-videos/scripts")
import cover_dark as cd
G, R, O = cd.G, cd.R, cd.O
B = "/home/user/tiktok-videos/brand/"
OUT = "/home/user/tiktok-videos/renders/thumbnails/bitcoin-angst-"
m = lambda d: (1080 - d) // 2


def kreis(pfad, farbe=O, pos="50% 50%", d=680, top=620, x=None):
    x = m(d) if x is None else x
    return (f'<div style="position:absolute;left:{x}px;top:{top}px;width:{d}px;height:{d}px;border-radius:50%;overflow:hidden;border:14px solid {farbe};box-shadow:0 0 90px {farbe}88,0 40px 90px #000c;z-index:3">'
            f'<img src="file://{B}{pfad}" style="width:100%;height:100%;object-fit:cover;object-position:{pos}"/></div>')


def aufkleber(datei, x, y, h=70, rot=-6):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;z-index:6;transform:rotate({rot}deg);padding:12px 26px;background:#fff;border-radius:16px;box-shadow:0 16px 40px #000a">'
            f'<img src="file://{B}logos/{datei}" style="height:{h}px;display:block"/></div>')


def zeile(y, t, gr=76):
    return (f'<div style="position:absolute;left:30px;top:{y}px;width:1020px;text-align:center;z-index:5;font-weight:900;font-size:{gr}px;line-height:1.05;color:#fff;white-space:nowrap;text-shadow:0 0 30px #0008">{t}</div>')


cd.speichern(cd.BG + cd.kopf([("BITCOIN", None), ("IN ANGST", O)], y=270, gr=124) + kreis("hintergruende/bitcoin-muenzen.jpg", O)
  + aufkleber("bitcoin.svg", 20, 1130, 100, -6) + zeile(1500, "Angst-Index auf Rekordtief", 60), OUT + "tiktok.jpg")
cd.speichern(cd.BG + cd.kopf([("BITCOIN-CRASH", None), ("QUANTEN-ANGST?", O)], y=270, gr=88) + kreis("hintergruende/bitcoin-laptop.jpg", R)
  + aufkleber("bitcoin.svg", 20, 1130, 100, -6) + aufkleber("nsa.svg", 700, 1200, 90, 5) + zeile(1500, "Was wirklich dahintersteckt", 60), OUT + "B.jpg")
