"""Zuckersteuer: 2 Cover (Dose + Neon-Zahl, orange Akzent, keine Pille)."""
import sys; sys.path.insert(0, "/home/user/tiktok-videos/scripts")
import cover_dark as cd
G, R, O = cd.G, cd.R, cd.O
OUT = "/home/user/tiktok-videos/renders/thumbnails/zuckersteuer-"


def dose(x, y, w, rot=-8, text="COLA"):
    h = int(w * 1.9)
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotate({rot}deg);z-index:4;filter:drop-shadow(0 40px 60px #000c)">'
            f'<div style="position:absolute;inset:0;border-radius:{w//6}px;background:linear-gradient(90deg,#7a0a0a 0%,#d41f1f 25%,#ff5a4d 45%,#d41f1f 65%,#6a0808 100%)"></div>'
            f'<div style="position:absolute;left:6%;right:6%;top:-2%;height:5%;border-radius:50%;background:linear-gradient(90deg,#8d8d8d,#e8e8e8,#8d8d8d)"></div>'
            f'<div style="position:absolute;left:-4%;right:-4%;top:38%;height:22%;background:#fff;transform:skewY(-8deg);opacity:.95"></div>'
            f'<div style="position:absolute;left:0;right:0;top:41%;text-align:center;font-weight:900;font-size:{w//3}px;color:#d41f1f;letter-spacing:2px">{text}</div></div>')


def kreis_zahl(x, y, d, text, farbe=O):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{d}px;height:{d}px;border-radius:50%;background:#0b0b0f;border:14px solid {farbe};box-shadow:0 0 90px {farbe}99;z-index:6;'
            f'display:flex;align-items:center;justify-content:center;text-align:center;font-weight:900;color:#fff;line-height:1.0;font-size:{d//4}px">{text}</div>')


cd.speichern(cd.BG + cd.kopf([("COLA WIRD", None), ("TEURER", O)], y=270, gr=130) + dose(170, 640, 330) + kreis_zahl(560, 800, 420, "+35<br/>Cent")
  + cd.neon(1500, "pro Liter ab 2028", "#fff", 70), OUT + "A.jpg")
cd.speichern(cd.BG + cd.kopf([("ZUCKER-", None), ("STEUER", O)], y=270, gr=130) + dose(160, 640, 330, -10, "COLA") + dose(500, 700, 300, 9, "LIMO")
  + cd.neon(1500, "bis zu 35 Cent pro Liter", R, 76), OUT + "B.jpg")
