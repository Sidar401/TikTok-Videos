#!/usr/bin/env python3
"""FORMAT-VIRAL Faktencheck 16.12.2026: Neurentner 2027 84,5 % ist Besteuerungsanteil, kein Steuersatz; Rentenfreibetrag fester Eurobetrag; 2026 84 %. Tempo 1.25."""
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
S1 = (KIT_CSS + icon_gross("i1", "👴", 0, 430, 240, OR, True) + t("h1", "84,5 %", 700, 210, "glow-r") + hand("h-h", "ans Finanzamt?!", 540, 1000, 80, GELB, -3, True) + partikel("h-p", 540, 800, 22, (ROT, GELB, "#fff"), 560))


def j1(a, d):
    return KIT_JS + f' pop("#i1", {a}); slam("#h1", {cap("s1", 2)} - 0.3); flash({cap("s1", 2)} - 0.3, 0.4); burst("#h-p", {cap("s1", 2)} - 0.2); pop("#h-h", {cap("s1", 3)});'


# 2 Angst
S2 = (icon_gross("a-i", "😟", 0, 430, 240, GELB, True) + kasten("a-k", "Schlagzeilen", 140, 720, 800, 150, OR, 62, "") + hand("a-h", "machen Rentnern Angst", 540, 940, 70, GELB, -3, True))


def j2(a, d):
    return f'pop("#a-i", {a}); pop("#a-k", {a} + 0.4); pop("#a-h", {cap("s2", 1)} + 0.3);'


# 3 stimmt so nicht
S3 = (stempel("b-s", "STIMMT SO NICHT", 120, 520, ROT, 80, -5) + kasten("b-k", "Missverständnis", 140, 800, 800, 150, GELB, 62, ""))


def j3(a, d):
    return f'stempeln("#b-s", {a} + 0.2); pop("#b-k", {cap("s3", 1)} - 0.2);'


# 4 Teilen
cta_html, cta_js = cta_szene("te", TEILEN_SVG, "Schick das jemandem,<br/>der bald in<br/>Rente geht!")

# 5 Besteuerungsanteil
S5 = (donut("d5", 540, 700, 230, [(0.845, OR), (0.155, GRUEN)], 70) + t("d5-z", "84,5 %", 655, 80, "glow-o") + kasten("d5-k", "Teil der Rente: steuerpflichtig", 60, 960, 960, 130, OR, 44, "") + hand("d5-h", "kein Steuersatz!", 540, 1100, 56, GELB, -3, True))


def j5(a, d):
    return f'draw("#d5-0", {cap("s5", 1)} - 0.4, 0.9); draw("#d5-1", {cap("s5", 1)} + 0.5, 0.4); slam("#d5-z", {cap("s5", 1)}); pop("#d5-k", {cap("s5", 3)} - 0.4); pop("#d5-h", {cap("s5", 3)} + 0.8);'


# 6 Gesamteinkommen
S6 = (icon_gross("g-i", "💼", 0, 430, 240, OR, True) + kasten("g-k", "Gesamtes Einkommen", 140, 720, 800, 150, OR, 60, "") + hand("g-h", "entscheidet über die Steuer", 540, 940, 64, GELB, -3, True))


def j6(a, d):
    return f'pop("#g-i", {a}); pop("#g-k", {cap("s6", 1)} - 0.3); pop("#g-h", {cap("s6", 2)});'


# 7 Grundfreibetrag
S7 = (icon_gross("f-i", "🛡️", 0, 430, 240, GRUEN, True) + kasten("f-k", "Grundfreibetrag", 140, 720, 800, 150, GRUEN, 62, "") + hand("f-h", "darunter keine Steuer", 540, 940, 72, GELB, -3, True))


def j7(a, d):
    return f'pop("#f-i", {a}); pop("#f-k", {cap("s7", 1)} - 0.2); pop("#f-h", {cap("s7", 2)});'


# 8 2026 vs 2027
S8 = vergleich("v8", "RENTENSTART 2026", "84 %", "RENTENSTART 2027", "84,5 %", GRAU, OR, 480, 380)


def j8(a, d):
    return f'pop("#v8-r", {cap("s8", 1)} - 0.4); pop("#v8-l", {cap("s8", 2)} - 0.2);'


# 9 fester Eurobetrag
S9 = (icon_gross("e-i", "🔒", 0, 430, 240, OR, True) + kasten("e-k", "Freibetrag: fester Euro-Betrag", 80, 720, 920, 150, OR, 52, "") + stempel("e-s", "ERHÖHUNGEN VOLL BESTEUERT", 60, 940, ROT, 50, -4))


def j9(a, d):
    return f'pop("#e-i", {a}); pop("#e-k", {cap("s9", 1)} - 0.2); stempeln("#e-s", {cap("s9", 3)} - 0.3);'


# 10 Hinweis
S10 = (zettel("hw-z", "Keine Anlage&shy;beratung –<br/>nur eine Erklärung", 200, 560, 680, 86, GELB, -3) + stempel("hw-s", "INFO", 640, 940, OR, 70, 12))


def j10(a, d):
    return (f'tl.fromTo("#hw-z", {{ y: -500, rotation: -20, opacity: 0 }}, {{ y: 0, rotation: -3, opacity: 1, duration: 0.5, ease: "back.out(1.4)" }}, {a});'
            f' stempeln("#hw-s", {cap("s10", 1)});')


FOLGE = [(S1, j1), (S2, j2), (S3, j3), (cta_html, cta_js), (S5, j5), (S6, j6), (S7, j7), (S8, j8), (S9, j9), (S10, j10)]
SZENEN = []
for i, (h, j) in enumerate(FOLGE):
    a0 = 0.0 if i == 0 else st(f"s{i + 1}")
    a1 = DAUER if i == len(FOLGE) - 1 else st(f"s{i + 2}")
    SZENEN.append((a0, a1, h, j))
SZENEN.append(laufband_szene([("RENTE 2027: 84,5 % STEUERPFLICHTIG", OR), ("KEIN STEUERSATZ", GRUEN), ("GRUNDFREIBETRAG ZÄHLT", GRUEN), ("2026: 84 %", GELB), ("FREIBETRAG BLEIBT FESTER EURO-BETRAG", ROT)], DAUER, top=1190, farbe=OR))

SFX = [(0.0, "bass-schlag"), (cap("s1", 2) - 0.3, "nv-boom-kurz")] + [(st(f"s{i}"), "whoosh-weich" if i % 2 else "whoosh-schnell") for i in range(2, 11) if i != 4] + [(st("s4"), "swipe"), (st("s3") + 0.2, "stempel"), (cap("s9", 3) - 0.3, "stempel"), (cap("s5", 1), "nv-boom-kurz"), (cap("s10", 1), "stempel")]

if __name__ == "__main__":
    build(HERE, SZENEN, SFX)
