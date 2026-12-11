#!/usr/bin/env python3
"""FORMAT-VIRAL: Beerdigung 2027: § 2b UStG, 19 % USt auf kommunale/kirchliche Friedhofsleistungen ohne eigene Grabstelle. Mittags-Video Sa 12.12., Tempo 1.25, Laufband ganze Länge."""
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
S1 = (KIT_CSS + t("h1", "AB 2027", 620, 150, "glow-o") + hand("h-h", "Beerdigung teurer?", 540, 860, 84, GELB, -3, True))


def j1(a, d):
    return KIT_JS + f' slam("#h1", {a} + 0.2); pop("#h-h", {cap("s1", 1)});'


# 2 Steuerregel
S2 = (kalender("k-k", "JAN", "1", 150, 470, 340, OR, "2027") + kasten("k-a", "Städte &amp; Kirchen", 530, 480, 480, 160, OR, 44, "neue Steuerregel") + hand("k-h", "§ 2b Umsatzsteuergesetz", 540, 920, 56, GELB, -3, True))


def j2(a, d):
    return f'pop("#k-k", {a}); pop("#k-a", {cap("s2", 2)}); pop("#k-h", {cap("s2", 3)});'


# 3 19 %
S3 = (t("u-z", "19 %", 560, 220, "glow-r") + hand("u-h", "Umsatzsteuer", 540, 880, 84, GELB, -3, True) + hand("u-h2", "auf manche Friedhofsleistungen", 540, 1000, 52, GELB, -2, True))


def j3(a, d):
    return f'slam("#u-z", {cap("s3", 2)} - 0.3); pop("#u-h", {cap("s3", 2)} + 0.3); pop("#u-h2", {cap("s3", 1)} + 0.1);'


# 4 Teilen
cta_html, cta_js = cta_szene("te", TEILEN_SVG, "Schick das jemandem,<br/>der sich um eine<br/>Beerdigung kümmert!")

# 5 ohne eigene Grabstelle
S5 = (kasten("g-a", "Ohne eigene Grabstelle", 100, 520, 880, 190, ROT, 56, "trifft es vor allem") + hand("g-h", "Beisetzungen", 540, 800, 76, GELB, -3, True))


def j5(a, d):
    return f'pop("#g-a", {cap("s5", 1)}); pop("#g-h", {cap("s5", 2)});'


# 6 Beispiele
S6 = (kasten("b-a", "Anonymes Urnengrab", 100, 480, 880, 160, ROT, 56, "") + kasten("b-b", "Aschestreufeld", 100, 690, 880, 160, ROT, 56, "") + kasten("b-c", "Baumbestattung", 100, 900, 880, 160, ROT, 56, ""))


def j6(a, d):
    return f'pop("#b-a", {cap("s6", 1)}); pop("#b-b", {cap("s6", 2)}); pop("#b-c", {cap("s6", 3)});'


# 7 eigenes Grab
S7 = (kasten("e-k", "Eigenes, abgegrenztes Grab", 100, 480, 880, 190, GRUEN, 54, "") + stempel("e-s", "KEINE USt", 260, 780, GRUEN, 84, -6) + hand("e-h", "in der Regel", 540, 1040, 66, GELB, -3, True))


def j7(a, d):
    return f'pop("#e-k", {a}); stempeln("#e-s", {cap("s7", 2)}); pop("#e-h", {cap("s7", 3)});'


# 8 private Bestatter
S8 = (kasten("p-k", "Private Bestatter", 150, 480, 780, 180, OR, 62, "") + t("p-z", "19 %", 780, 190, "glow-o") + hand("p-h", "schon heute", 540, 1060, 76, GELB, -3, True))


def j8(a, d):
    return f'pop("#p-k", {a}); slam("#p-z", {cap("s8", 1)} - 0.3); pop("#p-h", {cap("s8", 1)} + 0.4);'


# 9 Gemeinde entscheidet
S9 = (kasten("c-k", "Deine Gemeinde", 150, 480, 780, 180, OR, 62, "") + hand("c-h", "entscheidet mit der", 540, 760, 66, GELB, -3, True) + hand("c-h2", "Gebührensatzung", 540, 880, 80, GELB, -2, True))


def j9(a, d):
    return f'pop("#c-k", {cap("s9", 1)} - 0.2); pop("#c-h", {cap("s9", 1)} + 0.3); pop("#c-h2", {cap("s9", 2)});'


# 10 Hinweis
S10 = (zettel("hw-z", "Keine Rechts-<br/>beratung –<br/>nur eine Erklärung", 200, 540, 680, 80, GELB, -3) + stempel("hw-s", "INFO", 640, 960, OR, 70, 12))


def j10(a, d):
    return (f'tl.fromTo("#hw-z", {{ y: -500, rotation: -20, opacity: 0 }}, {{ y: 0, rotation: -3, opacity: 1, duration: 0.5, ease: "back.out(1.4)" }}, {a});'
            f' stempeln("#hw-s", {cap("s10", 1)});')


SZENEN = [(0.0, st("s2"), S1, j1), (st("s2"), st("s3"), S2, j2), (st("s3"), st("s4"), S3, j3), (st("s4"), st("s5"), cta_html, cta_js), (st("s5"), st("s6"), S5, j5), (st("s6"), st("s7"), S6, j6),
          (st("s7"), st("s8"), S7, j7), (st("s8"), st("s9"), S8, j8), (st("s9"), st("s10"), S9, j9), (st("s10"), DAUER, S10, j10)]
SZENEN.append(laufband_szene([("BEERDIGUNG 2027: 19 % UST?", OR), ("§ 2b UStG AB 1.1.2027", OR), ("OHNE EIGENE GRABSTELLE", ROT), ("EIGENES GRAB: IN DER REGEL KEINE UST", GRUEN), ("PRIVATE BESTATTER: SCHON 19 %", OR)], DAUER, top=1190, farbe=OR))

SFX = [(st("s2"), "whoosh-weich"), (st("s3"), "whoosh-weich"), (st("s4"), "swipe"), (st("s5"), "whoosh-weich"), (st("s6"), "whoosh-weich"), (st("s7"), "whoosh-weich"), (cap("s7", 2), "stempel"),
       (st("s8"), "whoosh-weich"), (st("s9"), "whoosh-weich"), (st("s10"), "swipe"), (cap("s10", 1), "stempel")]

if __name__ == "__main__":
    build(HERE, SZENEN, SFX)
