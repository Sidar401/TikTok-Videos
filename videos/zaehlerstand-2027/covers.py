"""Zählerstand 2027: Cover im VIRALEN Muster (scripts/cover_viral.py)."""
import sys; sys.path.insert(0, "/home/user/tiktok-videos/scripts")
from cover_viral import titel, karte, gross, pille, speichern, G, R, O
OUT = "/home/user/tiktok-videos/renders/thumbnails/zaehlerstand-2027-"

speichern(titel([("Neue Steuer", "w"), ("AUF STROM", "box"), ("ab Januar?", "w")], 250, 108) + karte(120, 770, 840, "Stromsteuer 2,05 → 0,1 Cent", -3, 62)
  + gross(1100, "NEIN", G, 210) + pille(110, 1380, "aber: Zähler am 31.12. ablesen", O, 50, -3), OUT + "A.jpg")
speichern(titel([("Zähler am", "w"), ("31.12.", "box"), ("ablesen?", "w")], 250, 112) + karte(120, 770, 840, "Verbraucherzentrale rät dazu", 3, 62)
  + gross(1100, "28–88 €", G, 170) + pille(170, 1380, "aber: keine Pflicht", R, 52, 3), OUT + "B.jpg")
