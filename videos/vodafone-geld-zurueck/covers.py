"""Vodafone Geld zurück: Cover im VIRALEN Muster (scripts/cover_viral.py)."""
import sys; sys.path.insert(0, "/home/user/tiktok-videos/scripts")
from cover_viral import titel, karte, gross, pille, speichern, G, R, O
OUT = "/home/user/tiktok-videos/renders/thumbnails/vodafone-geld-zurueck-"
LOGO = '<img src="file:///home/user/tiktok-videos/brand/logos/vodafone.png" style="height:150px;display:block;margin:0 auto"/>'

speichern(titel([("Kriegst du", "w"), ("GELD", "box"), ("von Vodafone?", "w")], 250, 108) + karte(220, 770, 640, LOGO, -3, 60)
  + gross(1100, "bis 200 €", G, 170) + pille(150, 1380, "aber: nicht automatisch", R, 52, -3), OUT + "A.jpg")
speichern(titel([("Vodafone", "w"), ("5 € MEHR", "box"), ("zurück?", "w")], 250, 108) + karte(220, 770, 640, LOGO, 3, 60)
  + gross(1100, "KOSTENLOS", G, 150) + pille(180, 1380, "aber: nur Festnetz & Kabel", O, 50, 3), OUT + "B.jpg")
