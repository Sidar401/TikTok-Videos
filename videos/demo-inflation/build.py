#!/usr/bin/env python3
"""DEMO (nicht posten): Inflation Nov 2026 (2,6 %; Sep 3,3, Okt 2,8; Energie +9,6 %; Kern 2,2 %; Tankrabatt endet Ende Dez.; Bundesbank erwartet Anstieg)"""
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
S1 = (KIT_CSS + icon_gross("i1", "📉", 0, 420, 300, GRUEN, True) + t("h1", "INFLATION", 800, 140, "glow-g") + hand("h-h", "sinkt … aber?", 540, 1010, 90, GELB, -3, True) + partikel("h-p", 540, 650, 22, (GRUEN, GELB, "#fff"), 560))


def j1(a, d):
    return KIT_JS + f' pop("#i1", {a}); slam("#h1", {a} + 0.2); flash({a} + 0.2, 0.4); burst("#h-p", {a} + 0.3); pop("#h-h", {cap("s1", 2)});'


# 2 2,6 %
S2 = (hand("a-h", "November 2026", 540, 520, 76, GELB, -3, True) + t("a-z", "2,6 %", 640, 270, "glow-o") + kreis("a-kr", 540, 800, 440, 190, GELB, 7))


def j2(a, d):
    return f'pop("#a-h", {a}); slam("#a-z", {cap("s2", 1)} - 0.3); draw("#a-kr-p", {cap("s2", 1)} + 0.3, 0.5);'


# 3 Linie 3,3 -> 2,8 -> 2,6
S3 = (karte("l-k", 70, 440, 940, 720, "Inflation in Deutschland", "Vorjahresvergleich") + linie("lk", [0.92, 0.42, 0.22], 170, 640, 740, 380, GRUEN, True, [(0, "Sep 3,3 %"), (1, "Okt 2,8 %"), (2, "Nov 2,6 %")]))


def j3(a, d):
    return f'pop("#l-k", {a}); draw("#lk-p", {a} + 0.2, 2.8); pop("#lk-w0", {a} + 0.4); pop("#lk-w1", {cap("s3", 1)} - 0.2); pop("#lk-w2", {cap("s3", 1)} + 1.3); tl.fromTo("#lk-f", {{ opacity: 0 }}, {{ opacity: 0.14, duration: 0.5 }}, {a} + 3);'


# 4 100 -> 102,60
S4 = (vergleich("v4", "VOR 1 JAHR", "100 €", "HEUTE", "102,60 €", GRAU, ROT, 480, 340) + pfeil("v4-pf", 500, 900, 580, 900, 0.0, GELB, 9) + hand("v4-h", "gleicher Einkauf", 540, 960, 70, GELB, -3, True) + stempel("v4-s", "+2,60 €", 380, 1060, ROT, 70, -6))


def j4(a, d):
    return f'pop("#v4-l", {a}); pop("#v4-h", {cap("s4", 1)}); pop("#v4-r", {cap("s4", 3)} - 0.3); stempeln("#v4-s", {cap("s4", 3)} + 0.5);'


# 5 Teilen
cta_html, cta_js = cta_szene("te", TEILEN_SVG, "Schick das jemandem,<br/>der sagt: früher war<br/>alles billiger!")

# 6 Energie +9,6 %
S6 = (icon_gross("e-i", "🔥", 0, 430, 240, ROT, True) + t("e-z", "+9,6 %", 700, 200, "glow-r") + hand("e-h", "Energie", 540, 1000, 80, GELB, -3, True) + kreis("e-kr", 540, 840, 420, 150, GELB, 7))


def j6(a, d):
    return f'pop("#e-i", {a}); pop("#e-h", {cap("s6", 1)}); slam("#e-z", {cap("s6", 2)} - 0.3); draw("#e-kr-p", {cap("s6", 2)} + 0.2, 0.5);'


# 7 Gesamt 2,6 vs Kern 2,2
B7 = 1090
S7 = (karte("k-k", 90, 440, 900, 720, "Inflationsrate", "November") + balken("k-a", 230, B7, 230, 390, OR, "2,6 %", "alles", 56) + balken("k-b", 620, B7, 230, 330, GRUEN, "2,2 %", "ohne Energie & Essen", 56))


def j7(a, d):
    return f'pop("#k-k", {a}); wachs("#k-a", {a} + 0.2, 0.6); pop("#k-a-o", {a} + 0.7); wachs("#k-b", {cap("s7", 1)} - 0.3, 0.6); pop("#k-b-o", {cap("s7", 1)} + 0.4);'


