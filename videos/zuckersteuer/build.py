#!/usr/bin/env python3
"""FORMAT-VIRAL: Zuckergetränkesteuer (Bundestag 27.11.2026, Start 1.1.2028, 25/30/35 Cent/Liter, ~1,1 Mrd. € 2028). Mittags-Video Di 08.12., Laufband ganze Länge."""
import sys
from pathlib import Path

HERE = Path(__file__).parent
W_ = HERE.parent.parent
sys.path.insert(0, str(W_ / "scripts"))
from analyse_kit import (GELB, GRAU, GRUEN, KIT_CSS, KIT_JS, OR, ROT, hand, kalender, kasten, kit_assets, kreis, laufband_szene, pfeil, stempel, zettel)  # noqa: E402
from glow_short import TEILEN_SVG, build, cta_szene, partikel, t, zeiten  # noqa: E402

kit_assets(HERE, [])
cap, st, en, DAUER = zeiten(HERE)

# 1 Hook
S1 = (KIT_CSS + t("h1", "COLA TEURER", 600, 130, "glow-r") + hand("h-h", "Zuckersteuer kommt!", 540, 840, 84, GELB, -3, True) + partikel("h-p", 540, 700, 24, (ROT, GELB, "#fff"), 560))


def j1(a, d):
    return KIT_JS + f' slam("#h1", {a} + 0.25); flash({a} + 0.25, 0.4); burst("#h-p", {a} + 0.35); pop("#h-h", {cap("s1", 1)});'


# 2 beschlossen
S2 = (kalender("b-k", "NOV", "27", 340, 470, 400, ROT, "Freitag") + stempel("b-s", "BESCHLOSSEN", 220, 920, OR, 84, -7) + hand("b-h", "Bundestag", 540, 1100, 76, GELB, -3, True))


def j2(a, d):
    return f'pop("#b-k", {a}); stempeln("#b-s", {cap("s2", 2)}); pop("#b-h", {cap("s2", 2)} + 0.6);'


# 3 Start 2028
S3 = (kalender("s-k", "JAN", "1", 340, 470, 400, GRUEN, "2028") + hand("s-h", "ein halbes Jahr später", 540, 960, 72, GELB, -3, True) + hand("s-h2", "als geplant (Juli 2027)", 540, 1070, 60, GRAU, -2, True))


def j3(a, d):
    return f'pop("#s-k", {a}); pop("#s-h", {cap("s3", 2)}); pop("#s-h2", {cap("s3", 3)});'


# 4 Teilen
cta_html, cta_js = cta_szene("te", TEILEN_SVG, "Schick das jemandem,<br/>der jeden Tag<br/>Cola trinkt!")

# 5+6 Stufen
S56 = (hand("t-h", "Mehr Zucker = mehr Steuer", 540, 440, 66, GELB, -3, True)
       + kasten("t-a", "ab 5 g Zucker", 100, 540, 880, 150, OR, 54, "25 Cent pro Liter") + kasten("t-b", "ab 7 g Zucker", 100, 760, 880, 150, OR, 54, "30 Cent pro Liter")
       + kasten("t-c", "ab 9 g Zucker", 100, 980, 880, 150, ROT, 54, "35 Cent pro Liter") + hand("t-u", "pro 100 ml", 540, 1160, 50, GRAU, -2, True))


def j56(a, d):
    return (f'pop("#t-h", {a}); pop("#t-a", {cap("s6", 1)}); pop("#t-b", {cap("s6", 3)}); pop("#t-c", {cap("s6", 4)}); pop("#t-u", {cap("s6", 1)} + 0.3);')


# 7 Cola 1,5 l
S7 = (kasten("c-k", "1,5-Liter-Cola", 150, 470, 780, 170, OR, 62, "oberste Stufe") + t("c-z", "+ 53 Cent", 880, 150, "glow-r") + hand("c-h", "wenn der Hersteller alles weitergibt", 540, 1060, 54, GELB, -3, True))


def j7(a, d):
    return f'pop("#c-k", {a}); slam("#c-z", {cap("s7", 3)}); pop("#c-h", {cap("s7", 4)});'


# 8 Ausnahmen
S8 = (kasten("a-k", "Ausgenommen", 150, 470, 780, 170, GRUEN, 66, "") + hand("a-1", "✓ Zero &amp; Light", 540, 760, 70, GRUEN, -3, True) + hand("a-2", "✓ reine Säfte", 540, 900, 70, GRUEN, -2, True) + hand("a-3", "✓ Milchgetränke", 540, 1040, 70, GRUEN, -3, True))


def j8(a, d):
    return f'pop("#a-k", {a}); pop("#a-1", {cap("s8", 0)} + 0.5); pop("#a-2", {cap("s8", 1)} + 0.4); pop("#a-3", {cap("s8", 2)});'


# 9 Einnahmen
S9 = (t("e-z", "1,1 Mrd. €", 560, 120, "glow-o") + hand("e-h", "Einnahmen 2028", 540, 790, 84, GELB, -3, True) + kreis("e-kr", 540, 640, 440, 100, GELB, 7))


def j9(a, d):
    return f'slam("#e-z", {cap("s9", 1)} - 0.2); draw("#e-kr-p", {cap("s9", 1)} + 0.4, 0.5); pop("#e-h", {cap("s9", 1)} + 0.8);'


# 10 Hinweis
S10 = (zettel("hw-z", "Keine Anlage&shy;beratung –<br/>nur eine Erklärung", 200, 560, 680, 86, GELB, -3) + stempel("hw-s", "INFO", 640, 940, OR, 70, 12))


def j10(a, d):
    return (f'tl.fromTo("#hw-z", {{ y: -500, rotation: -20, opacity: 0 }}, {{ y: 0, rotation: -3, opacity: 1, duration: 0.5, ease: "back.out(1.4)" }}, {a});'
            f' stempeln("#hw-s", {cap("s10", 1)});')


SZENEN = [(0.0, st("s2"), S1, j1), (st("s2"), st("s3"), S2, j2), (st("s3"), st("s4"), S3, j3), (st("s4"), st("s5"), cta_html, cta_js), (st("s5"), st("s7"), S56, j56),
          (st("s7"), st("s8"), S7, j7), (st("s8"), st("s9"), S8, j8), (st("s9"), st("s10"), S9, j9), (st("s10"), DAUER, S10, j10)]
SZENEN.append(laufband_szene([("ZUCKERSTEUER AB 1.1.2028", ROT), ("25–35 CENT PRO LITER", ROT), ("ZERO &amp; LIGHT AUSGENOMMEN", GRUEN), ("≈ 1,1 MRD. € EINNAHMEN", GELB), ("BUNDESTAG 27.11.", OR)], DAUER, top=1190, farbe=ROT))

SFX = [(0.0, "bass-schlag"), (0.25, "nv-boom-kurz"), (st("s2"), "whoosh-weich"), (cap("s2", 2), "stempel"), (st("s3"), "whoosh-schnell"), (st("s4"), "swipe"), (st("s5"), "whoosh-weich"),
       (cap("s6", 1), "zaehler"), (cap("s6", 3), "zaehler"), (cap("s6", 4), "nv-boom-kurz"), (st("s7"), "whoosh-schnell"), (cap("s7", 3), "nv-boom-kurz"), (st("s8"), "whoosh-weich"),
       (st("s9"), "whoosh-schnell"), (cap("s9", 1), "nv-boom-kurz"), (st("s10"), "swipe"), (cap("s10", 1), "stempel")]

if __name__ == "__main__":
    build(HERE, SZENEN, SFX)
