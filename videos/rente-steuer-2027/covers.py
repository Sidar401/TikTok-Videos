"""Rente 2027 Steuer: Cover im VIRALEN Muster (scripts/cover_viral.py)."""
import sys; sys.path.insert(0, "/home/user/tiktok-videos/scripts")
from cover_viral import titel, karte, gross, pille, speichern, G, R, O
OUT = "/home/user/tiktok-videos/renders/thumbnails/rente-steuer-2027-"

speichern(titel([("Rente 2027:", "w"), ("84,5 %", "box"), ("Steuer?", "w")], 250, 112) + karte(120, 770, 840, "Anteil der Rente, der steuerpflichtig ist", -3, 56)
  + gross(1100, "NEIN", G, 210) + pille(130, 1380, "aber: kein Steuersatz!", O, 52, -3), OUT + "A.jpg")
speichern(titel([("Neurentner", "w"), ("STEUERSCHOCK", "box"), ("2027?", "w")], 250, 100) + karte(120, 770, 840, "84,5 % steuerpflichtig", 3, 64)
  + gross(1100, "ENTWARNUNG", G, 100) + pille(110, 1380, "aber: Erhöhungen voll besteuert", R, 48, 3), OUT + "B.jpg")
