#!/usr/bin/env python3
"""FORMAT-VIRAL 15.12.2026: Zaehlerstand ablesen (Stromsteuer Haushalte 2,05 -> 0,1 ct/kWh ab 1.1.2027, Verbraucherzentrale rät Ablesung zum Stichtag, getrennte Abrechnung zwei Steuersaetze, keine Pflicht, 28-88 EUR/Jahr). Tempo 1.25."""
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
S1 = (KIT_CSS + icon_gross("i1", "🔌", 0, 430, 250, ROT, True) + t("h1", "NEUE STEUER", 730, 120, "glow-r") + hand("h-h", "auf Strom?!", 540, 940, 88, GELB, -3, True) + partikel("h-p", 540, 760, 22, (ROT, GELB, "#fff"), 560))


def j1(a, d):
    return KIT_JS + f' pop("#i1", {a}); slam("#h1", {cap("s1", 1)} - 0.3); flash({cap("s1", 1)} - 0.3, 0.4); burst("#h-p", {cap("s1", 1)} - 0.2); pop("#h-h", {cap("s1", 2)} + 0.4);'


# 2 stimmt nicht, sinkt
S2 = (stempel("a-s", "STIMMT NICHT", 190, 460, ROT, 86, -5) + icon_gross("a-i", "📉", 0, 640, 200, GRUEN, True) + kasten("a-k", "Stromsteuer sinkt", 140, 900, 800, 150, GRUEN, 62, ""))


def j2(a, d):
    return f'stempeln("#a-s", {a} + 0.3); pop("#a-i", {cap("s2", 1)}); pop("#a-k", {cap("s2", 2)} - 0.2);'


# 3 2,05 -> 0,1
B3 = 1090
S3 = (karte("b-k", 90, 440, 900, 720, "Stromsteuer in Cent pro kWh", "Haushalte") + balken("b-a", 230, B3, 230, 470, GRAU, "2,05 ct", "bis 2026", 54) + balken("b-b", 620, B3, 230, 26, GRUEN, "0,1 ct", "ab 2027", 54))


def j3(a, d):
    return f'pop("#b-k", {a}); wachs("#b-a", {a} + 0.2, 0.7); pop("#b-a-o", {a} + 0.9); wachs("#b-b", {cap("s3", 1)} + 0.2, 0.5); pop("#b-b-o", {cap("s3", 1)} + 0.6);'


# 4 Teilen
cta_html, cta_js = cta_szene("te", TEILEN_SVG, "Schick das jemandem,<br/>der jeden Monat<br/>Strom zahlt!")

# 5 Stichtag 31.12.
S5 = (kalender("k5", "DEZ", "31", 290, 450, 500, OR, "Zählerstand") + kasten("k5-k", "Verbraucherzentrale rät", 100, 990, 880, 140, GRUEN, 54, ""))


def j5(a, d):
    return f'pop("#k5-k", {cap("s5", 1)}); pop("#k5", {cap("s5", 3)} - 0.3);'


# 6 zwei Steuersaetze
S6 = vergleich("v6", "VERBRAUCH 2026", "Steuer<br/>2,05 ct", "VERBRAUCH 2027", "Steuer<br/>0,1 ct", ROT, GRUEN, 480, 380)


def j6(a, d):
    return f'pop("#v6-l", {cap("s6", 2)} - 0.6); pop("#v6-r", {cap("s6", 2)} + 0.4);'


# 7 getrennt abrechnen
S7 = (icon_gross("g-i", "🧾", 0, 430, 240, OR, True) + kasten("g-k", "getrennt abgerechnet", 140, 720, 800, 150, OR, 58, "") + hand("g-h", "dafür hilft dein Zählerstand", 540, 940, 62, GELB, -3, True))


def j7(a, d):
    return f'pop("#g-i", {a}); pop("#g-k", {cap("s7", 1)} - 0.2); pop("#g-h", {cap("s7", 3)});'


# 8 Foto vom Zaehler
S8 = (icon_gross("f-i", "📸", 0, 430, 240, GRUEN, True) + kasten("f-k", "Foto vom Zähler", 140, 720, 800, 150, GRUEN, 62, "") + hand("f-h", "am 31. Dezember", 540, 940, 76, GELB, -3, True))


def j8(a, d):
    return f'pop("#f-i", {a} + 0.4); pop("#f-h", {cap("s8", 0)} + 0.9); pop("#f-k", {cap("s8", 1)});'


# 9 keine Pflicht
S9 = (stempel("p-s", "KEINE PFLICHT", 200, 500, GELB, 80, -5) + kasten("p-k", "nur eine Empfehlung", 140, 780, 800, 150, OR, 58, "") + icon_gross("p-i", "👍", 0, 980, 170, GRUEN, True))


def j9(a, d):
    return f'stempeln("#p-s", {a} + 0.3); pop("#p-k", {cap("s9", 2)} - 0.2); pop("#p-i", {cap("s9", 2)} + 0.3);'


# 10 28-88 EUR
S10 = (t("e-z", "28–88 €", 500, 190, "glow-g") + hand("e-h", "pro Jahr", 540, 800, 80, GELB, -3, True) + kasten("e-k", "Ersparnis laut Verbraucherzentrale", 60, 940, 960, 140, GRUEN, 42, "") + kreis("e-kr", 540, 640, 450, 130, GELB, 7))


def j10(a, d):
    return f'slam("#e-z", {cap("s10", 2)} - 0.3); draw("#e-kr-p", {cap("s10", 2)} + 0.2, 0.5); pop("#e-h", {cap("s10", 3)}); pop("#e-k", {a} + 0.2);'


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
SZENEN.append(laufband_szene([("STROMSTEUER 2,05 → 0,1 CT/KWH", GRUEN), ("KEINE NEUE STEUER: SIE SINKT", GRUEN), ("ZÄHLER AM 31.12. ABLESEN", OR), ("KEINE PFLICHT, NUR EMPFEHLUNG", GELB), ("28–88 € PRO JAHR", GRUEN)], DAUER, top=1190, farbe=GRUEN))

SFX = [(0.0, "bass-schlag"), (cap("s1", 1) - 0.3, "nv-boom-kurz")] + [(st(f"s{i}"), "whoosh-weich" if i % 2 else "whoosh-schnell") for i in range(2, 12) if i != 4] + [(st("s4"), "swipe"), (st("s2") + 0.3, "stempel"), (st("s9") + 0.3, "stempel"), (cap("s10", 2) - 0.3, "nv-boom-kurz"), (cap("s11", 1), "stempel")]

if __name__ == "__main__":
    build(HERE, SZENEN, SFX)
