import sys; sys.path.insert(0, "/home/user/tiktok-videos/scripts")
import cover_dark as cd
G, R, O = cd.G, cd.R, cd.O
OUT = "/home/user/tiktok-videos/renders/thumbnails/boerse-04-12-"

cd.speichern(cd.BG + cd.kopf([("BÖRSE HEUTE", None), ("DAX STEIGT", G)], y=270, gr=104)
  + f'<div style="position:absolute;left:0;top:700px;width:1080px;text-align:center;font-weight:900;font-size:240px;line-height:1;color:{G};text-shadow:0 0 80px {G}bb;z-index:5">+0,4 %</div>'
  + cd.neon(1020, "2. Gewinnwoche in Folge", O, 70) + cd.pille(1330, "25.917 PUNKTE"), OUT + "tiktok.jpg")
cd.speichern(cd.BG + cd.kopf([("SCHLECHTE JOBS", None), ("GUT FÜR DEN DAX?", O)], y=270, gr=92)
  + f'<div style="position:absolute;left:0;top:690px;width:1080px;text-align:center;font-weight:900;font-size:210px;line-height:1;color:{R};text-shadow:0 0 80px {R}bb;z-index:5">−6.000</div>'
  + cd.neon(960, "Stellen in den USA", "#fff", 70) + cd.neon(1090, "Dax trotzdem im Plus", G, 66) + cd.pille(1380, "DAX · 04.12."), OUT + "B.jpg")
