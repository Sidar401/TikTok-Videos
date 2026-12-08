"""Schulden verjähren: 2 Cover (Kalender/Stempel, orange Akzent, keine Pille)."""
import sys; sys.path.insert(0, "/home/user/tiktok-videos/scripts")
import cover_dark as cd
G, R, O = cd.G, cd.R, cd.O
OUT = "/home/user/tiktok-videos/renders/thumbnails/schulden-verjaehrung-"


def kalender(x, y, w, monat, tag, farbe=R):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;z-index:4;background:#fff;border-radius:{w//10}px;overflow:hidden;box-shadow:0 40px 90px #000c;transform:rotate(-5deg)">'
            f'<div style="background:{farbe};color:#fff;text-align:center;font-weight:900;font-size:{w//5}px;padding:{w//24}px 0">{monat}</div>'
            f'<div style="text-align:center;font-weight:900;font-size:{int(w*0.62)}px;line-height:1.1;color:#111;padding-bottom:{w//20}px">{tag}</div></div>')


def stempel(x, y, text, farbe=R, gr=100, rot=-8):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;z-index:7;transform:rotate({rot}deg);border:12px solid {farbe};border-radius:24px;padding:14px 44px;color:{farbe};'
            f'font-weight:900;font-size:{gr}px;white-space:nowrap;background:#000a;box-shadow:0 0 60px {farbe}77">{text}</div>')


cd.speichern(cd.BG + cd.kopf([("SCHULDEN", None), ("VERJÄHREN", O)], y=270, gr=130) + kalender(290, 640, 500, "DEZ.", "31")
  + stempel(190, 1290, "ACHTUNG!", R, 100, -6) + cd.neon(1540, "Zahl jetzt bloß nichts", "#fff", 70), OUT + "A.jpg")
cd.speichern(cd.BG + cd.kopf([("ALTE RECHNUNG?", None), ("31.12. LÄUFT AB", O)], y=270, gr=96) + cd.coin(280, 640, 520, 2, -6, "€")
  + stempel(210, 1250, "VERJÄHRT?", O, 100, -7) + cd.neon(1540, "3 Jahre Frist", "#fff", 80), OUT + "B.jpg")
