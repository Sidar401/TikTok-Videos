"""Diabetes-Faktencheck: Cover im VIRALEN Muster (scripts/cover_viral.py)."""
import sys; sys.path.insert(0, "/home/user/tiktok-videos/scripts")
from cover_viral import titel, karte, gross, pille, speichern, G, R, O
OUT = "/home/user/tiktok-videos/renders/thumbnails/diabetes-faktencheck-"

speichern(titel([("Staatsgeld für", "w"), ("DIABETIKER", "box"), ("ab morgen?", "w")], 250, 108) + karte(120, 770, 840, "Angeblich im Monat", -3, 66)
  + gross(1100, "1.570 €", R, 190) + pille(150, 1380, "aber: kein Beleg gefunden", O, 52, -3), OUT + "A.jpg")
speichern(titel([("Gibt es", "w"), ("MONATSGELD", "box"), ("für Chroniker?", "w")], 250, 108) + karte(120, 770, 840, "Video mit 400.000+ Aufrufen", 3, 62)
  + gross(1100, "KEIN BELEG", R, 140) + pille(130, 1380, "aber: Kassen-Bonus bis 300 €", G, 50, 3), OUT + "B.jpg")
