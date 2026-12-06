#!/usr/bin/env python3
"""DEMO FORMAT-VIRAL v2 (Nutzer 06.12.): Steuerzinsen, ~37 s, 12 kurze Sätze (je ~2,5–3 s), mehr Grafikwechsel. Nicht posten."""
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent.parent / "scripts"))
from analyse_kit import (GELB, GRAU, GRUEN, KIT_CSS, KIT_JS, OR, ROT, balken, hand, kalender, karte, kasten, kit_assets, kreis, pfeil, stempel, ticker, zettel)  # noqa: E402
from glow_short import TEILEN_SVG, build, cta_szene, partikel, t, zeiten  # noqa: E402

kit_assets(HERE, [])
cap, st, en, DAUER = zeiten(HERE)

# 1 Hook
TICK = ticker("tk", [("STEUERZINSEN", OR), ("1,8 % ▶ 3,6 %", GRUEN), ("AB 2027", None), ("BUNDESRAT 18.12.", GELB)], 1190)
S1 = (KIT_CSS + t("h1", "Das Finanzamt", 450, 100) + t("h2", '<span class="box">ZAHLT DIR</span>', 590, 108) + t("h3", "3,6 %", 790, 250, "glow-g") + TICK
      + partikel("h-p", 540, 650, 26, (OR, GELB, "#fff"), 560))


def j1(a, d):
    return (KIT_JS + f' slam("#h1", {a}); slam("#h2", {a} + 0.2); flash({a} + 0.2, 0.6); burst("#h-p", {a} + 0.25); slam("#h3", {cap("s1", 1)});'
            f' tl.fromTo("#tk", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, {a} + 0.3); lauf("#tk", {a}, {d});')


# 2 Finanzamt <-> Du
S2 = (kasten("f-a", "FINANZAMT", 60, 520, 400, 190, OR, 48) + kasten("f-b", "DU", 620, 520, 400, 190, GRUEN, 70)
      + pfeil("f-p1", 470, 570, 610, 570, 0.15, GRUEN, 9) + pfeil("f-p2", 610, 670, 470, 670, 0.15, ROT, 9)
      + hand("f-h", "Zinsen in BEIDE Richtungen", 540, 800, 66, GELB, -3, True))


def j2(a, d):
    return (f'pop("#f-a", {a}); draw("#f-p1-p", {a} + 0.15, 0.3); pop("#f-p1-k", {a} + 0.4); pop("#f-b", {a} + 0.3); draw("#f-p2-p", {a} + 0.6, 0.3); pop("#f-p2-k", {a} + 0.85);'
            f' pop("#f-h", {a} + 0.9);')


# 3+4 heute 1,8 -> doppelt 3,6
B3 = 1120
S34 = (karte("z-k", 90, 440, 900, 760, "Zinssatz pro Jahr", "Nachzahlung und Erstattung") + balken("z-a", 230, B3, 230, 230, GRAU, "1,8 %", "heute", 56)
       + balken("z-b", 620, B3, 230, 460, GRUEN, "3,6 %", "ab 2027", 56) + pfeil("z-pf", 360, 980, 600, 760, -0.3, GELB, 8)
       + hand("z-h", "2×!", 330, 700, 130, GELB, -8) + kreis("z-kr", 735, 600, 210, 70, GELB, 6))


def j34(a, d):
    return (f'pop("#z-k", {a}); wachs("#z-a", {a} + 0.3); pop("#z-a-o", {a} + 0.7); wachs("#z-b", {st("s4")}, 0.8); pop("#z-b-o", {st("s4")} + 0.7);'
            f' draw("#z-pf-p", {cap("s4", 0)} + 1.0, 0.45); pop("#z-pf-k", {cap("s4", 0)} + 1.4); slam("#z-h", {cap("s4", 0)} + 1.2); draw("#z-kr-p", {cap("s4", 0)} + 1.6, 0.45);')


# 5 Teilen
cta_html, cta_js = cta_szene("te", TEILEN_SVG, "Schick das jemandem,<br/>der Steuern zahlt!")

# 6 1.000 EUR
S6 = (t("w-z", "0 €", 500, 280, "glow-o") + t("w-u", "Nachzahlung", 820, 100) + kreis("w-kr", 540, 640, 400, 230, GELB, 8)
      + hand("w-h", "ans Finanzamt", 540, 1020, 70, GELB, -3, True))


def j6(a, d):
    return (f'pop("#w-z", {cap("s6", 1)}); zaehl("#w-z", 0, 1000, {cap("s6", 1)}, 0.9, " €"); pop("#w-u", {cap("s6", 1)} + 0.3); draw("#w-kr-p", {cap("s6", 1)} + 0.7, 0.5);'
            f' pop("#w-h", {cap("s6", 1)} + 1.1);')


# 7+8 18 EUR -> 36 EUR
B7 = 1180
S78 = (karte("n-k", 70, 430, 940, 880, "Zinsen auf 1.000 € / Jahr", "Nachzahlung") + balken("n-a", 230, B7, 230, 180, GRAU, "18 €", "heute", 56)
       + balken("n-b", 620, B7, 230, 360, ROT, "36 €", "künftig", 56) + pfeil("n-pf", 360, 1050, 600, 800, -0.3, GELB, 8)
       + hand("n-h", "+ 18 €!", 320, 760, 110, GELB, -8) + kreis("n-kr", 735, 760, 200, 70, GELB, 6))


