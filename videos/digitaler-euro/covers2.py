"""Thumbnails digitaler-euro NEU (04.12.): Schein löst sich in Pixel auf -> Handy mit Euro-Münze."""
import random, sys
sys.path.insert(0, "/home/user/tiktok-videos/scripts")
import cover_dark as cd
import cover_hell as ch
G, R, O = cd.G, cd.R, cd.O
OUT = "/home/user/tiktok-videos/renders/thumbnails/digitaler-euro-"


def schein(x, y, w, rot=-10):
    h = w * 0.52
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h:.0f}px;transform:rotate({rot}deg);z-index:4;border-radius:{w*.04:.0f}px;'
            f'background:linear-gradient(135deg,#ffc15a,#f28a1e 55%,#c9560c);box-shadow:0 30px 70px #000c,inset 0 0 0 {w*.02:.0f}px #ffe2a8,inset 0 0 {w*.12:.0f}px #fff8;'
            f'-webkit-mask-image:linear-gradient(90deg,#000 0%,#000 62%,transparent 100%);mask-image:linear-gradient(90deg,#000 0%,#000 62%,transparent 100%)">'
            f'<div style="position:absolute;left:{w*.06:.0f}px;top:{h*.14:.0f}px;font:900 {h*.5:.0f}px/1 Montserrat;color:#7a3a00;text-shadow:0 4px 0 #fff6">20</div>'
            f'<div style="position:absolute;left:{w*.46:.0f}px;top:{h*.16:.0f}px;width:{h*.68:.0f}px;height:{h*.68:.0f}px;border-radius:50%;border:{h*.05:.0f}px solid #7a3a00;'
            f'font:900 {h*.42:.0f}px/{h*.58:.0f}px Montserrat;text-align:center;color:#7a3a00;background:#ffffff33">&euro;</div>'
            f'<div style="position:absolute;left:{w*.06:.0f}px;bottom:{h*.12:.0f}px;width:{w*.3:.0f}px;height:{h*.08:.0f}px;border-radius:99px;background:#7a3a0066"></div></div>')


def pixel(x0, y0, x1, y1, n, gr, seed=5):
    rnd = random.Random(seed); s = ""
    for i in range(n):
        t = i / n
        px = x0 + (x1 - x0) * t + rnd.randint(-40, 40)
        py = y0 + (y1 - y0) * t + rnd.randint(-110, 110)
        g = int(gr * (1.1 - t) * rnd.uniform(.5, 1.2))
        c = rnd.choice([O, "#ffc15a", "#f7c948", "#38bdf8"])
        s += f'<div style="position:absolute;left:{px:.0f}px;top:{py:.0f}px;width:{g}px;height:{g}px;background:{c};box-shadow:0 0 18px {c};z-index:3;opacity:.95"></div>'
    return s


def handy(x, y, w, text="&euro;", unter=""):
    h = w * 1.9
    u = f'<div style="position:absolute;left:0;width:100%;bottom:{h*.09:.0f}px;text-align:center;font:900 {w*.12:.0f}px Montserrat;color:#fff">{unter}</div>' if unter else ""
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h:.0f}px;border-radius:{w*.14:.0f}px;z-index:5;background:#0b1220;border:{w*.035:.0f}px solid #2b3340;'
            f'box-shadow:0 0 90px #38bdf855,0 40px 80px #000c;background-image:radial-gradient(circle at 50% 40%,#12315a,#0b1220 70%)">'
            f'<div style="position:absolute;left:35%;top:2.5%;width:30%;height:2.2%;border-radius:99px;background:#000"></div>'
            + cd.coin(int(w * .17), int(h * .2), int(w * .62), 6, 0, text) + u + '</div>')


def txt(x, y, t, gr, farbe="#fff", w=None, glow=False, align="left"):
    g = f"text-shadow:0 0 50px {farbe}aa;" if glow else "text-shadow:0 8px 30px #000;"
    ww = f"width:{w}px;" if w else ""
    return f'<div style="position:absolute;left:{x}px;top:{y}px;{ww}text-align:{align};z-index:7;font-weight:900;font-size:{gr}px;line-height:1;letter-spacing:-3px;color:{farbe};{g}white-space:nowrap">{t}</div>'


def hoch(inhalt, ziel):
    cd.speichern(cd.BG + inhalt, ziel)


# ---- 9:16 A: Schein -> Pixel -> Handy ----
hoch(txt(0, 290, "BARGELD", 170, w=1080, align="center") + txt(0, 470, "WEG?", 300, R, w=1080, glow=True, align="center")
     + schein(20, 1000, 580, -12) + pixel(470, 1160, 700, 1090, 44, 62) + handy(630, 790, 400, "&euro;")
     + cd.pille(1590, "DER DIGITALE EURO"), OUT + "A.jpg")
# ---- 9:16 B: Limit ----
hoch(txt(0, 280, "DEIN GELD", 140, w=1080, align="center") + txt(0, 430, "HAT EIN", 140, w=1080, align="center")
     + txt(0, 590, "LIMIT?", 280, O, w=1080, glow=True, align="center")
     + handy(340, 900, 400, "&euro;", "MAX. 3.000 &euro;?")
     + cd.schild(50, 1050, "ZU VIEL!", R, -10, 70) + cd.schild(640, 1330, "GESPERRT", R, 8, 64),
     OUT + "B.jpg")
import shutil; shutil.copy(OUT + "A.jpg", OUT + "tiktok.jpg")

# ---- 16:9 ----
def quer(inhalt, ziel):
    ch.speichern(cd.BG + inhalt, ziel, quer=True)

quer(txt(110, 120, "BARGELD", 200) + txt(110, 330, "WEG?", 270, R, glow=True)
     + txt(110, 700, "DER DIGITALE EURO", 84, O, glow=True)
     + schein(1010, 700, 440, -10) + pixel(1400, 800, 1520, 700, 30, 46) + handy(1480, 140, 340, "&euro;"), OUT + "quer-A.jpg")
quer(txt(110, 110, "DEIN GELD HAT EIN", 120) + txt(110, 250, "LIMIT?", 300, O, glow=True)
     + txt(110, 640, "Max. 3.000 &euro; pro Person?", 76, "#fff")
     + cd.schild(110, 800, "NOCH NICHT BESCHLOSSEN", R, -3, 56)
     + handy(1440, 120, 360, "&euro;", "MAX. 3.000 &euro;?") + cd.schild(1250, 760, "ZU VIEL!", R, -10, 60), OUT + "quer-B.jpg")
print("ok")
