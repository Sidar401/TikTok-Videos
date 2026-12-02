import sys; sys.path.insert(0, "/home/user/tiktok-videos/scripts")
import cover_dark as cd
G, R, O = cd.G, cd.R, cd.O
OUT = "/home/user/tiktok-videos/renders/thumbnails/oelpreis-hormus-"

cd.speichern(cd.BG + cd.kopf([("ÖLPREIS", None), ("SPRINGT!", O)], y=270, gr=124)
  + f'<div style="position:absolute;left:0;top:700px;width:1080px;text-align:center;font-weight:900;font-size:240px;line-height:1;color:{O};text-shadow:0 0 80px {O}bb;z-index:5">+4,9 %</div>'
  + cd.neon(1010, "an einem Tag", R, 92) + cd.pille(1330, "BRENT ≈ 96 DOLLAR"), OUT + "tiktok.jpg")
cd.speichern(cd.BG + cd.kopf([("TANKER-ANGRIFFE", None), ("TREIBEN ÖL", O)], y=270, gr=92)
  + cd.neon(640, "Brent: 96 $", O, 120) + cd.neon(830, "Jahreshoch: 126 $", R, 92)
  + cd.neon(1000, "Meldung: unbestätigt", "#ffffff", 72) + cd.pille(1330, "STRASSE VON HORMUS"), OUT + "B.jpg")