def j78(a, d):
    return (f'pop("#n-k", {a}); wachs("#n-a", {cap("s7", 1)}, 0.7); pop("#n-a-o", {cap("s7", 1)} + 0.6); wachs("#n-b", {st("s8")} + 0.2, 0.8); pop("#n-b-o", {st("s8")} + 0.9);'
            f' draw("#n-pf-p", {cap("s8", 0)} + 1.0, 0.45); pop("#n-pf-k", {cap("s8", 0)} + 1.4); slam("#n-h", {cap("s8", 0)} + 1.2); draw("#n-kr-p", {cap("s8", 0)} + 1.5, 0.45);')


# 9 15 Monate
S9 = (t("m-z", "15", 470, 330, "glow-o") + t("m-u", "Monate", 840, 100) + kreis("m-kr", 540, 660, 320, 230, GELB, 8)
      + hand("m-h", "erst DANACH laufen Zinsen", 540, 1070, 60, GELB, -3, True))


def j9(a, d):
    return (f'pop("#m-z", {cap("s9", 1)}); zaehl("#m-z", 0, 15, {cap("s9", 1)}, 0.8); pop("#m-u", {cap("s9", 1)} + 0.3); draw("#m-kr-p", {cap("s9", 1)} + 0.6, 0.5); pop("#m-h", {cap("s9", 1)} + 1.0);')


# 10 April 2027
S10 = (kalender("ap", "APR", "2027", 340, 470, 400, GRUEN, "Zinsstart") + hand("ap-h1", "Steuerjahr 2025", 300, 950, 66, GELB, -4, True)
       + pfeil("ap-pf", 380, 1010, 520, 840, -0.3, GELB, 8) + stempel("ap-s", "AB 1. APRIL", 560, 1040, GRUEN, 56, -6))


def j10(a, d):
    return (f'pop("#ap", {a}); pop("#ap-h1", {a} + 0.9); draw("#ap-pf-p", {a} + 1.2, 0.45); pop("#ap-pf-k", {a} + 1.6); stempeln("#ap-s", {cap("s10", 1)} + 0.4);')


# 11 Bundesrat 18.12.
S11 = (kalender("kal", "DEZ", "18", 380, 470, 320, ROT, "Bundesrat") + stempel("kal-s", "NOCH OFFEN", 190, 920, OR, 80, -8)
       + hand("kal-h", "muss noch zustimmen", 540, 1110, 60, GELB, -3, True))


def j11(a, d):
    return f'pop("#kal", {a}); pop("#kal-h", {cap("s11", 1)}); stempeln("#kal-s", {cap("s11", 1)} + 0.8);'


# 12 Hinweis (ganz am Ende)
S12 = (zettel("hw-z", "Keine Anlage&shy;beratung –<br/>nur eine Erklärung", 200, 560, 680, 86, GELB, -3) + stempel("hw-s", "INFO", 640, 940, OR, 70, 12))


def j12(a, d):
    return (f'tl.fromTo("#hw-z", {{ y: -500, rotation: -20, opacity: 0 }}, {{ y: 0, rotation: -3, opacity: 1, duration: 0.5, ease: "back.out(1.4)" }}, {a});'
            f' stempeln("#hw-s", {cap("s12", 1)});')


SZENEN = [(0.0, st("s2"), S1, j1), (st("s2"), st("s3"), S2, j2), (st("s3"), st("s5"), S34, j34), (st("s5"), st("s6"), cta_html, cta_js),
          (st("s6"), st("s7"), S6, j6), (st("s7"), st("s9"), S78, j78), (st("s9"), st("s10"), S9, j9), (st("s10"), st("s11"), S10, j10),
          (st("s11"), st("s12"), S11, j11), (st("s12"), DAUER, S12, j12)]

SFX = [(0.0, "bass-schlag"), (0.25, "nv-boom-kurz"), (cap("s1", 1), "nv-boom-kurz"), (st("s2"), "whoosh-schnell"), (st("s2") + 0.6, "pop"),
       (st("s3"), "whoosh-weich"), (st("s4"), "kurve-hoch"), (cap("s4", 0) + 1.2, "nv-pling-idee"), (st("s5"), "swipe"),
       (st("s6"), "whoosh-schnell"), (cap("s6", 1), "zaehler"), (st("s7"), "whoosh-weich"), (st("s8") + 0.2, "kurve-hoch"), (cap("s8", 0) + 1.2, "nv-pling-idee"),
       (st("s9"), "whoosh-schnell"), (cap("s9", 1), "zaehler"), (st("s10"), "whoosh-weich"), (cap("s10", 1) + 0.4, "stempel"),
       (st("s11"), "whoosh-schnell"), (cap("s11", 1) + 0.8, "stempel"), (st("s12"), "swipe"), (cap("s12", 1), "stempel")]

if __name__ == "__main__":
    build(HERE, SZENEN, SFX)
