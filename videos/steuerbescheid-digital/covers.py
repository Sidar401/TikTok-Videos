"""Steuerbescheid digital: Cover im VIRALEN Muster (scripts/cover_viral.py)."""
import sys; sys.path.insert(0, "/home/user/tiktok-videos/scripts")
from cover_viral import titel, karte, gross, pille, speichern, G, R, O
OUT = "/home/user/tiktok-videos/renders/thumbnails/steuerbescheid-digital-"

speichern(titel([("Steuerbescheid", "w"), ("KEIN BRIEF", "box"), ("mehr ab 2027?", "w")], 250, 100) + karte(120, 770, 840, "Ab 2027 digital über ELSTER", -3, 62)
  + gross(1100, "DIGITAL", R, 200) + pille(110, 1380, "aber: Postversand beantragen", G, 50, -3), OUT + "A.jpg")
speichern(titel([("Steuerbescheid", "w"), ("OHNE ELSTER?", "box"), ("Was gilt?", "w")], 250, 100) + karte(120, 770, 840, "Ohne Konto bleibt es beim Brief", 3, 60)
  + gross(1100, "BRIEF", G, 220) + pille(110, 1380, "aber: Einspruchsfrist beachten", R, 50, 3), OUT + "B.jpg")
