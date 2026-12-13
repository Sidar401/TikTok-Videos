#!/usr/bin/env python3
"""DEMO (nicht posten): Deutschlandticket 2027 (66,80 EUR ab 1.1.2027; 49 -> 58 -> 63 -> 66,80; 801,60 EUR/Jahr; Preisindex)"""
import sys
from pathlib import Path

HERE = Path(__file__).parent
W_ = HERE.parent.parent
sys.path.insert(0, str(W_ / "scripts"))
from analyse_kit import (GELB, GRAU, GRUEN, KIT_CSS, KIT_JS, OR, ROT, balken, hand, icon_gross, kalender, karte, kasten, kit_assets, kreis, laufband_szene, linie, pfeil, raster, stempel, vergleich, zettel)  # noqa: E402
from glow_short import TEILEN_SVG, build, cta_szene, partikel, t, zeiten  # noqa: E402

kit_assets(HERE, [])
cap, st, en, DAUER = zeiten(HERE)

# 1 Hook
S1 = (KIT_CSS + icon_gross("i1", "🚆", 0, 420, 300, GRUEN, True) + t("h1", "DEUTSCHLAND&shy;TICKET", 800, 110, "glow-g") + hand("h-h", "schon wieder teurer!", 540, 1010, 84, GELB, -3, True) + partikel("h-p", 540, 650, 22, (GRUEN, GELB, "#fff"), 560))


def j1(a, d):
    return KIT_JS + f' pop("#i1", {a}); slam("#h1", {a} + 0.2); flash({a} + 0.2, 0.4); burst("#h-p", {a} + 0.3); pop("#h-h", {cap("s1", 2)});'


# 2 63 -> 66,80
B2 = 1090
S2 = (karte("r-k", 90, 440, 900, 720, "Deutschlandticket pro Monat", "ab Januar") + balken("r-a", 230, B2, 230, 400, GRAU, "63 €", "heute", 56) + balken("r-b", 620, B2, 230, 424, ROT, "66,80 €", "ab 2027", 56)
      + stempel("r-s", "+3,80 €", 390, 560, ROT, 70, -8))


def j2(a, d):
    return f'pop("#r-k", {a}); wachs("#r-a", {a} + 0.2, 0.6); pop("#r-a-o", {a} + 0.7); wachs("#r-b", {cap("s2", 0)} + 0.9, 0.6); pop("#r-b-o", {cap("s2", 1)} - 0.4); stempeln("#r-s", {cap("s2", 1)} + 0.3);'


# 3 Zeitreise 49 -> 58 -> 63 -> 66,80
B3 = 1110
S3 = (karte("z-k", 70, 440, 940, 720, "So wurde es teurer", "pro Monat") + balken("z-a", 130, B3, 170, 330, GRUEN, "49 €", "2023", 50) + balken("z-b", 350, B3, 170, 390, GELB, "58 €", "2025", 50)
      + balken("z-c", 570, B3, 170, 423, OR, "63 €", "2026", 50) + balken("z-d", 790, B3, 170, 449, ROT, "66,80 €", "2027", 46))


def j3(a, d):
    return (f'pop("#z-k", {a}); wachs("#z-a", {a} + 0.15, 0.5); pop("#z-a-o", {a} + 0.6); wachs("#z-b", {a} + 1.0, 0.5); pop("#z-b-o", {a} + 1.45); wachs("#z-c", {a} + 1.9, 0.5); pop("#z-c-o", {a} + 2.35);'
            f' wachs("#z-d", {a} + 2.8, 0.5); pop("#z-d-o", {a} + 3.25);')


# 4 +36 %
S4 = (icon_gross("p-i", "📈", 0, 430, 220, ROT, True) + t("p-z", "+36 %", 700, 220, "glow-r") + hand("p-h", "seit dem Start", 540, 1000, 76, GELB, -3, True) + kreis("p-kr", 540, 840, 400, 150, GELB, 7))


def j4(a, d):
    return f'pop("#p-i", {a}); slam("#p-z", {cap("s4", 1)} - 0.2); draw("#p-kr-p", {cap("s4", 1)} + 0.2, 0.5); pop("#p-h", {cap("s4", 1)} + 0.6);'


# 5 Teilen
cta_html, cta_js = cta_szene("te", TEILEN_SVG, "Schick das jemandem,<br/>der damit zur<br/>Arbeit fährt!")

# 6 über 800 EUR: 12 Monate Raster
S6 = (raster("m-r", 190, 450, 4, 3, 150, 30, OR, GELB) + hand("m-h", "12 Monate", 540, 1000, 66, GELB, -3, True) + t("m-z", "800 €+", 1060, 130, "glow-r"))


