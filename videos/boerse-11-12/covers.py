"""Börsenrückblick 11.12.: Cover im VIRALEN Muster (scripts/cover_viral.py)."""
import sys; sys.path.insert(0, "/home/user/tiktok-videos/scripts")
from cover_viral import titel, karte, gross, pille, speichern, G, R, O
OUT = "/home/user/tiktok-videos/renders/thumbnails/boerse-11-12-"
LOGO = "file:///home/user/tiktok-videos/brand/logos/"


def logokarte(datei, x=190, y=760, w=700, h=260, dreh=-3):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:34px;background:#fff;box-shadow:0 0 90px #ffffff55;transform:rotate({dreh}deg);'
            f'display:flex;align-items:center;justify-content:center;padding:36px 60px;z-index:2"><img src="{LOGO}{datei}" style="max-width:100%;max-height:100%;object-fit:contain"/></div>')


speichern(titel([("Dax-Woche:", "w"), ("MINUS 2,3 %", "box"), ("Warum?", "w")], 250, 108) + karte(120, 760, 840, "Dax-Schluss: 25.316", -3, 80)
  + gross(1130, "&minus;1,13 %", R, 140) + pille(130, 1380, "aber: Nasdaq 100 fast +2 %", G, 52, -3), OUT + "A.jpg")
speichern(titel([("BMW steigt,", "w"), ("DAX", "box"), ("fällt?", "w")], 250, 108) + logokarte("bmw.svg", 290, 760, 500, 260, -3)
  + gross(1130, "+2,8 %", G, 150) + pille(150, 1380, "aber: Dax &minus;1,13 %", R, 54, 3), OUT + "B.jpg")
