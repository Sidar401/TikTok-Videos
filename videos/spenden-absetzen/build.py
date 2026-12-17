#!/usr/bin/env python3
"""FORMAT-VIRAL 17.12.2026: Spenden absetzen (Sonderausgaben bis 20 % der Einkuenfte, bis 300 EUR pro Spende Kontoauszug, darueber Spendenbescheinigung, Einzelpersonen/Mitgliedsbeitraege nicht, Anlage Sonderausgaben). Tempo 1.25."""
import sys
from pathlib import Path

HERE = Path(__file__).parent
W_ = HERE.parent.parent
sys.path.insert(0, str(W_ / "scripts"))
from analyse_kit import (donut, GELB, GRAU, GRUEN, KIT_CSS, KIT_JS, OR, ROT, balken, hand, icon_gross, kalender, karte, kasten, kit_assets, kreis, laufband_szene, linie, pfeil, raster, stempel, vergleich, zettel)  # noqa: E402
from glow_short import TEILEN_SVG, build, cta_szene, partikel, t, zeiten  # noqa: E402

kit_assets(HERE, [])
cap, st, en, DAUER = zeiten(HERE)

# 1 Hook
S1 = (KIT_CSS + icon_gross("i1", "💝", 0, 430, 250, ROT, True) + t("h1", "SPENDEN", 720, 150, "glow-g") + hand("h-h", "Geld zurück vom Finanzamt!", 540, 960, 70, GELB, -3, True) + partikel("h-p", 540, 800, 22, (GRUEN, GELB, "#fff"), 560))


def j1(a, d):
    return KIT_JS + f' pop("#i1", {a}); slam("#h1", {cap("s1", 1)} - 0.3); flash({cap("s1", 1)} - 0.3, 0.4); burst("#h-p", {cap("s1", 1)} - 0.2); pop("#h-h", {cap("s1", 2)});'


# 2 Sonderausgaben
S2 = (icon_gross("a-i", "🧾", 0, 430, 240, OR, True) + kasten("a-k", "Sonderausgaben", 140, 720, 800, 150, OR, 62, "") + hand("a-h", "mindern deine Steuer", 540, 940, 74, GELB, -3, True))


def j2(a, d):
    return f'pop("#a-i", {a}); pop("#a-k", {cap("s2", 1)} - 0.2); pop("#a-h", {cap("s2", 2)});'


# 3 20 %
S3 = (donut("d3", 540, 700, 230, [(0.2, GRUEN), (0.8, GRAU)], 70) + t("d3-z", "20 %", 650, 120, "glow-g") + hand("d3-h", "deines Einkommens", 540, 1010, 72, GELB, -3, True))


def j3(a, d):
    return f'draw("#d3-0", {cap("s3", 1)} - 0.4, 0.7); draw("#d3-1", {cap("s3", 1)} + 0.2, 0.6); slam("#d3-z", {cap("s3", 1)}); pop("#d3-h", {cap("s3", 2)});'


# 4 Teilen
cta_html, cta_js = cta_szene("te", TEILEN_SVG, "Schick das jemandem,<br/>der gerade für einen<br/>guten Zweck spendet!")

# 5 300 EUR Kontoauszug
S5 = (t("e-z", "300 €", 450, 210, "glow-o") + hand("e-h", "pro Spende", 540, 740, 80, GELB, -3, True) + kasten("e-k", "Kontoauszug reicht", 140, 880, 800, 150, GRUEN, 62, ""))


def j5(a, d):
    return f'slam("#e-z", {cap("s5", 1)} - 0.4); pop("#e-h", {cap("s5", 1)} + 0.6); pop("#e-k", {cap("s5", 2)} - 0.2);'


# 6 pro Spende, nicht Summe
S6 = vergleich("v6", "GRENZE GILT", "pro<br/>Spende", "NICHT FÜR", "alle Spenden<br/>zusammen", GRUEN, ROT, 480, 380)


def j6(a, d):
    return f'pop("#v6-l", {a} + 0.2); pop("#v6-r", {cap("s6", 1)} + 0.3);'


