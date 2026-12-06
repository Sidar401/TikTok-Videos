#!/usr/bin/env python3
"""DEMO FORMAT-VIRAL v2 (Nutzer 06.12.): Nvidia-Kontrollen, ~34 s, 11 kurze Sätze, mehr Grafikwechsel. Nicht posten."""
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent.parent / "scripts"))
from analyse_kit import (GELB, GRAU, GRUEN, KIT_CSS, KIT_JS, OR, ROT, hand, kalender, kasten, kit_assets, kreis, logo_karte, stempel, ticker, zettel)  # noqa: E402
from glow_short import TEILEN_SVG, build, cta_szene, partikel, t, zeiten  # noqa: E402

kit_assets(HERE, ["nvidia"])
cap, st, en, DAUER = zeiten(HERE)

# 1 Hook
TICK = ticker("tk", [("NVDA", ROT), ("▼ −8 %", ROT), ("10-Q VERSCHOBEN", None), ("PwC", GELB), ("KONTROLLEN", OR)], 1190, ROT)
S1 = (KIT_CSS + logo_karte("h-nv", "nvidia", 240, 450, 600, 150) + t("h1", "−8 %", 650, 290, "glow-r") + hand("h-h", "an einem Tag!", 540, 990, 80, GELB, -3, True)
      + TICK + partikel("h-p", 540, 760, 26, (ROT, GELB, "#fff"), 560))


def j1(a, d):
    return (KIT_JS + f' tl.fromTo("#h-nv", {{ y: 300, opacity: 0, rotation: 8 }}, {{ y: 0, opacity: 1, rotation: -2, duration: 0.45, ease: "back.out(1.7)" }}, {a} + 0.05);'
            f' slam("#h1", {cap("s1", 1)}); flash({cap("s1", 1)}, 0.6); burst("#h-p", {cap("s1", 1)} + 0.1); pop("#h-h", {cap("s1", 1)} + 0.6);'
            f' tl.fromTo("#tk", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, {a} + 0.3); lauf("#tk", {a}, {d});')


# 2 Interne Kontrollen mangelhaft
S2 = (kasten("k-a", "Interne Kontrollen", 150, 500, 780, 200, ROT, 60, "Nvidia") + stempel("k-s", "MANGELHAFT", 170, 770, ROT, 86, -8)
      + hand("k-h", "schwere Schwächen!", 540, 1040, 70, GELB, -3, True))


def j2(a, d):
    return f'pop("#k-a", {a}); pop("#k-h", {cap("s2", 0)} + 1.0); stempeln("#k-s", {cap("s2", 1)} + 0.1);'


# 3 Quartalsbericht verschoben
S3 = (kasten("b-a", "Quartalsbericht", 190, 470, 700, 200, OR, 66, "Form 10-Q") + stempel("b-s", "ZU SPÄT", 260, 760, ROT, 96, -8)
      + hand("b-h", "verschoben", 540, 1010, 70, GELB, -3, True))


def j3(a, d):
    return f'pop("#b-a", {a}); stempeln("#b-s", {cap("s3", 1)}); pop("#b-h", {cap("s3", 1)} + 0.6);'


# 4 PwC-Testat
S4 = (kasten("p-k", "PwC-Testat", 190, 470, 700, 200, OR, 66, "Prüfung der Kontrollen") + stempel("p-s", "GILT NICHT MEHR", 110, 760, ROT, 76, -8)
      + kreis("p-kr", 540, 570, 420, 150, GELB, 6))


def j4(a, d):
    return f'pop("#p-k", {a}); draw("#p-kr-p", {cap("s4", 1)}, 0.5); stempeln("#p-s", {cap("s4", 2)});'


# 5 Teilen
cta_html, cta_js = cta_szene("te", TEILEN_SVG, "Schick das jemandem,<br/>der Nvidia-Aktien hat!")

# 6 280 Mrd.
S6 = (t("m-z", "280", 470, 320, "glow-r") + t("m-u", "Mrd. $ Börsenwert", 830, 76) + logo_karte("m-nv", "nvidia", 330, 980, 420, 110)
      + hand("m-h", "an nur einem Tag!", 540, 1130, 70, GELB, -3, True) + kreis("m-kr", 540, 640, 400, 230, GELB, 8))


