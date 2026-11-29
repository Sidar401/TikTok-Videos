import sys; sys.path.insert(0, "/home/user/tiktok-videos/scripts")
import cover_dark as cd
G, R, O = cd.G, cd.R, cd.O
L = "file:///home/user/tiktok-videos/brand/logos/"
OUT = "/home/user/tiktok-videos/renders/thumbnails/commerzbank-uebernahme-"


def chip(datei, x, y, w, h, rot=0):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:#fff;border-radius:24px;box-shadow:0 0 60px #000c;z-index:4;transform:rotate({rot}deg);'
            f'display:flex;align-items:center;justify-content:center"><img src="{L}{datei}" style="max-width:84%;max-height:70%"/></div>')


def flag(datei, x, y, w, rot=0):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg);z-index:4;border-radius:14px;overflow:hidden;box-shadow:0 0 50px #000c,0 0 0 8px #fff">'
            f'<img src="{L}{datei}" style="width:100%;display:block"/></div>')


# A: Commerzbank wird italienisch
cd.speichern(cd.BG + cd.kopf([("DIE COMMERZBANK", None), ("WIRD ITALIENISCH!", R)], y=270, gr=92)
  + chip("commerzbank.png", 190, 620, 700, 190, -3) + flag("flagge-italien.svg", 330, 860, 420, 4)
  + f'<div style="position:absolute;left:0;top:1160px;width:1080px;text-align:center;font-weight:900;font-size:230px;line-height:1;color:{O};text-shadow:0 0 70px {O}99;z-index:5">≈ 50 %</div>'
  + cd.pille(1520, "UNICREDIT ÜBERNIMMT"), OUT + "tiktok.jpg")
# B: Jetzt offiziell
cd.speichern(cd.BG + cd.kopf([("JETZT OFFIZIELL!", G), ("UNICREDIT SIEGT", None)], y=270, gr=100)
  + chip("commerzbank.png", 70, 650, 440, 150) + chip("unicredit-group-alt.svg", 570, 650, 440, 150)
  + cd.neon(900, "der Aktien angenommen", "#cbd5e1", 54)
  + f'<div style="position:absolute;left:0;top:1030px;width:1080px;text-align:center;font-weight:900;font-size:250px;line-height:1;color:{G};text-shadow:0 0 70px {G}99;z-index:5">17,6 %</div>'
  + cd.pille(1520, "COMMERZBANK-ÜBERNAHME"), OUT + "B.jpg")
