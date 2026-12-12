#!/usr/bin/env python3
"""FORMAT-VIRAL: Stromsteuer 2027: Haushalte 2,05 → 0,1 ct/kWh (nur 2027), ≈ 2,32 ct brutto, 28–88 €/Jahr (Verbraucherzentrale). Mittags-Video So 13.12., Tempo 1.25, Laufband ganze Länge."""
import sys
from pathlib import Path

HERE = Path(__file__).parent
W_ = HERE.parent.parent
sys.path.insert(0, str(W_ / "scripts"))
from analyse_kit import (GELB, GRAU, GRUEN, KIT_CSS, KIT_JS, OR, ROT, balken, hand, kalender, karte, kasten, kit_assets, kreis, laufband_szene, pfeil, stempel, zettel)  # noqa: E402
from glow_short import TEILEN_SVG, build, cta_szene, partikel, t, zeiten  # noqa: E402

kit_assets(HERE, [])
cap, st, en, DAUER = zeiten(HERE)

# 1 Hook
S1 = (KIT_CSS + t("h1", "STROMSTEUER", 600, 124, "glow-g") + hand("h-h", "sinkt 2027!", 540, 840, 90, GELB, -3, True) + partikel("h-p", 540, 700, 22, (GRUEN, GELB, "#fff"), 560))


def j1(a, d):
    return KIT_JS + f' slam("#h1", {a} + 0.25); flash({a} + 0.25, 0.4); burst("#h-p", {a} + 0.35); pop("#h-h", {cap("s1", 2)});'


# 2 Balken 2,05 -> 0,1
B2 = 1130
S2 = (karte("r-k", 90, 440, 900, 780, "Stromsteuer in Cent pro kWh", "Haushalte") + balken("r-a", 230, B2, 230, 470, GRAU, "2,05 ct", "heute", 54) + balken("r-b", 620, B2, 230, 26, GRUEN, "0,1 ct", "2027", 54)
      + pfeil("r-pf", 420, 700, 640, 960, 0.3, GELB, 8))


def j2(a, d):
    return f'pop("#r-k", {a}); wachs("#r-a", {a} + 0.3, 0.8); pop("#r-a-o", {a} + 1.0); wachs("#r-b", {cap("s2", 1)} + 0.3, 0.5); pop("#r-b-o", {cap("s2", 1)} + 0.6); draw("#r-pf-p", {cap("s2", 1)} + 0.8, 0.45); pop("#r-pf-k", {cap("s2", 1)} + 1.2);'


# 3 -2,3 ct
S3 = (t("m-z", "−2,3 ct", 560, 170, "glow-g") + hand("m-h", "pro Kilowattstunde", 540, 840, 80, GELB, -3, True) + hand("m-h2", "mit Mehrwertsteuer", 540, 960, 56, GELB, -2, True))


def j3(a, d):
    return f'pop("#m-h2", {cap("s3", 0)} + 0.5); slam("#m-z", {cap("s3", 1)} - 0.2); pop("#m-h", {cap("s3", 2)});'


# 4 Teilen
cta_html, cta_js = cta_szene("te", TEILEN_SVG, "Schick das jemandem,<br/>der jeden Monat<br/>Strom zahlt!")

# 5 28-88 EUR
S5 = (t("e-z", "28–88 €", 560, 190, "glow-g") + hand("e-h", "pro Jahr", 540, 860, 84, GELB, -3, True) + kreis("e-kr", 540, 700, 450, 110, GELB, 7))


def j5(a, d):
    return f'slam("#e-z", {cap("s5", 2)} - 0.3); draw("#e-kr-p", {cap("s5", 2)} + 0.2, 0.5); pop("#e-h", {cap("s5", 2)} + 0.6);'


# 6 Single
S6 = (kasten("s-k", "Single-Haushalt", 150, 480, 780, 170, OR, 62, "") + t("s-z", "30–40 €", 780, 150, "glow-g") + hand("s-h", "pro Jahr", 540, 1030, 70, GELB, -3, True))


