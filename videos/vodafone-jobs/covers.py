import sys; sys.path.insert(0, "/home/user/tiktok-videos/scripts")
import cover_dark as cd
G, R, O = cd.G, cd.R, cd.O
L = "file:///home/user/tiktok-videos/brand/logos/"
OUT = "/home/user/tiktok-videos/renders/thumbnails/vodafone-jobs-"


def chip(datei, x, y, w, h):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:#fff;border-radius:26px;box-shadow:0 0 60px #000c;z-index:4;'
            f'display:flex;align-items:center;justify-content:center"><img src="{L}{datei}" style="max-width:75%;max-height:70%"/></div>')


cd.speichern(cd.BG + cd.kopf([("VODAFONE", None), ("STREICHT JOBS", R)], y=270, gr=112)
  + chip("vodafone.png", 290, 600, 500, 200)
  + f'<div style="position:absolute;left:0;top:850px;width:1080px;text-align:center;font-weight:900;font-size:240px;line-height:1;color:{R};text-shadow:0 0 80px {R}bb;z-index:5">1 von 5</div>'
  + cd.pille(1330, "2.300 STELLEN WEG"), OUT + "tiktok.jpg")
cd.speichern(cd.BG + cd.kopf([("KI ERSETZT", None), ("JOBS?", O)], y=270, gr=118)
  + chip("vodafone.png", 290, 600, 500, 200)
  + cd.neon(880, "2.300 Stellen", R, 110) + cd.neon(1040, "in 2 Jahren", O, 96) + cd.pille(1380, "VODAFONE DEUTSCHLAND"), OUT + "B.jpg")
