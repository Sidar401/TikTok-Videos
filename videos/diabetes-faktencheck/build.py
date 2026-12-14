#!/usr/bin/env python3
"""FORMAT-VIRAL Faktencheck 14.12.2026: Behauptung 1.570 EUR/Monat fuer Diabetiker ab 15.12. (kein Beleg gefunden), Bonusprogramme Krankenkassen bis 300 EUR/Jahr. Tempo 1.25."""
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
S1 = (KIT_CSS + icon_gross("i1", "🩺", 0, 420, 260, ROT, True) + t("h1", "1.570 €", 740, 190, "glow-r") + hand("h-h", "im Monat?!", 540, 990, 84, GELB, -3, True) + partikel("h-p", 540, 800, 22, (ROT, GELB, "#fff"), 560))


def j1(a, d):
    return KIT_JS + f' pop("#i1", {a}); slam("#h1", {cap("s1", 1)} - 0.6); flash({cap("s1", 1)} - 0.6, 0.4); burst("#h-p", {cap("s1", 1)} - 0.5); pop("#h-h", {cap("s1", 2)});'


# 2 400.000 Aufrufe
S2 = (icon_gross("a-i", "📱", 0, 430, 230, OR, True) + t("a-z", "400.000+", 720, 140, "glow-o") + hand("a-h", "Aufrufe", 540, 940, 80, GELB, -3, True) + stempel("a-s", "BEHAUPTUNG", 290, 1060, ROT, 70, -6))


def j2(a, d):
    return f'pop("#a-i", {a}); slam("#a-z", {cap("s2", 1)} - 0.3); pop("#a-h", {cap("s2", 1)} + 0.4); stempeln("#a-s", {cap("s2", 2)} + 0.2);'


# 3 kein Beleg
S3 = (icon_gross("b-i", "🔍", 0, 430, 240, OR, True) + kasten("b-k", "Beleg?", 240, 720, 600, 150, OR, 70, "") + stempel("b-s", "NICHT GEFUNDEN", 150, 940, ROT, 74, -5))


def j3(a, d):
    return f'pop("#b-i", {a}); pop("#b-k", {cap("s3", 1)}); stempeln("#b-s", {cap("s3", 3)} - 0.2);'


# 4 Teilen
cta_html, cta_js = cta_szene("te", TEILEN_SVG, "Schick das jemandem,<br/>der Diabetes oder<br/>Bluthochdruck hat!")

# 5 kein Gesetz
S5 = (icon_gross("g-i", "📜", 0, 430, 240, OR, True) + kasten("g-k", "Gesetz oder Ankündigung", 100, 720, 880, 150, OR, 56, "") + stempel("g-s", "NICHTS GEFUNDEN", 130, 940, ROT, 70, -5))


def j5(a, d):
    return f'pop("#g-i", {a}); pop("#g-k", {cap("s5", 1)}); stempeln("#g-s", {cap("s5", 2)} + 0.3);'


# 6 Bonusprogramme
S6 = (icon_gross("k-i", "🏥", 0, 430, 240, GRUEN, True) + kasten("k-k", "Bonusprogramme", 140, 720, 800, 150, GRUEN, 62, "") + hand("k-h", "deiner Krankenkasse", 540, 940, 72, GELB, -3, True))


def j6(a, d):
    return f'pop("#k-i", {a}); pop("#k-k", {cap("s6", 1)}); pop("#k-h", {cap("s6", 2)});'


# 7 bis 300 EUR
S7 = (t("o-z", "bis 300 €", 470, 160, "glow-g") + hand("o-h", "teils, pro Jahr", 540, 760, 76, GELB, -3, True) + kasten("o-k", "keine Monatsrente", 140, 920, 800, 150, ROT, 60, ""))


def j7(a, d):
    return f'slam("#o-z", {cap("s7", 1)} - 0.3); pop("#o-h", {cap("s7", 2)}); pop("#o-k", {a} + 0.3);'


# 8 Krankenkasse fragen
S8 = (icon_gross("m-i", "📞", 0, 430, 240, OR, True) + kasten("m-k", "Krankenkasse fragen", 140, 720, 800, 150, OR, 58, ""))


def j8(a, d):
    return f'pop("#m-i", {a}); pop("#m-k", {cap("s8", 1)});'


# 9 Hinweis
S9 = (zettel("hw-z", "Keine Anlage&shy;beratung –<br/>nur eine Erklärung", 200, 560, 680, 86, GELB, -3) + stempel("hw-s", "INFO", 640, 940, OR, 70, 12))


def j9(a, d):
    return (f'tl.fromTo("#hw-z", {{ y: -500, rotation: -20, opacity: 0 }}, {{ y: 0, rotation: -3, opacity: 1, duration: 0.5, ease: "back.out(1.4)" }}, {a});'
            f' stempeln("#hw-s", {cap("s9", 1)});')


SZENEN = [(0.0, st("s2"), S1, j1), (st("s2"), st("s3"), S2, j2), (st("s3"), st("s4"), S3, j3), (st("s4"), st("s5"), cta_html, cta_js), (st("s5"), st("s6"), S5, j5), (st("s6"), st("s7"), S6, j6),
          (st("s7"), st("s8"), S7, j7), (st("s8"), st("s9"), S8, j8), (st("s9"), DAUER, S9, j9)]
SZENEN.append(laufband_szene([("1.570 € IM MONAT? KEIN BELEG", ROT), ("KEIN GESETZ GEFUNDEN", ROT), ("BONUS BIS 300 € IM JAHR", GRUEN), ("KRANKENKASSE FRAGEN", OR)], DAUER, top=1190, farbe=ROT))

SFX = [(0.0, "bass-schlag"), (cap("s1", 1) - 0.6, "nv-boom-kurz"), (st("s2"), "whoosh-weich"), (cap("s2", 2) + 0.2, "stempel"), (st("s3"), "whoosh-schnell"), (cap("s3", 3) - 0.2, "stempel"), (st("s4"), "swipe"), (st("s5"), "whoosh-weich"),
       (cap("s5", 2) + 0.3, "stempel"), (st("s6"), "whoosh-schnell"), (st("s7"), "whoosh-weich"), (cap("s7", 1) - 0.3, "nv-boom-kurz"), (st("s8"), "whoosh-schnell"), (st("s9"), "swipe"), (cap("s9", 1), "stempel")]

if __name__ == "__main__":
    build(HERE, SZENEN, SFX)
