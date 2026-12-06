#!/usr/bin/env python3
"""DEMO FORMAT-VIRAL 3 (Nutzer 06.12.): Wochen-Verlierer im Dax (KW 49), ~36 s, Original-Logos, Hook-Betonung. Nicht posten."""
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).parent
W_ = HERE.parent.parent
sys.path.insert(0, str(W_ / "scripts"))
from analyse_kit import (GELB, GRAU, GRUEN, KIT_CSS, KIT_JS, OR, ROT, balken, hand, kasten, kit_assets, kreis, karte, logo_karte, stempel, ticker, zettel)  # noqa: E402
from glow_short import TEILEN_SVG, build, chip, cta_szene, t, zeiten  # noqa: E402

kit_assets(HERE, ["vw", "zalando", "mercedes", "nasdaq"])
for f in ("commerzbank.png",):
    shutil.copy(W_ / "brand/logos" / f, HERE / "assets/logos" / f)
cap, st, en, DAUER = zeiten(HERE)


def lpng(id_, name, x, y, w, h, **k):
    return logo_karte(id_, name, x, y, w, h, **k).replace(f"{name}.svg", f"{name}.png")


# 1 Hook: VW -6,7 %
TICK = ticker("tk", [("VW", ROT), ("▼ −6,7 %", ROT), ("DAX KW 49", None), ("ZALANDO ▼", ROT), ("MERCEDES ▼", ROT)], 1190, ROT)
S1 = (KIT_CSS + logo_karte("h-vw", "vw", 340, 450, 400, 190) + t("h1", "−6,7 %", 690, 250, "glow-r") + hand("h-h", "in nur einer Woche!", 540, 1010, 76, GELB, -3, True) + TICK)


def j1(a, d):
    return (KIT_JS + f' tl.fromTo("#h-vw", {{ y: 300, opacity: 0, rotation: 8 }}, {{ y: 0, opacity: 1, rotation: -2, duration: 0.45, ease: "back.out(1.7)" }}, {a} + 0.05);'
            f' slam("#h1", {a} + 1.0); flash({a} + 1.0, 0.6); pop("#h-h", {cap("s1", 1)} + 0.2);'
            f' tl.fromTo("#tk", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, {a} + 0.3); lauf("#tk", {a}, {d});')


# 2-4 Verlierer-Balken mit Logos
BS = 1010
BARS = [("vw", 105, 300, "−6,7 %"), ("zalando", 335, 224, "−5,0 %"), ("mercedes", 565, 170, "−3,8 %"), ("commerzbank", 795, 170, "−3,8 %")]
S234 = karte("v-k", 50, 430, 980, 860, "Dax-Verlierer · KW 49", "Veränderung in der Woche")
for nm, x, h, lab in BARS:
    S234 += balken(f"v-{nm}", x, BS, 170, h, ROT, lab, "", 44)
    S234 += lpng(f"v-l-{nm}", nm, x - 10, 1050, 190, 110, pad=0.16) if nm == "commerzbank" else logo_karte(f"v-l-{nm}", nm, x - 10, 1050, 190, 110, pad=0.16)
S234 += stempel("v-s", "SCHWÄCHSTER WERT", 140, 760, ROT, 44, -6)


def j234(a, d):
    return (f'pop("#v-k", {a}); wachs("#v-vw", {a} + 0.4, 0.7); pop("#v-vw-o", {a} + 1.0); pop("#v-l-vw", {a} + 0.5); stempeln("#v-s", {a} + 1.2);'
            f' wachs("#v-zalando", {st("s3")} + 0.5, 0.7); pop("#v-zalando-o", {st("s3")} + 1.1); pop("#v-l-zalando", {st("s3")} + 0.6);'
            f' wachs("#v-mercedes", {st("s4")} + 0.3, 0.7); pop("#v-mercedes-o", {st("s4")} + 0.9); pop("#v-l-mercedes", {st("s4")} + 0.4);'
            f' wachs("#v-commerzbank", {st("s4")} + 0.9, 0.7); pop("#v-commerzbank-o", {st("s4")} + 1.5); pop("#v-l-commerzbank", {st("s4")} + 1.0);')


# 5 Teilen
cta_html, cta_js = cta_szene("te", TEILEN_SVG, "Schick das jemandem,<br/>der Autoaktien hat!")

# 6 Dax stieg trotzdem
S6 = t("d6", "Der Dax", 520, 150) + t("d6b", "stieg trotzdem", 720, 110, "glow-g") + hand("d6h", "Überraschung!", 540, 960, 84, GELB, -3, True) + kreis("d6k", 540, 790, 380, 120, GELB, 7)


