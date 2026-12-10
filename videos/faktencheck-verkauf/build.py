#!/usr/bin/env python3
"""FORMAT-VIRAL: Faktencheck Gebrauchtverkauf-Haft (Falschmeldung; PStTG 30 Verkäufe/2.000 €, seit 2023). Mittags-Video Fr 11.12., Tempo 1.25, Laufband ganze Länge."""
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
S1 = (KIT_CSS + t("h1", "HAFT?", 600, 190, "glow-r") + hand("h-h", "fürs Gebrauchtverkaufen", 540, 880, 78, GELB, -3, True) + partikel("h-p", 540, 720, 24, (ROT, GELB, "#fff"), 560))


def j1(a, d):
    return KIT_JS + f' slam("#h1", {a} + 0.2); flash({a} + 0.2, 0.4); burst("#h-p", {a} + 0.3); pop("#h-h", {cap("s1", 1)});'


# 2 Gerücht
S2 = (hand("g-t", "Gerücht im Netz:", 540, 470, 70, GELB, -3, True) + kasten("g-k", "Ab dem 4. Verkauf im Monat strafbar?", 80, 580, 920, 200, ROT, 46, "") + kasten("g-b", "Ab 11. Dezember", 250, 850, 580, 150, OR, 54, ""))


def j2(a, d):
    return f'pop("#g-t", {a}); pop("#g-k", {cap("s2", 1)}); pop("#g-b", {cap("s2", 2)});'


# 3 falsch
S3 = (stempel("f-s", "FALSCH!", 190, 540, ROT, 120, -7) + hand("f-h", "Correctiv &amp; Mimikama", 540, 900, 76, GELB, -3, True) + hand("f-h2", "haben es geprüft", 540, 1010, 64, GELB, -2, True))


def j3(a, d):
    return f'stempeln("#f-s", {cap("s3", 1)} - 0.2); pop("#f-h", {cap("s3", 2)}); pop("#f-h2", {cap("s3", 3)});'


# 4 Teilen
cta_html, cta_js = cta_szene("te", TEILEN_SVG, "Schick das jemandem,<br/>der Gebrauchtes<br/>online verkauft!")

# 5 echt: Meldepflicht
S5 = (kasten("e-k", "Echt ist nur:", 150, 480, 780, 160, GRUEN, 60, "") + kasten("e-b", "Meldepflicht der Plattformen", 80, 720, 920, 190, GRUEN, 50, "") + hand("e-h", "kein Gefängnis", 540, 1010, 66, GELB, -3, True))


def j5(a, d):
    return f'pop("#e-k", {a}); pop("#e-b", {cap("s5", 1)}); pop("#e-h", {cap("s5", 2)});'


# 6 Schwellen
S6 = (kasten("z-a", "30 Verkäufe", 100, 480, 880, 170, OR, 64, "") + hand("z-o", "oder", 540, 700, 60, GELB, -3, True) + kasten("z-b", "2.000 € Umsatz", 100, 770, 880, 170, OR, 64, "") + hand("z-h", "pro Jahr → Meldung ans Finanzamt", 540, 1040, 52, GELB, -3, True))


def j6(a, d):
    return f'pop("#z-a", {cap("s6", 2)}); pop("#z-o", {cap("s6", 2)} + 0.4); pop("#z-b", {cap("s6", 3)}); pop("#z-h", {cap("s6", 3)} + 0.9);'


# 7 seit 2023
S7 = (kalender("d-k", "SEIT", "2023", 290, 480, 500, GRUEN, "schon lange") + hand("d-h", "nicht erst ab 11. Dezember", 540, 1060, 58, GELB, -3, True))


def j7(a, d):
    return f'pop("#d-k", {a}); pop("#d-h", {cap("s7", 2)});'


# 8 Meldung != Steuer
S8 = (kasten("m-k", "Meldung = Information", 100, 480, 880, 170, OR, 56, "") + kasten("m-b", "Meldung ≠ Steuer", 100, 740, 880, 170, GRUEN, 60, "") + hand("m-h", "erst mal nur Info", 540, 1020, 62, GELB, -3, True))


def j8(a, d):
    return f'pop("#m-k", {a}); pop("#m-b", {cap("s8", 1)}); pop("#m-h", {cap("s8", 3)});'


# 9 privat steuerfrei
S9 = (stempel("p-s", "STEUERFREI", 200, 520, GRUEN, 100, -6) + hand("p-h", "privat verkauftes Gebrauchtes", 540, 900, 62, GELB, -3, True) + hand("p-h2", "in der Regel", 540, 1010, 62, GELB, -2, True))


def j9(a, d):
    return f'pop("#p-h", {cap("s9", 1)}); stempeln("#p-s", {cap("s9", 2)}); pop("#p-h2", {cap("s9", 3)});'


# 10 gewerblich
S10 = (kasten("w-k", "Gewerblich", 150, 480, 780, 170, ROT, 66, "") + hand("w-h", "regelmäßig einkaufen", 540, 760, 66, GELB, -3, True) + hand("w-h2", "und mit Gewinn verkaufen", 540, 880, 66, GELB, -2, True))


def j10(a, d):
    return f'pop("#w-k", {a}); pop("#w-h", {cap("s10", 1)}); pop("#w-h2", {cap("s10", 2)});'


# 11 Hinweis
S11 = (zettel("hw-z", "Keine Rechts-<br/>beratung –<br/>nur eine Erklärung", 200, 540, 680, 80, GELB, -3) + stempel("hw-s", "INFO", 640, 960, OR, 70, 12))


def j11(a, d):
    return (f'tl.fromTo("#hw-z", {{ y: -500, rotation: -20, opacity: 0 }}, {{ y: 0, rotation: -3, opacity: 1, duration: 0.5, ease: "back.out(1.4)" }}, {a});'
            f' stempeln("#hw-s", {cap("s11", 1)});')


SZENEN = [(0.0, st("s2"), S1, j1), (st("s2"), st("s3"), S2, j2), (st("s3"), st("s4"), S3, j3), (st("s4"), st("s5"), cta_html, cta_js), (st("s5"), st("s6"), S5, j5), (st("s6"), st("s7"), S6, j6),
          (st("s7"), st("s8"), S7, j7), (st("s8"), st("s9"), S8, j8), (st("s9"), st("s10"), S9, j9), (st("s10"), st("s11"), S10, j10), (st("s11"), DAUER, S11, j11)]
SZENEN.append(laufband_szene([("FALSCHMELDUNG: HAFT FÜRS GEBRAUCHTVERKAUFEN", ROT), ("30 VERKÄUFE ODER 2.000 €", OR), ("MELDEPFLICHT SEIT 2023", GRUEN), ("PRIVAT: IN DER REGEL STEUERFREI", GRUEN)], DAUER, top=1190, farbe=ROT))

SFX = [(0.0, "bass-schlag"), (0.2, "nv-boom-kurz"), (st("s2"), "whoosh-weich"), (st("s3"), "whoosh-schnell"), (cap("s3", 1), "stempel"), (st("s4"), "swipe"), (st("s5"), "whoosh-weich"),
       (st("s6"), "whoosh-schnell"), (cap("s6", 3), "nv-boom-kurz"), (st("s7"), "whoosh-weich"), (st("s8"), "whoosh-schnell"), (st("s9"), "whoosh-weich"), (cap("s9", 2), "stempel"), (st("s10"), "whoosh-schnell"),
       (st("s11"), "swipe"), (cap("s11", 1), "stempel")]

if __name__ == "__main__":
    build(HERE, SZENEN, SFX)
