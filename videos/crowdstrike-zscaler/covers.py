import sys; sys.path.insert(0, "/home/user/tiktok-videos/scripts")
import cover_dark as cd
G, R, O = cd.G, cd.R, cd.O
L = "file:///home/user/tiktok-videos/brand/logos/"
OUT = "/home/user/tiktok-videos/renders/thumbnails/crowdstrike-zscaler-"


def chip(datei, x, y, w, h):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:#fff;border-radius:26px;box-shadow:0 0 60px #000c;z-index:4;'
            f'display:flex;align-items:center;justify-content:center"><img src="{L}{datei}" style="max-width:80%;max-height:70%"/></div>')


# A: Kauf + Verlust
cd.speichern(cd.BG + cd.kopf([("KAUF FÜR", None), ("43,9 MRD. $!", O)], y=270, gr=118)
  + chip("crowdstrike.svg", 240, 600, 600, 200)
  + f'<div style="position:absolute;left:0;top:850px;width:1080px;text-align:center;font-weight:900;font-size:230px;line-height:1;color:{R};text-shadow:0 0 80px {R}bb;z-index:5">−8,9 %</div>'
  + cd.pille(1330, "AKTIE FÄLLT"), OUT + "tiktok.jpg")
# B: 21 Mrd. weg
cd.speichern(cd.BG + cd.kopf([("GRÖSSTER", None), ("CYBER-DEAL!", O)], y=270, gr=118)
  + cd.neon(640, "Kauf: 43,9 Mrd. $", O, 96) + cd.neon(820, "Weg: −21 Mrd. $", R, 96)
  + chip("crowdstrike.svg", 240, 1020, 600, 200) + cd.pille(1380, "NUR MIT AKTIEN BEZAHLT"), OUT + "B.jpg")
