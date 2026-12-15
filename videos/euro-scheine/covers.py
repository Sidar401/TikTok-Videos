"""Neue Euro-Scheine: Cover im VIRALEN Muster (scripts/cover_viral.py)."""
import sys; sys.path.insert(0, "/home/user/tiktok-videos/scripts")
from cover_viral import titel, karte, gross, pille, speichern, G, R, O
OUT = "/home/user/tiktok-videos/renders/thumbnails/euro-scheine-"
EZB = '<div style="display:flex;justify-content:center;gap:24px"><img src="file:///home/user/tiktok-videos/videos/euro-scheine/assets/scheine/v10.png" style="height:250px;border-radius:10px"/><img src="file:///home/user/tiktok-videos/videos/euro-scheine/assets/scheine/v50.png" style="height:250px;border-radius:10px"/></div>'

speichern(titel([("Neue", "w"), ("EURO-SCHEINE", "box"), ("so sehen sie aus", "w")], 250, 104) + karte(60, 740, 960, EZB, -3, 50)
  + gross(1100, "VÖGEL", G, 200) + pille(110, 1380, "aber: erst Anfang der 2030er", R, 50, -3), OUT + "A.jpg")
speichern(titel([("Neue Scheine:", "w"), ("UMTAUSCHEN?", "box"), ("Musst du jetzt?", "w")], 250, 108) + karte(120, 770, 840, "Alte Scheine bleiben gültig", 3, 66)
  + gross(1100, "NEIN", G, 220) + pille(150, 1380, "aber: Ausgabe erst in Jahren", O, 50, 3), OUT + "B.jpg")