def j6(a, d):
    return f'pop("#s-k", {a}); slam("#s-z", {cap("s6", 1)} - 0.2); pop("#s-h", {cap("s6", 1)} + 0.6);'


# 7 Anbieter
S7 = (kasten("a-k", "Dein Anbieter", 150, 480, 780, 170, OR, 62, "") + hand("a-h", "muss alles weitergeben", 540, 780, 68, GELB, -3, True) + pfeil("a-pf", 540, 880, 540, 1060, 0.0, GRUEN, 9))


def j7(a, d):
    return f'pop("#a-k", {a}); pop("#a-h", {cap("s7", 1)}); draw("#a-pf-p", {cap("s7", 2)}, 0.45); pop("#a-pf-k", {cap("s7", 2)} + 0.4);'


# 8 Festpreis
S8 = (stempel("f-s", "ACHTUNG", 260, 470, ROT, 90, -6) + kasten("f-k", "Festpreis ohne Steuerklausel", 80, 700, 920, 180, ROT, 50, "") + hand("f-h", "kommt evtl. nichts an", 540, 1000, 66, GELB, -3, True))


def j8(a, d):
    return f'stempeln("#f-s", {a} + 0.2); pop("#f-k", {cap("s8", 1)} - 0.4); pop("#f-h", {cap("s8", 2)});'


# 9 nur 2027
S9 = (kalender("j-k", "JAN–DEZ", "2027", 290, 480, 500, GRUEN, "vorerst befristet") + hand("j-h", "danach offen", 540, 1060, 70, GELB, -3, True))


def j9(a, d):
    return f'pop("#j-k", {a}); pop("#j-h", {cap("s9", 1)} + 0.3);'


# 10 Hinweis
S10 = (zettel("hw-z", "Keine Anlage&shy;beratung –<br/>nur eine Erklärung", 200, 560, 680, 86, GELB, -3) + stempel("hw-s", "INFO", 640, 940, OR, 70, 12))


def j10(a, d):
    return (f'tl.fromTo("#hw-z", {{ y: -500, rotation: -20, opacity: 0 }}, {{ y: 0, rotation: -3, opacity: 1, duration: 0.5, ease: "back.out(1.4)" }}, {a});'
            f' stempeln("#hw-s", {cap("s10", 1)});')


SZENEN = [(0.0, st("s2"), S1, j1), (st("s2"), st("s3"), S2, j2), (st("s3"), st("s4"), S3, j3), (st("s4"), st("s5"), cta_html, cta_js), (st("s5"), st("s6"), S5, j5), (st("s6"), st("s7"), S6, j6),
          (st("s7"), st("s8"), S7, j7), (st("s8"), st("s9"), S8, j8), (st("s9"), st("s10"), S9, j9), (st("s10"), DAUER, S10, j10)]
SZENEN.append(laufband_szene([("STROMSTEUER 2,05 → 0,1 CT/KWH", GRUEN), ("−2,3 CT/KWH MIT MWST", GRUEN), ("28–88 € PRO JAHR", GRUEN), ("NUR 2027", GELB), ("ANBIETER MUSS WEITERGEBEN", OR)], DAUER, top=1190, farbe=GRUEN))

SFX = [(0.0, "bass-schlag"), (0.25, "nv-boom-kurz"), (st("s2"), "whoosh-weich"), (cap("s2", 1) + 0.3, "kurve-runter"), (st("s3"), "whoosh-schnell"), (cap("s3", 1), "nv-boom-kurz"), (st("s4"), "swipe"), (st("s5"), "whoosh-weich"),
       (cap("s5", 2), "nv-boom-kurz"), (st("s6"), "whoosh-schnell"), (st("s7"), "whoosh-weich"), (st("s8"), "whoosh-schnell"), (st("s8") + 0.2, "stempel"), (st("s9"), "whoosh-weich"), (st("s10"), "swipe"), (cap("s10", 1), "stempel")]

if __name__ == "__main__":
    build(HERE, SZENEN, SFX)