def j6(a, d):
    return (f'pop("#m-z", {cap("s6", 1)}); zaehl("#m-z", 0, 280, {cap("s6", 1)}, 1.1); pop("#m-u", {cap("s6", 1)} + 0.6); draw("#m-kr-p", {cap("s6", 1)} + 1.2, 0.5);'
        f' pop("#m-nv", {cap("s6", 1)} + 1.3); pop("#m-h", {cap("s6", 1)} + 2.0);')


# 7+8 Zahlen nicht falsch, Kontrollen mangelhaft
S78 = (kasten("r-a", "Umsatz &amp; Gewinn", 150, 470, 780, 190, GRUEN, 60, "alte Zahlen") + hand("r-ha", "nicht falsch", 540, 690, 76, GRUEN, -3, True)
       + kasten("r-b", "Interne Kontrollen", 150, 850, 780, 190, ROT, 60, "") + hand("r-hb", "mangelhaft", 540, 1070, 76, ROT, -3, True))


def j78(a, d):
    return (f'pop("#r-a", {a}); pop("#r-ha", {cap("s7", 1)}); pop("#r-b", {st("s8")}); pop("#r-hb", {cap("s8", 1)});')


# 9 Bericht bis 9.12.
S9 = (kalender("k9", "DEZ", "9", 100, 520, 300, OR, "bis etwa") + kasten("b9", "Quartalsbericht", 450, 540, 540, 200, GRUEN, 52, "soll kommen")
      + hand("h9", "dann sehen Anleger mehr", 540, 900, 62, GELB, -3, True))


def j9(a, d):
    return f'pop("#k9", {a}); pop("#b9", {cap("s9", 1)}); pop("#h9", {cap("s9", 1)} + 0.8);'


# 10 Huang 10.12.
S10 = (kalender("k10", "DEZ", "10", 100, 520, 300, ROT, "Huang") + kasten("g10", "Geheimdienst-<br/>ausschuss", 450, 520, 540, 250, OR, 50, "US-Repräsentantenhaus")
       + hand("h10", "hinter verschlossenen Türen", 540, 900, 62, GELB, -3, True) + stempel("s10", "NICHT ÖFFENTLICH", 220, 1030, ROT, 56, -6))


def j10(a, d):
    return f'pop("#k10", {a}); pop("#g10", {cap("s10", 1)} - 0.2); pop("#h10", {cap("s10", 1)} + 0.6); stempeln("#s10", {cap("s10", 1)} + 1.1);'


# 11 Hinweis (ganz am Ende)
S11 = (zettel("hw-z", "Keine Anlage&shy;beratung –<br/>nur eine Erklärung", 200, 560, 680, 86, GELB, -3) + stempel("hw-s", "INFO", 640, 940, OR, 70, 12))


def j11(a, d):
    return (f'tl.fromTo("#hw-z", {{ y: -500, rotation: -20, opacity: 0 }}, {{ y: 0, rotation: -3, opacity: 1, duration: 0.5, ease: "back.out(1.4)" }}, {a});'
            f' stempeln("#hw-s", {cap("s11", 1)});')


SZENEN = [(0.0, st("s2"), S1, j1), (st("s2"), st("s3"), S2, j2), (st("s3"), st("s4"), S3, j3), (st("s4"), st("s5"), S4, j4), (st("s5"), st("s6"), cta_html, cta_js),
          (st("s6"), st("s7"), S6, j6), (st("s7"), st("s9"), S78, j78), (st("s9"), st("s10"), S9, j9), (st("s10"), st("s11"), S10, j10), (st("s11"), DAUER, S11, j11)]

SFX = [(0.0, "bass-schlag"), (cap("s1", 1), "nv-boom-kurz"), (st("s2"), "whoosh-weich"), (cap("s2", 1) + 0.1, "stempel"), (st("s3"), "whoosh-schnell"), (cap("s3", 1), "stempel"),
       (st("s4"), "whoosh-weich"), (cap("s4", 2), "stempel"), (st("s5"), "swipe"), (st("s6"), "zaehler"), (cap("s6", 1) + 1.2, "kurve-runter"),
       (st("s7"), "whoosh-weich"), (cap("s7", 1), "richtig"), (cap("s8", 1), "falsch"), (st("s9"), "whoosh-schnell"), (cap("s9", 1), "pop"),
       (st("s10"), "whoosh-weich"), (cap("s10", 1) + 1.1, "stempel"), (st("s11"), "swipe"), (cap("s11", 1), "stempel")]

if __name__ == "__main__":
    build(HERE, SZENEN, SFX)