def j6(a, d):
    return f'pop("#m-r", {a} + 0.2); pop("#m-h", {cap("s6", 1)}); slam("#m-z", {cap("s6", 2)} - 0.1);'


# 7 801,60 / +45,60
S7 = (t("e-z", "801,60 €", 480, 160, "glow-r") + hand("e-h", "pro Jahr", 540, 700, 74, GELB, -3, True) + kasten("e-k", "+45,60 € mehr", 160, 840, 760, 170, ROT, 66, "") + hand("e-h2", "als in diesem Jahr", 540, 1060, 60, GELB, -2, True))


def j7(a, d):
    return f'slam("#e-z", {a} + 0.1); pop("#e-h", {a} + 0.7); pop("#e-k", {cap("s7", 1)}); pop("#e-h2", {cap("s7", 2)});'


# 8 Politik -> Index
S8 = (vergleich("v8", "BISHER", "Politik<br/>beschließt", "AB 2027", "Preis&shy;index<br/>rechnet", GRAU, OR, 480, 380) + stempel("v8-s", "NEU", 420, 960, GRUEN, 80, -8))


def j8(a, d):
    return f'pop("#v8-l", {a}); pop("#v8-r", {cap("s8", 2)} - 0.3); stempeln("#v8-s", {cap("s8", 2)} + 0.5);'


# 9 2028 ?
S9 = (kalender("j-k", "AB", "2028", 290, 460, 500, GELB, "") + t("j-q", "?", 1050, 200, "glow-o") + hand("j-h", "kann weiter steigen", 540, 990, 66, GELB, -3, True))


def j9(a, d):
    return f'pop("#j-k", {a}); pop("#j-h", {cap("s9", 1)}); slam("#j-q", {cap("s9", 1)} + 0.5);'


# 10 nachrechnen
S10 = (icon_gross("n-i", "🧮", 0, 440, 280, OR, True) + kasten("n-k", "Fahrten nachrechnen", 110, 840, 860, 170, GRUEN, 62, "") + kreis("n-kr", 540, 925, 470, 120, GELB, 7))


def j10(a, d):
    return f'pop("#n-i", {a}); pop("#n-k", {cap("s10", 1)}); draw("#n-kr-p", {cap("s10", 2)}, 0.5);'


# 11 Hinweis
S11 = (zettel("hw-z", "Keine Anlage&shy;beratung –<br/>nur eine Erklärung", 200, 560, 680, 86, GELB, -3) + stempel("hw-s", "INFO", 640, 940, OR, 70, 12))


def j11(a, d):
    return (f'tl.fromTo("#hw-z", {{ y: -500, rotation: -20, opacity: 0 }}, {{ y: 0, rotation: -3, opacity: 1, duration: 0.5, ease: "back.out(1.4)" }}, {a});'
            f' stempeln("#hw-s", {cap("s11", 1)});')


SZENEN = [(0.0, st("s2"), S1, j1), (st("s2"), st("s3"), S2, j2), (st("s3"), st("s4"), S3, j3), (st("s4"), st("s5"), S4, j4), (st("s5"), st("s6"), cta_html, cta_js), (st("s6"), st("s7"), S6, j6),
          (st("s7"), st("s8"), S7, j7), (st("s8"), st("s9"), S8, j8), (st("s9"), st("s10"), S9, j9), (st("s10"), st("s11"), S10, j10), (st("s11"), DAUER, S11, j11)]
SZENEN.append(laufband_szene([("DEUTSCHLANDTICKET 63 → 66,80 €", ROT), ("49 € IM JAHR 2023", GRUEN), ("+36 % SEIT DEM START", ROT), ("801,60 € PRO JAHR", OR), ("AB 2027 PREISINDEX", GELB)], DAUER, top=1190, farbe=ROT))

SFX = [(0.0, "bass-schlag"), (0.2, "nv-boom-kurz"), (st("s2"), "whoosh-weich"), (st("s2") + 2.5, "stempel"), (st("s3"), "whoosh-schnell"), (st("s4"), "whoosh-weich"), (cap("s4", 1), "nv-boom-kurz"), (st("s5"), "swipe"), (st("s6"), "whoosh-weich"),
       (cap("s6", 2), "nv-boom-kurz"), (st("s7"), "whoosh-schnell"), (cap("s7", 1), "stempel"), (st("s8"), "whoosh-weich"), (cap("s8", 2) + 0.5, "stempel"), (st("s9"), "whoosh-schnell"), (st("s10"), "whoosh-weich"), (st("s11"), "swipe"), (cap("s11", 1), "stempel")]

if __name__ == "__main__":
    build(HERE, SZENEN, SFX)
