"""Stromsteuer 2027: Cover im VIRALEN Muster (scripts/cover_viral.py)."""
import sys; sys.path.insert(0, "/home/user/tiktok-videos/scripts")
from cover_viral import titel, karte, gross, pille, speichern, G, R, O
OUT = "/home/user/tiktok-videos/renders/thumbnails/stromsteuer-2027-"

speichern(titel([("Stromsteuer", "w"), ("SINKT", "box"), ("wirklich?", "w")], 250, 108) + karte(120, 760, 840, "2,05 → 0,1 Cent pro kWh", -3, 62)
  + gross(1130, "28–88 €", G, 150) + pille(150, 1380, "aber: nur wenn weitergegeben", R, 50, -3), OUT + "A.jpg")
speichern(titel([("Strom wird", "w"), ("BILLIGER", "box"), ("ab Januar?", "w")], 250, 108) + karte(120, 760, 840, "Stromsteuer 2027", 3, 78)
  + gross(1130, "−2,3 Cent", G, 140) + pille(180, 1380, "aber: nur für 2027", O, 54, 3), OUT + "B.jpg")