def j6(a, d):
    return f'pop("#d6", {a}); slam("#d6b", {cap("s6", 1)}); draw("#d6k-p", {cap("s6", 1)} + 0.5, 0.5); pop("#d6h", {cap("s6", 1)} + 1.0);'


# 7 25.917 / +2 %
S7 = (t("d7z", "25.000", 470, 220, "glow-g") + t("d7u", "Punkte", 720, 80) + t("d7p", "+ knapp 2 %", 880, 130, "glow-g") + kreis("d7k", 540, 930, 450, 110, GELB, 7))


def j7(a, d):
    return (f'pop("#d7z", {a}); zaehl("#d7z", 25000, 25917, {a} + 0.2, 1.3); pop("#d7u", {a} + 0.4); slam("#d7p", {cap("s7", 1)}); draw("#d7k-p", {cap("s7", 1)} + 0.5, 0.5);')


# 8 zweite Gewinnwoche
BW = 1120
S8 = (karte("w-k", 90, 440, 900, 760, "Dax pro Woche", "Gewinnwochen in Folge") + balken("w-a", 230, BW, 230, 340, GRUEN, "+2,6 %", "KW 48", 56) + balken("w-b", 620, BW, 230, 250, GRUEN, "+1,9 %", "KW 49", 56)
      + chip("w-c", "2. Gewinnwoche", GRUEN, 1235, 56))


def j8(a, d):
    return f'pop("#w-k", {a}); wachs("#w-a", {a} + 0.1, 0.6); pop("#w-a-o", {a} + 0.6); wachs("#w-b", {a} + 0.5, 0.6); pop("#w-b-o", {a} + 1.0); slam("#w-c", {cap("s8", 1)});'


# 9 Nasdaq -2,6 %
S9 = (logo_karte("n-l", "nasdaq", 290, 450, 500, 150) + t("n-z", "−2,6 %", 680, 250, "glow-r") + hand("n-h", "nur am Freitag", 540, 1000, 76, GELB, -3, True))


def j9(a, d):
    return f'pop("#n-l", {a}); slam("#n-z", {cap("s9", 1)}); flash({cap("s9", 1)}, 0.4); pop("#n-h", {cap("s9", 1)} + 0.7);'


# 10 KI-Sorgen
S10 = (kasten("k-k", "KI-Sorgen", 190, 520, 700, 200, ROT, 74, "Tech-Aktien unter Druck") + hand("k-h", "künstliche Intelligenz", 540, 800, 70, GELB, -3, True)
       + kreis("k-kr", 540, 620, 420, 150, GELB, 6))


def j10(a, d):
    return f'pop("#k-k", {a}); pop("#k-h", {cap("s10", 1)}); draw("#k-kr-p", {cap("s10", 1)} + 0.4, 0.5);'


# 11 Hinweis (ganz am Ende)
S11 = (zettel("hw-z", "Keine Anlage&shy;beratung –<br/>nur eine Erklärung", 200, 560, 680, 86, GELB, -3) + stempel("hw-s", "INFO", 640, 940, OR, 70, 12))


def j11(a, d):
    return (f'tl.fromTo("#hw-z", {{ y: -500, rotation: -20, opacity: 0 }}, {{ y: 0, rotation: -3, opacity: 1, duration: 0.5, ease: "back.out(1.4)" }}, {a});'
            f' stempeln("#hw-s", {cap("s11", 1)});')


SZENEN = [(0.0, st("s2"), S1, j1), (st("s2"), st("s5"), S234, j234), (st("s5"), st("s6"), cta_html, cta_js), (st("s6"), st("s7"), S6, j6), (st("s7"), st("s8"), S7, j7),
          (st("s8"), st("s9"), S8, j8), (st("s9"), st("s10"), S9, j9), (st("s10"), st("s11"), S10, j10), (st("s11"), DAUER, S11, j11)]

SFX = [(0.0, "bass-schlag"), (1.0, "nv-boom-kurz"), (st("s2"), "whoosh-weich"), (st("s2") + 1.2, "stempel"), (st("s3") + 0.5, "kurve-runter"), (st("s4") + 0.3, "kurve-runter"),
       (st("s5"), "swipe"), (st("s6"), "whoosh-schnell"), (cap("s6", 1), "nv-boom-kurz"), (st("s7"), "zaehler"), (cap("s7", 1), "kurve-hoch"), (st("s8"), "whoosh-weich"),
       (cap("s8", 1), "nv-pling-idee"), (st("s9"), "whoosh-schnell"), (cap("s9", 1), "nv-boom-kurz"), (st("s10"), "whoosh-weich"), (st("s11"), "swipe"), (cap("s11", 1), "stempel")]

if __name__ == "__main__":
    build(HERE, SZENEN, SFX)
