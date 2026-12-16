"""GEZ-Brief 2026: Cover im VIRALEN Muster (scripts/cover_viral.py)."""
import sys; sys.path.insert(0, "/home/user/tiktok-videos/scripts")
from cover_viral import titel, karte, gross, pille, speichern, G, R, O
OUT = "/home/user/tiktok-videos/renders/thumbnails/gez-brief-2026-"

speichern(titel([("GEZ-Brief", "w"), ("660 €", "box"), ("Nachzahlung?", "w")], 250, 108) + karte(120, 770, 840, "Briefe ab 14.12.", -3, 66)
  + gross(1100, "bis 660,96 €", R, 140) + pille(130, 1380, "aber: nur der Höchstwert", O, 52, -3), OUT + "A.jpg")
speichern(titel([("Post vom", "w"), ("BEITRAGSSERVICE", "box"), ("Was tun?", "w")], 250, 92) + karte(120, 770, 840, "Auch antworten, wenn du schon zahlst", 3, 56)
  + gross(1100, "KOSTENLOS", G, 150) + pille(150, 1380, "aber: keine Links in SMS", R, 52, 3), OUT + "B.jpg")