# 7 Spendenbescheinigung
S7 = (icon_gross("b-i", "📄", 0, 430, 240, GRUEN, True) + kasten("b-k", "Spendenbescheinigung", 100, 720, 880, 150, GRUEN, 56, "") + hand("b-h", "ab 300 €", 540, 940, 76, GELB, -3, True))


def j7(a, d):
    return f'pop("#b-i", {a}); pop("#b-h", {a} + 0.3); pop("#b-k", {cap("s7", 1)});'


# 8 Einzelpersonen
S8 = (icon_gross("p-i", "🙅", 0, 430, 240, ROT, True) + kasten("p-k", "Direkt an Einzelpersonen", 80, 720, 920, 150, OR, 54, "") + stempel("p-s", "ZÄHLT NICHT", 250, 940, ROT, 84, -5))


def j8(a, d):
    return f'pop("#p-i", {a}); pop("#p-k", {cap("s8", 1)} - 0.2); stempeln("#p-s", {cap("s8", 2)} + 0.1);'


# 9 Mitgliedsbeitraege
S9 = (icon_gross("m-i", "🎟️", 0, 430, 240, OR, True) + kasten("m-k", "Mitgliedsbeiträge", 140, 720, 800, 150, OR, 62, "") + hand("m-h", "meist nicht absetzbar", 540, 940, 72, GELB, -3, True))


def j9(a, d):
    return f'pop("#m-i", {a}); pop("#m-k", {a} + 0.3); pop("#m-h", {cap("s9", 1)});'


# 10 Anlage Sonderausgaben
S10 = (icon_gross("n-i", "📝", 0, 430, 240, GRUEN, True) + kasten("n-k", "Anlage Sonderausgaben", 100, 720, 880, 150, GRUEN, 56, "") + hand("n-h", "in der Steuererklärung", 540, 940, 72, GELB, -3, True))


def j10(a, d):
    return f'pop("#n-i", {a}); pop("#n-k", {cap("s10", 0)} + 0.6); pop("#n-h", {cap("s10", 1)} + 0.4);'


# 11 Hinweis
S11 = (zettel("hw-z", "Keine Anlage&shy;beratung –<br/>nur eine Erklärung", 200, 560, 680, 86, GELB, -3) + stempel("hw-s", "INFO", 640, 940, OR, 70, 12))


def j11(a, d):
    return (f'tl.fromTo("#hw-z", {{ y: -500, rotation: -20, opacity: 0 }}, {{ y: 0, rotation: -3, opacity: 1, duration: 0.5, ease: "back.out(1.4)" }}, {a});'
            f' stempeln("#hw-s", {cap("s11", 1)});')


FOLGE = [(S1, j1), (S2, j2), (S3, j3), (cta_html, cta_js), (S5, j5), (S6, j6), (S7, j7), (S8, j8), (S9, j9), (S10, j10), (S11, j11)]
SZENEN = []
for i, (h, j) in enumerate(FOLGE):
    a0 = 0.0 if i == 0 else st(f"s{i + 1}")
    a1 = DAUER if i == len(FOLGE) - 1 else st(f"s{i + 2}")
    SZENEN.append((a0, a1, h, j))
SZENEN.append(laufband_szene([("SPENDEN ABSETZEN: BIS 20 % DES EINKOMMENS", GRUEN), ("BIS 300 €: KONTOAUSZUG REICHT", OR), ("AB 300 €: SPENDENBESCHEINIGUNG", GRUEN), ("EINZELPERSONEN: ZÄHLT NICHT", ROT), ("ANLAGE SONDERAUSGABEN", GELB)], DAUER, top=1190, farbe=GRUEN))

SFX = [(0.0, "bass-schlag"), (cap("s1", 1) - 0.3, "nv-boom-kurz")] + [(st(f"s{i}"), "whoosh-weich" if i % 2 else "whoosh-schnell") for i in range(2, 12) if i != 4] + [(st("s4"), "swipe"), (cap("s8", 2) + 0.1, "stempel"), (cap("s5", 1) - 0.4, "nv-boom-kurz"), (cap("s3", 1), "nv-boom-kurz"), (cap("s11", 1), "stempel")]

if __name__ == "__main__":
    build(HERE, SZENEN, SFX)
