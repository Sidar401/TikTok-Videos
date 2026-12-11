#!/usr/bin/env python3
"""FORMAT-VIRAL Börsenrückblick Fr 11.12.2026 (Tempo 1.25): Dax −1,13 % 25.316, Woche −2,3 %, KI-Finanzierung/Zins-Sorgen, BMW +2,8 %, Deutsche Börse −2,8 %, Siemens Energy −1,9 %, Nasdaq 100 fast +2 %. Laufband ganze Länge."""
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).parent
W_ = HERE.parent.parent
sys.path.insert(0, str(W_ / "scripts"))
from analyse_kit import (GELB, GRAU, GRUEN, KIT_CSS, KIT_JS, OR, ROT, hand, kasten, kit_assets, kreis, laufband_szene, logo_karte, stempel, zettel)  # noqa: E402
from glow_short import TEILEN_SVG, build, cta_szene, partikel, t, zeiten  # noqa: E402

kit_assets(HERE, ["bmw", "siemens-energy", "nasdaq"])
cap, st, en, DAUER = zeiten(HERE)

S1 = (KIT_CSS + t("h1", "BÖRSE HEUTE", 620, 124, "glow-o") + hand("h-h", "in 60 Sekunden", 540, 860, 90, GELB, -3, True) + partikel("h-p", 540, 700, 22, (OR, GELB, "#fff"), 560))


def j1(a, d):
    return KIT_JS + f' slam("#h1", {a} + 0.3); flash({a} + 0.3, 0.4); burst("#h-p", {a} + 0.4); pop("#h-h", {cap("s1", 2)});'


S2 = (hand("d-t", "Dax-Schlusskurs", 540, 470, 76, GELB, -3, True) + t("d-z", "25.316", 640, 170, "glow-r") + t("d-p", "−1,13 %", 860, 130, "glow-r") + kreis("d-kr", 540, 960, 330, 90, GELB, 6)
      + hand("d-h", "Punkte", 540, 1060, 70, GELB, -3, True))


def j2(a, d):
    return f'pop("#d-t", {a}); slam("#d-z", {cap("s2", 0)} + 0.4); slam("#d-p", {cap("s2", 1)} + 0.5); draw("#d-kr-p", {cap("s2", 2)}, 0.45); pop("#d-h", {cap("s2", 2)} + 0.4);'


S3 = (hand("w-t", "Auf die Woche gesehen", 540, 480, 66, GELB, -3, True) + t("w-z", "−2,3 %", 640, 190, "glow-r") + kreis("w-kr", 540, 760, 380, 110, GELB, 7))


def j3(a, d):
    return f'pop("#w-t", {a}); slam("#w-z", {cap("s3", 1)} - 0.2); draw("#w-kr-p", {cap("s3", 1)} + 0.4, 0.45);'


S4 = (kasten("g-a", "Sorge: KI-Finanzierung", 100, 480, 880, 170, ROT, 54, "") + kasten("g-b", "Fed &amp; EZB: Zinserhöhungen?", 100, 740, 880, 170, OR, 52, "") + hand("g-h", "mögliche weitere Schritte", 540, 1010, 60, GELB, -3, True))


def j4(a, d):
    return f'pop("#g-a", {cap("s4", 1)}); pop("#g-b", {cap("s4", 3)} - 0.2); pop("#g-h", {cap("s4", 3)} + 0.5);'


cta_html, cta_js = cta_szene("te", TEILEN_SVG, "Schick das jemandem,<br/>der sein Geld<br/>an der Börse hat!")

S6 = (logo_karte("b-l", "bmw", 340, 460, 400, 260, pad=0.1) + t("b-z", "+2,8 %", 880, 170, "glow-g") + hand("b-h", "stärkster Dax-Wert", 540, 1090, 70, GRUEN, -3, True))


def j6(a, d):
    return f'pop("#b-l", {cap("s6", 1)} - 0.4); slam("#b-z", {cap("s6", 1)} + 0.2); pop("#b-h", {cap("s6", 2)});'


T7 = cap("s7", 3) - 0.3
S7a = (kasten("o-l", "Deutsche Börse", 130, 480, 820, 200, OR, 66, "") + t("o-z", "−2,8 %", 880, 170, "glow-r")
       + hand("o-h", "Kaufempfehlung zurückgezogen", 540, 1090, 56, GELB, -3, True))


def j7a(a, d):
    return f'pop("#o-l", {a}); slam("#o-z", {a} + 0.3); pop("#o-h", {cap("s7", 2)});'


S7b = (logo_karte("e-l", "siemens-energy", 290, 460, 500, 260, pad=0.1) + t("e-z", "−1,9 %", 880, 170, "glow-r"))


def j7b(a, d):
    return f'pop("#e-l", {a}); slam("#e-z", {a} + 0.3);'


S8 = (logo_karte("n-l", "nasdaq", 290, 460, 500, 260, pad=0.1) + t("n-z", "fast +2 %", 880, 150, "glow-g") + hand("n-h", "USA besser: Nasdaq 100", 540, 1080, 62, GRUEN, -3, True))


def j8(a, d):
    return f'pop("#n-l", {a}); slam("#n-z", {cap("s8", 1)}); pop("#n-h", {cap("s8", 2)});'


S9 = (zettel("hw-z", "Keine Anlage&shy;beratung –<br/>nur eine Erklärung", 200, 560, 680, 86, GELB, -3) + stempel("hw-s", "INFO", 640, 940, OR, 70, 12))


def j9(a, d):
    return (f'tl.fromTo("#hw-z", {{ y: -500, rotation: -20, opacity: 0 }}, {{ y: 0, rotation: -3, opacity: 1, duration: 0.5, ease: "back.out(1.4)" }}, {a});'
            f' stempeln("#hw-s", {cap("s9", 1)});')


SZENEN = [(0.0, st("s2"), S1, j1), (st("s2"), st("s3"), S2, j2), (st("s3"), st("s4"), S3, j3), (st("s4"), st("s5"), S4, j4), (st("s5"), st("s6"), cta_html, cta_js), (st("s6"), st("s7"), S6, j6),
          (st("s7"), T7, S7a, j7a), (T7, st("s8"), S7b, j7b), (st("s8"), st("s9"), S8, j8), (st("s9"), DAUER, S9, j9)]
SZENEN.append(laufband_szene([("DAX 25.316 ▼ −1,13 %", ROT), ("WOCHE −2,3 %", ROT), ("BMW +2,8 %", GRUEN), ("DEUTSCHE BÖRSE −2,8 %", ROT), ("SIEMENS ENERGY −1,9 %", ROT), ("EUROSTOXX 50 −0,74 %", ROT)], DAUER, top=1190, farbe=ROT))

SFX = [(0.0, "bass-schlag"), (0.3, "nv-boom-kurz"), (st("s2"), "whoosh-weich"), (cap("s2", 1) + 0.5, "kurve-runter"), (st("s3"), "whoosh-schnell"), (cap("s3", 1), "nv-boom-kurz"), (st("s4"), "whoosh-weich"),
       (st("s5"), "swipe"), (st("s6"), "whoosh-schnell"), (st("s7"), "whoosh-weich"), (T7, "whoosh-schnell"), (st("s8"), "whoosh-weich"), (st("s9"), "swipe"), (cap("s9", 1), "stempel")]

if __name__ == "__main__":
    build(HERE, SZENEN, SFX)
