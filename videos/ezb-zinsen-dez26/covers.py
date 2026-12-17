"""EZB-Zinsen Dez 2026: Cover im VIRALEN Muster (scripts/cover_viral.py)."""
import sys; sys.path.insert(0, "/home/user/tiktok-videos/scripts")
from cover_viral import titel, karte, gross, pille, speichern, G, R, O
OUT = "/home/user/tiktok-videos/renders/thumbnails/ezb-zinsen-dez26-"
EZB = '<img src="file:///home/user/tiktok-videos/brand/logos/ezb.svg" style="height:150px;display:block;margin:0 auto"/>'

speichern(titel([("EZB erhöht", "w"), ("ZINSEN", "box"), ("auf 2,75 %?", "w")], 250, 108) + karte(220, 770, 640, EZB, -3, 60)
  + gross(1080, "+0,25", R, 190) + pille(110, 1380, "aber: gilt erst ab 23.12.", O, 52, -3), OUT + "A.jpg")
speichern(titel([("Was heißt die", "w"), ("ZINSERHÖHUNG", "box"), ("für dich?", "w")], 250, 100) + karte(120, 770, 840, "3. Erhöhung in 2026", 3, 66)
  + gross(1100, "KREDITE ↑", R, 150) + pille(110, 1380, "aber: Sparer profitieren evtl.", G, 50, 3), OUT + "B.jpg")