# 8 Öl + Tankrabatt
S8 = (icon_gross("o-i", "🛢️", 90, 450, 230, GRAU) + icon_gross("o-i2", "⛽", 590, 450, 230, GRUEN) + kasten("o-k", "Öl billiger", 80, 800, 420, 150, GRAU, 50, "") + kasten("o-k2", "Tankrabatt", 580, 800, 420, 150, GRUEN, 50, "")
      + pfeil("o-pf", 540, 1010, 540, 1130, 0.0, GRUEN, 9))


def j8(a, d):
    return f'pop("#o-i", {a}); pop("#o-k", {a} + 0.3); pop("#o-i2", {cap("s8", 1)}); pop("#o-k2", {cap("s8", 1)} + 0.3); draw("#o-pf-p", {cap("s8", 1)} + 0.8, 0.4); pop("#o-pf-k", {cap("s8", 1)} + 1.1);'


# 9 Ende Dezember
S9 = (kalender("d-k", "DEZ", "31", 290, 450, 500, ROT, "Ende Tankrabatt") + stempel("d-s", "ENDE", 340, 1020, ROT, 100, -8))


def j9(a, d):
    return f'pop("#d-k", {a}); stempeln("#d-s", {cap("s9", 1)} + 0.5);'


# 10 Anstieg erwartet
S10 = (karte("u-k", 70, 440, 940, 700, "Erwartung der Bundesbank", "zum Jahreswechsel") + linie("ul", [0.1, 0.15, 0.2, 0.28, 0.9], 170, 640, 740, 380, ROT, True, []) + stempel("u-s", "KRÄFTIGER ANSTIEG", 130, 1040, ROT, 56, -4))


def j10(a, d):
    return f'pop("#u-k", {a}); draw("#ul-p", {a} + 0.2, 2.4); tl.fromTo("#ul-f", {{ opacity: 0 }}, {{ opacity: 0.14, duration: 0.5 }}, {a} + 2.2); stempeln("#u-s", {cap("s10", 2)} + 0.2);'


# 11 Hinweis
S11 = (zettel("hw-z", "Keine Anlage&shy;beratung –<br/>nur eine Erklärung", 200, 560, 680, 86, GELB, -3) + stempel("hw-s", "INFO", 640, 940, OR, 70, 12))


def j11(a, d):
    return (f'tl.fromTo("#hw-z", {{ y: -500, rotation: -20, opacity: 0 }}, {{ y: 0, rotation: -3, opacity: 1, duration: 0.5, ease: "back.out(1.4)" }}, {a});'
            f' stempeln("#hw-s", {cap("s11", 1)});')


SZENEN = [(0.0, st("s2"), S1, j1), (st("s2"), st("s3"), S2, j2), (st("s3"), st("s4"), S3, j3), (st("s4"), st("s5"), S4, j4), (st("s5"), st("s6"), cta_html, cta_js), (st("s6"), st("s7"), S6, j6),
          (st("s7"), st("s8"), S7, j7), (st("s8"), st("s9"), S8, j8), (st("s9"), st("s10"), S9, j9), (st("s10"), st("s11"), S10, j10), (st("s11"), DAUER, S11, j11)]
SZENEN.append(laufband_szene([("INFLATION NOV. 2,6 %", OR), ("SEP 3,3 → OKT 2,8 → NOV 2,6 %", GRUEN), ("ENERGIE +9,6 %", ROT), ("OHNE ENERGIE & ESSEN 2,2 %", GRUEN), ("TANKRABATT ENDET 31.12.", ROT)], DAUER, top=1190, farbe=OR))

SFX = [(0.0, "bass-schlag"), (0.2, "nv-boom-kurz"), (st("s2"), "whoosh-weich"), (cap("s2", 1), "nv-boom-kurz"), (st("s3"), "whoosh-schnell"), (st("s4"), "whoosh-weich"), (cap("s4", 3) + 0.5, "stempel"), (st("s5"), "swipe"), (st("s6"), "whoosh-weich"),
       (cap("s6", 2), "nv-boom-kurz"), (st("s7"), "whoosh-schnell"), (st("s8"), "whoosh-weich"), (st("s9"), "whoosh-schnell"), (cap("s9", 1) + 0.5, "stempel"), (st("s10"), "whoosh-weich"), (cap("s10", 2) + 0.2, "stempel"), (st("s11"), "swipe"), (cap("s11", 1), "stempel")]

if __name__ == "__main__":
    build(HERE, SZENEN, SFX)
