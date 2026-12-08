#!/usr/bin/env python3
"""FORMAT-VIRAL Börsenrückblick Di 08.12.2026: Dax 25.759 (−0,16 %), 26.000 zu hoch, Fed-Warten, Thyssenkrupp −11 %, MDax −0,86 %, KI-Zweifel, Fed Mi 9.12. Laufband ganze Länge."""
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).parent
W_ = HERE.parent.parent
sys.path.insert(0, str(W_ / "scripts"))
from analyse_kit import (GELB, GRAU, GRUEN, KIT_CSS, KIT_JS, OR, ROT, hand, kalender, kasten, kit_assets, kreis, laufband_szene, logo_karte, stempel, zettel)  # noqa: E402
from glow_short import TEILEN_SVG, build, cta_szene, partikel, t, zeiten  # noqa: E402

kit_assets(HERE, ["thyssenkrupp"])
shutil.copy(W_ / "brand/logos/fed.png", HERE / "assets/logos/fed.png")
cap, st, en, DAUER = zeiten(HERE)


def lpng(id_, name, x, y, w, h, **k):
    return logo_karte(id_, name, x, y, w, h, **k).replace(f"{name}.svg", f"{name}.png")


S1 = (KIT_CSS + t("h1", "BÖRSE HEUTE", 620, 124, "glow-o") + hand("h-h", "in 60 Sekunden", 540, 860, 90, GELB, -3, True) + partikel("h-p", 540, 700, 22, (OR, GELB, "#fff"), 560))


def j1(a, d):
    return KIT_JS + f' slam("#h1", {a} + 0.3); flash({a} + 0.3, 0.4); burst("#h-p", {a} + 0.4); pop("#h-h", {cap("s1", 2)});'


S2 = (hand("d-t", "Dax-Schlusskurs", 540, 470, 76, GELB, -3, True) + t("d-z", "25.759", 640, 170, "glow-r") + t("d-p", "−0,16 %", 860, 130, "glow-r") + kreis("d-kr", 540, 960, 330, 90, GELB, 6)
      + hand("d-h", "Punkte", 540, 1060, 70, GELB, -3, True))


def j2(a, d):
    return f'pop("#d-t", {a}); slam("#d-z", {cap("s2", 0)} + 0.5); slam("#d-p", {cap("s2", 1)} + 0.6); draw("#d-kr-p", {cap("s2", 2)}, 0.45); pop("#d-h", {cap("s2", 2)} + 0.5);'


S3 = (kasten("m-k", "Marke 26.000", 150, 480, 780, 190, OR, 76, "wieder zu hoch") + stempel("m-s", "ZU HOCH", 300, 780, ROT, 84, -7) + hand("m-h", "kein Durchbruch", 540, 1020, 70, GELB, -3, True))


def j3(a, d):
    return f'pop("#m-k", {a}); stempeln("#m-s", {cap("s3", 1)}); pop("#m-h", {cap("s3", 1)} + 0.8);'


S4 = (lpng("w-fed", "fed", 300, 470, 480, 240, pad=0.1) + stempel("w-s", "ALLE WARTEN", 230, 800, OR, 80, -6) + hand("w-h", "ruhiger Handel", 540, 1020, 70, GELB, -3, True))


def j4(a, d):
    return f'pop("#w-fed", {a}); stempeln("#w-s", {cap("s4", 1)}); pop("#w-h", {cap("s4", 2)});'


cta_html, cta_js = cta_szene("te", TEILEN_SVG, "Schick das jemandem,<br/>der sein Geld<br/>an der Börse hat!")

S6 = (logo_karte("t-l", "thyssenkrupp", 290, 460, 500, 260, pad=0.06).replace("max-width:100%;max-height:100%", "width:100%;height:100%;object-fit:contain") + t("t-z", "−11 %", 880, 170, "glow-r") + hand("t-h", "schwacher Ausblick", 540, 1090, 70, GELB, -3, True))


def j6(a, d):
    return f'pop("#t-l", {a}); slam("#t-z", {cap("s6", 1)}); pop("#t-h", {cap("s6", 3)});'


S7 = (hand("x-t", "MDax", 540, 470, 76, GELB, -3, True) + t("x-z", "−0,86 %", 640, 150, "glow-r") + kasten("x-k", "Zweifel an KI-Investitionen", 100, 880, 880, 170, OR, 54, "") + hand("x-h", "bremst jede Erholung", 540, 1120, 62, GELB, -3, True))


def j7(a, d):
    return f'pop("#x-t", {a}); slam("#x-z", {cap("s7", 0)} + 0.4); pop("#x-k", {cap("s7", 1)}); pop("#x-h", {cap("s7", 3)});'


S8 = (lpng("f-fed", "fed", 100, 500, 320, 170, pad=0.1) + kalender("f-k", "DEZ", "9", 560, 480, 300, ROT, "Mittwoch") + stempel("f-s", "ZINSENTSCHEID", 200, 800, OR, 72, -6) + hand("f-h", "Mittwochabend", 540, 1000, 70, GELB, -3, True))


def j8(a, d):
    return f'pop("#f-fed", {a}); pop("#f-k", {cap("s8", 0)} + 0.5); stempeln("#f-s", {cap("s8", 1)}); pop("#f-h", {cap("s8", 1)} + 0.8);'


S9 = (zettel("hw-z", "Keine Anlage&shy;beratung –<br/>nur eine Erklärung", 200, 560, 680, 86, GELB, -3) + stempel("hw-s", "INFO", 640, 940, OR, 70, 12))


def j9(a, d):
    return (f'tl.fromTo("#hw-z", {{ y: -500, rotation: -20, opacity: 0 }}, {{ y: 0, rotation: -3, opacity: 1, duration: 0.5, ease: "back.out(1.4)" }}, {a});'
            f' stempeln("#hw-s", {cap("s9", 1)});')


SZENEN = [(0.0, st("s2"), S1, j1), (st("s2"), st("s3"), S2, j2), (st("s3"), st("s4"), S3, j3), (st("s4"), st("s5"), S4, j4), (st("s5"), st("s6"), cta_html, cta_js), (st("s6"), st("s7"), S6, j6),
          (st("s7"), st("s8"), S7, j7), (st("s8"), st("s9"), S8, j8), (st("s9"), DAUER, S9, j9)]
SZENEN.append(laufband_szene([("DAX 25.759 ▼ −0,16 %", ROT), ("MDAX −0,86 %", ROT), ("THYSSENKRUPP −11 %", ROT), ("EUROSTOXX 50 −0,23 %", ROT), ("FED MI 9.12.", GELB)], DAUER, top=1190, farbe=ROT))

SFX = [(0.0, "bass-schlag"), (0.3, "nv-boom-kurz"), (st("s2"), "whoosh-weich"), (cap("s2", 1) + 0.6, "kurve-runter"), (st("s3"), "whoosh-schnell"), (cap("s3", 1), "stempel"),
       (st("s4"), "whoosh-weich"), (cap("s4", 1), "stempel"), (st("s5"), "swipe"), (st("s6"), "whoosh-schnell"), (cap("s6", 1), "nv-boom-kurz"), (st("s7"), "whoosh-weich"), (cap("s7", 0) + 0.4, "kurve-runter"),
       (st("s8"), "whoosh-schnell"), (cap("s8", 1), "stempel"), (st("s9"), "swipe"), (cap("s9", 1), "stempel")]

if __name__ == "__main__":
    build(HERE, SZENEN, SFX)
