#!/usr/bin/env python3
"""DEMO FORMAT-VIRAL (Nutzer 06.12.): Nvidia-Kontrollen, ~32 s, Analyse-Look nach Vorbild videos/anthropic-boersengang. Nicht posten."""
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent.parent / "scripts"))
from analyse_kit import (GELB, GRAU, GRUEN, KIT_CSS, KIT_JS, OR, ROT, hand, kasten, kit_assets, kreis, logo_karte, stempel, ticker, zettel)  # noqa: E402
from glow_short import TEILEN_SVG, build, cta_szene, partikel, t, zeiten  # noqa: E402

kit_assets(HERE, ["nvidia"])
cap, st, en, DAUER = zeiten(HERE)

# 1 Hook ---------------------------------------------------------------
TICK = ticker("tk", [("NVDA", ROT), ("▼ −8 %", ROT), ("10-Q VERSCHOBEN", None), ("PwC", GELB), ("KONTROLLEN", OR)], 1190, ROT)
S1 = (KIT_CSS + logo_karte("h-nv", "nvidia", 240, 450, 600, 150) + t("h1", "−8 %", 650, 290, "glow-r") + hand("h-h", "an einem Tag!", 540, 990, 80, GELB, -3, True)
      + TICK + partikel("h-p", 540, 760, 26, (ROT, GELB, "#fff"), 560))


def j1(a, d):
    return (KIT_JS + f' tl.fromTo("#h-nv", {{ y: 300, opacity: 0, rotation: 8 }}, {{ y: 0, opacity: 1, rotation: -2, duration: 0.5, ease: "back.out(1.7)" }}, {a} + 0.1);'
            f' slam("#h1", {cap("s1", 2)}); flash({cap("s1", 2)}, 0.6); burst("#h-p", {cap("s1", 2)} + 0.1); pop("#h-h", {cap("s1", 2)} + 0.7);'
            f' tl.fromTo("#tk", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, {a} + 0.4); lauf("#tk", {a}, {d});')


# 2 Quartalsbericht verschoben --------------------------------------------
S2 = (kasten("q-k", "Quartalsbericht", 190, 470, 700, 200, OR, 66, "Form 10-Q") + stempel("q-s", "VERSCHOBEN", 150, 740, ROT, 86, -8)
      + hand("q-h", "schwache Kontrollen!", 540, 1000, 70, GELB, -3, True))


def j2(a, d):
    return f'pop("#q-k", {a}); stempeln("#q-s", {cap("s2", 1)} + 0.3); pop("#q-h", {cap("s2", 3)});'


# 3 PwC zurückgezogen -----------------------------------------------------------
S3 = (kasten("p-k", "PwC-Bestätigung", 150, 470, 780, 200, OR, 62, "Kontrollen wirksam") + stempel("p-s", "ZURÜCKGEZOGEN", 90, 740, ROT, 70, -8)
      + kreis("p-kr", 540, 570, 440, 150, GELB, 6))


def j3(a, d):
    return f'pop("#p-k", {a}); stempeln("#p-s", {cap("s3", 2)}); draw("#p-kr-p", {cap("s3", 2)} + 0.4, 0.5);'


# 4 Teilen-CTA -------------------------------------------------------------
cta_html, cta_js = cta_szene("te", TEILEN_SVG, "Schick das jemandem,<br/>der Nvidia-Aktien hat!")

# 5 280 Mrd. -----------------------------------------------------------------
S5 = (t("m-z", "280", 470, 320, "glow-r") + t("m-u", "Mrd. $ Börsenwert", 830, 76) + logo_karte("m-nv", "nvidia", 330, 980, 420, 110)
      + hand("m-h", "an einem Tag!", 540, 1130, 70, GELB, -3, True))


def j5(a, d):
    return (f'pop("#m-z", {cap("s5", 1)}); zaehl("#m-z", 0, 280, {cap("s5", 1)}, 1.2); pop("#m-u", {cap("s5", 2)}); pop("#m-nv", {cap("s5", 2)} + 0.3); pop("#m-h", {cap("s5", 2)} + 0.8);')


# 6 Zahlen nicht falsch, Kontrollen mangelhaft --------------------------------
S6 = (kasten("r-a", "Umsatz &amp; Gewinn", 150, 470, 780, 190, GRUEN, 60, "alte Zahlen") + hand("r-ha", "nicht falsch", 540, 690, 76, GRUEN, -3, True)
      + kasten("r-b", "Kontrollen", 150, 850, 780, 190, ROT, 60, "intern") + hand("r-hb", "mangelhaft", 540, 1070, 76, ROT, -3, True))


def j6(a, d):
    return (f'pop("#r-a", {cap("s6", 0)} + 0.3); pop("#r-ha", {cap("s6", 1)} + 0.2); pop("#r-b", {cap("s6", 2)}); pop("#r-hb", {cap("s6", 2)} + 0.6);')


# 7 Hinweis (ganz am Ende) --------------------------------------------------
S7 = (zettel("hw-z", "Keine Anlage&shy;beratung –<br/>nur eine Erklärung", 200, 560, 680, 86, GELB, -3) + stempel("hw-s", "INFO", 640, 940, OR, 70, 12))


def j7(a, d):
    return (f'tl.fromTo("#hw-z", {{ y: -500, rotation: -20, opacity: 0 }}, {{ y: 0, rotation: -3, opacity: 1, duration: 0.5, ease: "back.out(1.4)" }}, {a});'
            f' stempeln("#hw-s", {cap("s7", 1)});')


SZENEN = [(0.0, st("s2"), S1, j1), (st("s2"), st("s3"), S2, j2), (st("s3"), st("s4"), S3, j3), (st("s4"), st("s5"), cta_html, cta_js),
          (st("s5"), st("s6"), S5, j5), (st("s6"), st("s7"), S6, j6), (st("s7"), DAUER, S7, j7)]

SFX = [(0.0, "bass-schlag"), (cap("s1", 2), "nv-boom-kurz"), (st("s2"), "whoosh-weich"), (cap("s2", 1) + 0.3, "stempel"), (st("s3"), "swipe"), (cap("s3", 2), "stempel"),
       (st("s4"), "whoosh-weich"), (st("s5"), "zaehler"), (cap("s5", 2), "kurve-runter"), (st("s6"), "whoosh-weich"), (cap("s6", 1) + 0.2, "richtig"), (cap("s6", 2) + 0.6, "falsch"),
       (st("s7"), "swipe"), (cap("s7", 1), "stempel")]

if __name__ == "__main__":
    build(HERE, SZENEN, SFX)
