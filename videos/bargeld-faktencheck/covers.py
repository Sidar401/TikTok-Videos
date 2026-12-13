"""Bargeld-Faktencheck: Cover im VIRALEN Muster (scripts/cover_viral.py)."""
import sys; sys.path.insert(0, "/home/user/tiktok-videos/scripts")
from cover_viral import titel, karte, gross, pille, speichern, G, R, O
OUT = "/home/user/tiktok-videos/renders/thumbnails/bargeld-faktencheck-"

speichern(titel([("Prüft der", "w"), ("AUTOMAT", "box"), ("dein Bargeld?", "w")], 250, 108) + karte(120, 760, 840, "Herkunftsnachweis erst ab", -3, 62)
  + gross(1130, "10.000 €", G, 150) + pille(150, 1380, "aber: keine neuen Regeln", R, 50, -3), OUT + "A.jpg")
speichern(titel([("Wird dein", "w"), ("BARGELD", "box"), ("gemeldet?", "w")], 250, 108) + karte(120, 760, 840, "Nur bei Verdacht, nicht ans Finanzamt", 3, 62)
  + gross(1130, "NEIN", G, 190) + pille(180, 1380, "aber: Aufteilen hilft nicht", O, 50, 3), OUT + "B.jpg")
