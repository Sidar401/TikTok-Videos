#!/usr/bin/env python3
"""FORMAT-VIRAL Börsenrückblick Do 10.12.2026: Dax −1,43 % 25.605, Zins-/KI-Sorgen (Fed gestern +0,25 → 4,00–4,25 %, 2 weitere Schritte 2027), 6 von 40 im Plus, SAP −3,4 %, Rheinmetall +3,1 %, MDax −0,99 %. Laufband ganze Länge."""
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).parent
W_ = HERE.parent.parent
sys.path.insert(0, str(W_ / "scripts"))
from analyse_kit import (GELB, GRAU, GRUEN, KIT_CSS, KIT_JS, OR, ROT, hand, kasten, kit_assets, kreis, laufband_szene, logo_karte, stempel, zettel)  # noqa: E402
from glow_short import TEILEN_SVG, build, cta_szene, partikel, t, zeiten  # noqa: E402

kit_assets(HERE, ["sap", "rheinmetall"])
shutil.copy(W_ / "brand/logos/fed.png", HERE / "assets/logos/fed.png")
cap, st, en, DAUER = zeiten(HERE)


def lpng(id_, name, x, y, w, h, **k):
    return logo_karte(id_, name, x, y, w, h, **k).replace(f"{name}.svg", f"{name}.png")


S1 = (KIT_CSS + t("h1", "BÖRSE HEUTE", 620, 124, "glow-o") + hand("h-h", "in 60 Sekunden", 540, 860, 90, GELB, -3, True) + partikel("h-p", 540, 700, 22, (OR, GELB, "#fff"), 560))


def j1(a, d):
    return KIT_JS + f' slam("#h1", {a} + 0.3); flash({a} + 0.3, 0.4); burst("#h-p", {a} + 0.4); pop("#h-h", {cap("s1", 2)});'


S2 = (hand("d-t", "Dax-Schlusskurs", 540, 470, 76, GELB, -3, True) + t("d-z", "25.605", 640, 170, "glow-r") + t("d-p", "−1,43 %", 860, 130, "glow-r") + kreis("d-kr", 540, 960, 330, 90, GELB, 6)
      + hand("d-h", "Punkte", 540, 1060, 70, GELB, -3, True))


def j2(a, d):
    return f'pop("#d-t", {a}); slam("#d-z", {cap("s2", 0)} + 0.5); slam("#d-p", {cap("s2", 1)} + 0.6); draw("#d-kr-p", {cap("s2", 2)}, 0.45); pop("#d-h", {cap("s2", 2)} + 0.5);'


S3 = (t("m-z", "−370", 560, 190, "glow-r") + hand("m-h", "Punkte weniger als gestern", 540, 850, 66, GELB, -3, True))


def j3(a, d):
    return f'slam("#m-z", {a} + 0.1); pop("#m-h", {cap("s3", 1)});'


S4 = (lpng("w-fed", "fed", 100, 470, 320, 170, pad=0.1) + kasten("w-k", "Zins- &amp; KI-Sorgen", 450, 480, 540, 150, ROT, 46, "") + hand("w-h", "Fed erhöht, 2 weitere Schritte 2027", 540, 800, 56, GELB, -3, True)
      + stempel("w-s", "4,00–4,25 %", 250, 940, OR, 80, -6))


def j4(a, d):
    return f'pop("#w-fed", {a}); pop("#w-k", {cap("s4", 1)}); pop("#w-h", {cap("s4", 3)} - 0.3); stempeln("#w-s", {cap("s4", 4)});'


cta_html, cta_js = cta_szene("te", TEILEN_SVG, "Schick das jemandem,<br/>der sein Geld<br/>an der Börse hat!")

S6 = (t("p-z", "6 von 40", 560, 150, "glow-r") + hand("p-h", "Dax-Werten im Plus", 540, 840, 76, GELB, -3, True) + kreis("p-kr", 540, 640, 400, 100, GELB, 7))


def j6(a, d):
    return f'slam("#p-z", {cap("s6", 1)} - 0.2); draw("#p-kr-p", {cap("s6", 1)} + 0.4, 0.5); pop("#p-h", {cap("s6", 2)});'


S7a = (logo_karte("s-l", "sap", 290, 460, 500, 260, pad=0.12) + t("s-z", "−3,4 %", 880, 170, "glow-r") + hand("s-h", "Schlusslicht im Dax", 540, 1090, 70, GELB, -3, True))


def j7a(a, d):
    return f'pop("#s-l", {a}); slam("#s-z", {cap("s7", 0)} + 0.4); pop("#s-h", {cap("s7", 1)});'


S7b = (logo_karte("r-l", "rheinmetall", 290, 460, 500, 260, pad=0.1) + t("r-z", "+3,1 %", 880, 170, "glow-g") + hand("r-h", "stärkster Wert", 540, 1090, 70, GRUEN, -3, True))


def j7b(a, d):
    return f'pop("#r-l", {a}); slam("#r-z", {a} + 0.3); pop("#r-h", {a} + 1.0);'


S8 = (hand("x-t", "MDax", 540, 470, 76, GELB, -3, True) + t("x-z", "−0,99 %", 640, 170, "glow-r"))


def j8(a, d):
    return f'pop("#x-t", {a}); slam("#x-z", {a} + 0.4);'


S9 = (zettel("hw-z", "Keine Anlage&shy;beratung –<br/>nur eine Erklärung", 200, 560, 680, 86, GELB, -3) + stempel("hw-s", "INFO", 640, 940, OR, 70, 12))


def j9(a, d):
    return (f'tl.fromTo("#hw-z", {{ y: -500, rotation: -20, opacity: 0 }}, {{ y: 0, rotation: -3, opacity: 1, duration: 0.5, ease: "back.out(1.4)" }}, {a});'
            f' stempeln("#hw-s", {cap("s9", 1)});')


T7 = cap("s7", 5) - 0.2
SZENEN = [(0.0, st("s2"), S1, j1), (st("s2"), st("s3"), S2, j2), (st("s3"), st("s4"), S3, j3), (st("s4"), st("s5"), S4, j4), (st("s5"), st("s6"), cta_html, cta_js), (st("s6"), st("s7"), S6, j6),
          (st("s7"), T7, S7a, j7a), (T7, st("s8"), S7b, j7b), (st("s8"), st("s9"), S8, j8), (st("s9"), DAUER, S9, j9)]
SZENEN.append(laufband_szene([("DAX 25.605 ▼ −1,43 %", ROT), ("MDAX −0,99 %", ROT), ("SAP −3,4 %", ROT), ("RHEINMETALL +3,1 %", GRUEN), ("FED 4,00–4,25 %", GELB)], DAUER, top=1190, farbe=ROT))

SFX = [(0.0, "bass-schlag"), (0.3, "nv-boom-kurz"), (st("s2"), "whoosh-weich"), (cap("s2", 1) + 0.6, "kurve-runter"), (st("s3"), "whoosh-schnell"), (st("s4"), "whoosh-weich"), (cap("s4", 4), "stempel"),
       (st("s5"), "swipe"), (st("s6"), "whoosh-schnell"), (cap("s6", 1), "nv-boom-kurz"), (st("s7"), "whoosh-weich"), (T7, "whoosh-schnell"), (st("s8"), "whoosh-weich"), (st("s9"), "swipe"), (cap("s9", 1), "stempel")]

if __name__ == "__main__":
    build(HERE, SZENEN, SFX)
