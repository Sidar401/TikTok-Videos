#!/usr/bin/env python3
"""FORMAT-VIRAL Faktencheck: Bargeld einzahlen (Herkunftsnachweis ab 10.000 EUR, keine neuen Regeln). So 13.12.2026, Tempo 1.25, Laufband ganze Laenge."""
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
S1 = (KIT_CSS + icon_gross("i1", "🏧", 0, 420, 300, OR, True) + t("h1", "BARGELD", 780, 150, "glow-o") + hand("h-h", "wird geprüft?!", 540, 1010, 90, GELB, -3, True) + partikel("h-p", 540, 650, 22, (OR, GELB, "#fff"), 560))


def j1(a, d):
    return KIT_JS + f' pop("#i1", {a}); slam("#h1", {a} + 0.2); flash({a} + 0.2, 0.4); burst("#h-p", {a} + 0.3); pop("#h-h", {cap("s1", 2)});'


# 2 1,5 Mio Aufrufe
S2 = (icon_gross("a-i", "📱", 0, 430, 230, OR, True) + t("a-z", "1,5 Mio.", 700, 190, "glow-o") + hand("a-h", "Aufrufe auf TikTok", 540, 960, 74, GELB, -3, True) + stempel("a-s", "BEHAUPTUNG", 290, 1060, ROT, 70, -6))


def j2(a, d):
    return f'pop("#a-i", {a}); slam("#a-z", {cap("s2", 1)} - 0.3); pop("#a-h", {cap("s2", 1)} + 0.4); stempeln("#a-s", {cap("s2", 2)} + 0.2);'


# 3 Keine neuen Regeln
S3 = (stempel("f-s", "FAKTENCHECK", 170, 470, GELB, 78, -5) + kasten("f-k", "Keine neuen Regeln", 100, 720, 880, 190, GRUEN, 70, "") + icon_gross("f-i", "✅", 0, 960, 170, GRUEN, True))


def j3(a, d):
    return f'stempeln("#f-s", {a} + 0.15); pop("#f-k", {cap("s3", 1)} - 0.5); pop("#f-i", {cap("s3", 1)} + 0.5);'


# 4 Teilen
cta_html, cta_js = cta_szene("te", TEILEN_SVG, "Schick das jemandem,<br/>der Bargeld zu Hause<br/>aufbewahrt!")

# 5 ab 10.000 EUR
S5 = (icon_gross("e-i", "💶", 0, 430, 220, GRUEN, True) + kasten("e-k", "Herkunftsnachweis", 140, 690, 800, 150, OR, 62, "") + t("e-z", "ab 10.000 €", 900, 150, "glow-g") + kreis("e-kr", 540, 975, 470, 110, GELB, 7))


def j5(a, d):
    return f'pop("#e-i", {a}); pop("#e-k", {cap("s5", 1)}); slam("#e-z", {cap("s5", 3)} - 0.3); draw("#e-kr-p", {cap("s5", 3)} + 0.2, 0.5);'


# 6 seit 2021
S6 = (kalender("j-k", "SEIT", "2021", 290, 460, 500, GELB, "") + hand("j-h", "auf dein eigenes Konto", 540, 1010, 66, GELB, -3, True))


def j6(a, d):
    return f'pop("#j-k", {a}); pop("#j-h", {cap("s6", 1)});'


# 7 Aufteilen
S7 = (icon_gross("t-i", "✂️", 0, 430, 240, ROT, True) + kasten("t-k", "Summe aufteilen", 140, 720, 800, 150, GELB, 62, "") + stempel("t-s", "VERDÄCHTIG", 250, 940, ROT, 90, -6))


def j7(a, d):
    return f'pop("#t-i", {a}); pop("#t-k", {cap("s7", 0)} + 0.3); stempeln("#t-s", {cap("s7", 2)} + 0.1);'


# 8 Meldung
S8 = (vergleich("v8", "MELDUNG GEHT AN", "Geldwäsche&shy;stelle", "NICHT AN", "Finanzamt", GRUEN, ROT, 480, 380) + stempel("v8-s", "NUR BEI VERDACHT", 130, 960, GELB, 66, -4))


def j8(a, d):
    return f'stempeln("#v8-s", {cap("s8", 1)}); pop("#v8-l", {cap("s8", 3)} - 0.3); pop("#v8-r", {cap("s8", 4)} - 0.2);'


# 9 EU 2027 nur Firmen
S9 = (kalender("u-k", "AB", "2027", 290, 450, 500, GRUEN, "EU-Grenze 10.000 €") + kasten("u-ka", "nur für Firmen", 150, 960, 780, 150, OR, 62, ""))


def j9(a, d):
    return f'pop("#u-k", {a}); pop("#u-ka", {cap("s9", 3)} - 0.2);'


# 10 Hinweis
S10 = (zettel("hw-z", "Keine Anlage&shy;beratung –<br/>nur eine Erklärung", 200, 560, 680, 86, GELB, -3) + stempel("hw-s", "INFO", 640, 940, OR, 70, 12))


def j10(a, d):
    return (f'tl.fromTo("#hw-z", {{ y: -500, rotation: -20, opacity: 0 }}, {{ y: 0, rotation: -3, opacity: 1, duration: 0.5, ease: "back.out(1.4)" }}, {a});'
            f' stempeln("#hw-s", {cap("s10", 1)});')


SZENEN = [(0.0, st("s2"), S1, j1), (st("s2"), st("s3"), S2, j2), (st("s3"), st("s4"), S3, j3), (st("s4"), st("s5"), cta_html, cta_js), (st("s5"), st("s6"), S5, j5), (st("s6"), st("s7"), S6, j6),
          (st("s7"), st("s8"), S7, j7), (st("s8"), st("s9"), S8, j8), (st("s9"), st("s10"), S9, j9), (st("s10"), DAUER, S10, j10)]
SZENEN.append(laufband_szene([("BARGELD EINZAHLEN: FAKTENCHECK", OR), ("NACHWEIS AB 10.000 €", GRUEN), ("SEIT 2021", GELB), ("MELDUNG AN GELDWÄSCHESTELLE", GRUEN), ("EU-GRENZE ERST 2027, NUR FIRMEN", OR)], DAUER, top=1190, farbe=OR))

SFX = [(0.0, "bass-schlag"), (0.2, "nv-boom-kurz"), (st("s2"), "whoosh-weich"), (cap("s2", 1), "nv-boom-kurz"), (cap("s2", 2) + 0.2, "stempel"), (st("s3"), "whoosh-schnell"), (st("s3") + 0.15, "stempel"), (st("s4"), "swipe"), (st("s5"), "whoosh-weich"),
       (cap("s5", 3), "nv-boom-kurz"), (st("s6"), "whoosh-schnell"), (st("s7"), "whoosh-weich"), (cap("s7", 2) + 0.1, "stempel"), (st("s8"), "whoosh-schnell"), (cap("s8", 1), "stempel"), (st("s9"), "whoosh-weich"), (st("s10"), "swipe"), (cap("s10", 1), "stempel")]

if __name__ == "__main__":
    build(HERE, SZENEN, SFX)
