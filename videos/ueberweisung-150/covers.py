"""Ueberweisung 150 Euro: Cover im VIRALEN Muster (scripts/cover_viral.py)."""
import sys; sys.path.insert(0, "/home/user/tiktok-videos/scripts")
from cover_viral import titel, karte, gross, pille, speichern, G, R, O
OUT = "/home/user/tiktok-videos/renders/thumbnails/ueberweisung-150-"

speichern(titel([("Banken sperren", "w"), ("150 €", "box"), ("Überweisungen?", "w")], 250, 100) + karte(120, 770, 840, "Behauptung auf TikTok", -3, 66)
  + gross(1100, "FALSCH", R, 200) + pille(110, 1380, "aber: Ampel-Check ist echt", O, 52, -3), OUT + "A.jpg")
speichern(titel([("Neue Regel bei", "w"), ("ÜBERWEISUNGEN", "box"), ("seit Oktober?", "w")], 250, 92) + karte(120, 770, 840, "Name und IBAN werden geprüft", 3, 60)
  + gross(1100, "ECHT", G, 220) + pille(150, 1380, "aber: keine Betragsgrenze", R, 52, 3), OUT + "B.jpg")
