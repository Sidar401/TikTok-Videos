#!/usr/bin/env python3
"""FORMAT-VIRAL: Schulden verjähren zum 31.12.2026 (3 Jahre, Teilzahlung/Anerkenntnis = Neubeginn, Mahnbescheid stoppt, Einrede, 30 Jahre bei Titel). Mittags-Video Mi 09.12., Laufband ganze Länge."""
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
S1 = (KIT_CSS + t("h1", "31. DEZEMBER", 600, 118, "glow-r") + hand("h-h", "Schulden verjähren?", 540, 840, 84, GELB, -3, True) + partikel("h-p", 540, 700, 24, (ROT, GELB, "#fff"), 560))


def j1(a, d):
    return KIT_JS + f' slam("#h1", {a} + 0.25); flash({a} + 0.25, 0.4); burst("#h-p", {a} + 0.35); pop("#h-h", {cap("s1", 1)});'


# 2 drei Jahre
S2 = (t("r-z", "3 JAHRE", 520, 160, "glow-o") + kasten("r-k", "Gläubiger kann Geld nicht mehr durchsetzen", 80, 800, 920, 190, OR, 46, "") + kreis("r-kr", 540, 640, 330, 100, GELB, 7))


def j2(a, d):
    return f'slam("#r-z", {a} + 0.1); draw("#r-kr-p", {cap("s2", 0)} + 1.0, 0.45); pop("#r-k", {cap("s2", 1)});'


# 3 Frist ab Jahresende
S3 = (kasten("f-a", "Rechnung aus 2023", 150, 460, 780, 160, GRAU, 62, "") + pfeil("f-pf", 540, 650, 540, 820, 0.0, GELB, 9) + kasten("f-b", "läuft ab: 31.12.2026", 150, 850, 780, 160, ROT, 62, "") + hand("f-h", "Frist startet zum Jahresende", 540, 1090, 56, GELB, -3, True))


def j3(a, d):
    return f'pop("#f-a", {cap("s3", 2)} - 0.6); draw("#f-pf-p", {cap("s3", 2)}, 0.45); pop("#f-pf-k", {cap("s3", 2)} + 0.4); pop("#f-b", {cap("s3", 3)}); pop("#f-h", {cap("s3", 0)} + 0.4);'


# 4 Teilen
cta_html, cta_js = cta_szene("te", TEILEN_SVG, "Schick das jemandem,<br/>der noch alte<br/>Rechnungen offen hat!")

# 5+6 Neustart
S56 = (hand("n-h", "Achtung: Neustart der 3 Jahre!", 540, 440, 62, GELB, -3, True) + kasten("n-a", "Kleine Teilzahlung", 100, 540, 880, 170, ROT, 58, "") + kasten("n-b", "Schriftliches Anerkenntnis", 100, 760, 880, 170, ROT, 52, "") + stempel("n-s", "NEUSTART", 270, 990, OR, 84, -7))


def j56(a, d):
    return f'pop("#n-h", {a}); pop("#n-a", {cap("s5", 1)}); pop("#n-b", {cap("s6", 0)}); stempeln("#n-s", {cap("s6", 2)});'


# 7 Mahnung vs Mahnbescheid
S7 = (kasten("m-a", "Einfache Mahnung", 100, 500, 880, 190, ROT, 56, "stoppt die Frist NICHT") + kasten("m-b", "Gerichtlicher Mahnbescheid", 100, 800, 880, 190, GRUEN, 50, "stoppt die Frist"))


def j7(a, d):
    return f'pop("#m-a", {a}); pop("#m-b", {cap("s7", 2)});'


# 8 Einrede
S8 = (kasten("e-k", "Einrede der Verjährung", 100, 480, 880, 170, OR, 54, "") + hand("e-1", "Schuld erlischt nicht!", 540, 780, 76, GELB, -3, True) + hand("e-2", "Du musst dich darauf berufen", 540, 930, 60, GELB, -2, True))


def j8(a, d):
    return f'pop("#e-k", {a}); pop("#e-1", {cap("s8", 1)}); pop("#e-2", {cap("s8", 2)});'


# 9 30 Jahre
S9 = (t("z-z", "30 JAHRE", 560, 150, "glow-r") + hand("z-h", "bei Urteil oder Vollstreckungsbescheid", 540, 860, 54, GELB, -3, True))


def j9(a, d):
    return f'slam("#z-z", {cap("s9", 2)} - 0.3); pop("#z-h", {cap("s9", 2)} + 0.7);'


# 10 Hinweis
S10 = (zettel("hw-z", "Keine Rechts-<br/>beratung –<br/>nur eine Erklärung", 200, 540, 680, 80, GELB, -3) + stempel("hw-s", "INFO", 640, 960, OR, 70, 12))


def j10(a, d):
    return (f'tl.fromTo("#hw-z", {{ y: -500, rotation: -20, opacity: 0 }}, {{ y: 0, rotation: -3, opacity: 1, duration: 0.5, ease: "back.out(1.4)" }}, {a});'
            f' stempeln("#hw-s", {cap("s10", 1)});')


SZENEN = [(0.0, st("s2"), S1, j1), (st("s2"), st("s3"), S2, j2), (st("s3"), st("s4"), S3, j3), (st("s4"), st("s5"), cta_html, cta_js), (st("s5"), st("s7"), S56, j56),
          (st("s7"), st("s8"), S7, j7), (st("s8"), st("s9"), S8, j8), (st("s9"), st("s10"), S9, j9), (st("s10"), DAUER, S10, j10)]
SZENEN.append(laufband_szene([("SCHULDEN VERJÄHREN 31.12.", ROT), ("3 JAHRE FRIST", OR), ("TEILZAHLUNG = NEUSTART", ROT), ("MAHNBESCHEID STOPPT", GRUEN), ("MIT URTEIL: 30 JAHRE", GELB)], DAUER, top=1190, farbe=ROT))

SFX = [(0.0, "bass-schlag"), (0.25, "nv-boom-kurz"), (st("s2"), "whoosh-weich"), (st("s3"), "whoosh-schnell"), (cap("s3", 3), "stempel"), (st("s4"), "swipe"), (st("s5"), "whoosh-weich"),
       (cap("s6", 2), "stempel"), (st("s7"), "whoosh-schnell"), (cap("s7", 2), "nv-boom-kurz"), (st("s8"), "whoosh-weich"), (st("s9"), "whoosh-schnell"), (cap("s9", 2), "nv-boom-kurz"),
       (st("s10"), "swipe"), (cap("s10", 1), "stempel")]

if __name__ == "__main__":
    build(HERE, SZENEN, SFX)
