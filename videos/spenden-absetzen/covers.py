"""Spenden absetzen: Cover im VIRALEN Muster (scripts/cover_viral.py)."""
import sys; sys.path.insert(0, "/home/user/tiktok-videos/scripts")
from cover_viral import titel, karte, gross, pille, speichern, G, R, O
OUT = "/home/user/tiktok-videos/renders/thumbnails/spenden-absetzen-"

speichern(titel([("Spenden von", "w"), ("DER STEUER", "box"), ("absetzen?", "w")], 250, 108) + karte(120, 770, 840, "Bis 300 € reicht der Kontoauszug", -3, 62)
  + gross(1100, "20 %", G, 230) + pille(110, 1380, "aber: nicht an Einzelpersonen", R, 50, -3), OUT + "A.jpg")
speichern(titel([("Spende ohne", "w"), ("QUITTUNG", "box"), ("absetzbar?", "w")], 250, 108) + karte(120, 770, 840, "Bis 300 € pro Spende", 3, 66)
  + gross(1090, "JA", G, 220) + pille(120, 1380, "aber: ab 300 € Bescheinigung", O, 50, 3), OUT + "B.jpg")
