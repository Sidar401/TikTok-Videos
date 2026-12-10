"""Faktencheck Gebrauchtverkauf: 2 Cover (Stempel FALSCH, orange Akzent, keine Pille)."""
import sys; sys.path.insert(0, "/home/user/tiktok-videos/scripts")
import cover_dark as cd
G, R, O = cd.G, cd.R, cd.O
OUT = "/home/user/tiktok-videos/renders/thumbnails/faktencheck-verkauf-"


def stempel(x, y, text, farbe=R, gr=100, rot=-8):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;z-index:7;transform:rotate({rot}deg);border:14px solid {farbe};border-radius:26px;padding:16px 50px;color:{farbe};'
            f'font-weight:900;font-size:{gr}px;white-space:nowrap;background:#000b;box-shadow:0 0 70px {farbe}88">{text}</div>')


def karte(x, y, w, titel, zeile, farbe=O):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;z-index:4;background:#fff;border-radius:34px;padding:44px 40px;box-shadow:0 40px 90px #000c;transform:rotate(-4deg);text-align:center">'
            f'<div style="font-weight:900;font-size:96px;line-height:1.05;color:#111">{titel}</div>'
            f'<div style="font-weight:800;font-size:60px;margin-top:14px;color:{farbe}">{zeile}</div></div>')


cd.speichern(cd.BG + cd.kopf([("HAFT FÜRS", None), ("VERKAUFEN?", O)], y=270, gr=130) + karte(150, 660, 780, "Gebrauchtes online", "ab dem 4. Verkauf") + stempel(150, 1190, "FALSCH!", R, 150, -8)
  + cd.neon(1530, "Faktencheck", "#fff", 80), OUT + "A.jpg")
cd.speichern(cd.BG + cd.kopf([("ONLINE VERKAUFEN:", None), ("DAS STIMMT", O)], y=270, gr=84) + cd.coin(280, 640, 520, 2, -6, "€")
  + stempel(150, 1240, "KEINE HAFT!", G, 100, -7) + cd.neon(1540, "Echt ist nur die Meldepflicht", "#fff", 62), OUT + "B.jpg")
