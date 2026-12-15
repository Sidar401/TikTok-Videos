"""China-Autos: Cover im VIRALEN Muster (scripts/cover_viral.py)."""
import sys; sys.path.insert(0, "/home/user/tiktok-videos/scripts")
from cover_viral import titel, karte, gross, pille, speichern, G, R, O
OUT = "/home/user/tiktok-videos/renders/thumbnails/china-autos-"
BYD = '<img src="file:///home/user/tiktok-videos/brand/logos/byd.svg" style="height:170px;display:block;margin:0 auto"/>'
BT = ('<div style="display:flex;align-items:center;justify-content:center;gap:50px"><img src="file:///home/user/tiktok-videos/brand/logos/byd.svg" style="height:130px"/>'
      '<img src="file:///home/user/tiktok-videos/brand/logos/tesla-symbol.png" style="height:130px"/></div>')

speichern(titel([("Verkauft BYD", "w"), ("MEHR", "box"), ("als Tesla?", "w")], 250, 108) + karte(220, 770, 640, BYD, -3, 60)
  + gross(1100, "7.681", G, 200) + pille(130, 1380, "aber: 6 von 10 sind Hybride", O, 50, -3), OUT + "A.jpg")
speichern(titel([("China-Autos", "w"), ("BOOMEN", "box"), ("in Deutschland?", "w")], 250, 108) + karte(170, 770, 740, BT, 3, 60)
  + gross(1100, "+91 %", G, 200) + pille(170, 1380, "aber: Tesla wächst auch", R, 52, 3), OUT + "B.jpg")
