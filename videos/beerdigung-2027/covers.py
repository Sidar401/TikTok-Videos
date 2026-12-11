"""Beerdigung 2027: Cover im VIRALEN Muster (scripts/cover_viral.py), zurückhaltend (sensibles Thema)."""
import sys; sys.path.insert(0, "/home/user/tiktok-videos/scripts")
from cover_viral import titel, karte, gross, pille, speichern, G, R, O
OUT = "/home/user/tiktok-videos/renders/thumbnails/beerdigung-2027-"

speichern(titel([("Beerdigung", "w"), ("2027", "box"), ("teurer?", "w")], 250, 108) + karte(120, 760, 840, "Umsatzsteuer auf Friedhofs&shy;leistungen", -3, 66)
  + gross(1130, "19 %", R, 160) + pille(110, 1380, "aber: eigenes Grab meist ohne", G, 50, -3), OUT + "A.jpg")
speichern(titel([("Sterben wird", "w"), ("TEURER", "box"), ("Stimmt das?", "w")], 250, 108) + karte(120, 760, 840, "Nicht jede Beerdigung betroffen", 3, 64)
  + gross(1130, "19 % USt", O, 128) + pille(120, 1380, "Gemeinde entscheidet", R, 54, 3), OUT + "B.jpg")
