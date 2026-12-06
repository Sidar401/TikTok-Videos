#!/usr/bin/env python3
"""DEMO FORMAT-VIRAL (Nutzer 06.12.): Steuerzinsen, ~33 s, Analyse-Look nach Vorbild videos/anthropic-boersengang. Nicht posten."""
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent.parent / "scripts"))
from analyse_kit import (GELB, GRAU, GRUEN, KIT_CSS, KIT_JS, OR, ROT, balken, hand, kalender, karte, kit_assets, kreis, pfeil, stempel, ticker, zettel)  # noqa: E402
from glow_short import TEILEN_SVG, build, cta_szene, partikel, t, zeiten  # noqa: E402

kit_assets(HERE, [])
cap, st, en, DAUER = zeiten(HERE)

# 1 Hook ---------------------------------------------------------------
TICK = ticker("tk", [("STEUERZINSEN", OR), ("1,8 % ▶ 3,6 %", GRUEN), ("AB 2027", None), ("BUNDESRAT 18.12.", GELB)], 1190)
S1 = (KIT_CSS + t("h1", "Das Finanzamt", 450, 100) + t("h2", '<span class="box">ZAHLT DIR</span>', 590, 108) + t("h3", "3,6 %", 790, 250, "glow-g") + TICK
      + partikel("h-p", 540, 650, 26, (OR, GELB, "#fff"), 560))


def j1(a, d):
    return (KIT_JS + f' slam("#h1", {a}); slam("#h2", {a} + 0.25); flash({a} + 0.25, 0.6); burst("#h-p", {a} + 0.3); slam("#h3", {cap("s1", 1)});'
            f' tl.fromTo("#tk", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, {a} + 0.4); lauf("#tk", {a}, {d});')


# 2 heute 1,8 % -> 3,6 % ---------------------------------------------------
B2 = 1120
S2 = (karte("z-k", 90, 440, 900, 760, "Zinssatz pro Jahr", "Nachzahlung und Erstattung") + balken("z-a", 230, B2, 230, 230, GRAU, "1,8 %", "heute", 56)
      + balken("z-b", 620, B2, 230, 460, GRUEN, "3,6 %", "ab 2027", 56) + pfeil("z-pf", 360, 980, 600, 760, -0.3, GELB, 8)
      + hand("z-h", "2×!", 330, 700, 130, GELB, -8) + kreis("z-kr", 735, 600, 210, 70, GELB, 6))


def j2(a, d):
    return (f'pop("#z-k", {a}); wachs("#z-a", {cap("s2", 0)} + 0.4); pop("#z-a-o", {cap("s2", 0)} + 0.8); wachs("#z-b", {cap("s2", 1)}, 0.9); pop("#z-b-o", {cap("s2", 1)} + 0.8);'
            f' draw("#z-pf-p", {cap("s2", 2)}, 0.5); pop("#z-pf-k", {cap("s2", 2)} + 0.45); slam("#z-h", {cap("s2", 2)} + 0.4); draw("#z-kr-p", {cap("s2", 2)} + 0.9, 0.5);')


# 3 Teilen-CTA -------------------------------------------------------------
cta_html, cta_js = cta_szene("te", TEILEN_SVG, "Schick das jemandem,<br/>der Steuern zahlt!")

# 4 Beispiel 1.000 EUR ------------------------------------------------------
B4 = 1180
S4 = (karte("n-k", 70, 430, 940, 880, "1.000 € Nachzahlung", "Zinsen pro Jahr") + balken("n-a", 230, B4, 230, 180, GRAU, "18 €", "heute", 56)
      + balken("n-b", 620, B4, 230, 360, ROT, "36 €", "ab 2027", 56) + pfeil("n-pf", 360, 1050, 600, 800, -0.3, GELB, 8)
      + hand("n-h", "+ 18 €!", 320, 760, 110, GELB, -8) + kreis("n-kr", 735, 760, 200, 70, GELB, 6))


def j4(a, d):
    return (f'pop("#n-k", {a}); wachs("#n-b", {cap("s4", 2)}, 0.9); pop("#n-b-o", {cap("s4", 2)} + 0.8); wachs("#n-a", {cap("s4", 3)}, 0.7); pop("#n-a-o", {cap("s4", 3)} + 0.6);'
            f' draw("#n-pf-p", {cap("s4", 3)} + 0.7, 0.5); pop("#n-pf-k", {cap("s4", 3)} + 1.15); slam("#n-h", {cap("s4", 3)} + 1.0); draw("#n-kr-p", {cap("s4", 3)} + 1.4, 0.5);')


# 5 15 Monate ----------------------------------------------------------------
S5 = (t("m-z", "15", 470, 330, "glow-o") + t("m-u", "Monate", 840, 100) + kreis("m-kr", 540, 660, 320, 230, GELB, 8)
      + hand("m-h", "erst danach laufen Zinsen!", 540, 1070, 60, GELB, -3, True))


def j5(a, d):
    return (f'pop("#m-z", {cap("s5", 1)}); zaehl("#m-z", 0, 15, {cap("s5", 1)}, 0.9); pop("#m-u", {cap("s5", 1)} + 0.3); draw("#m-kr-p", {cap("s5", 2)}, 0.6); pop("#m-h", {cap("s5", 2)} + 0.7);')


# 6 Bundesrat 18.12. -----------------------------------------------------------
S6 = (kalender("kal", "DEZ", "18", 380, 470, 320, ROT, "Bundesrat") + stempel("kal-s", "NOCH OFFEN", 190, 920, OR, 80, -8)
      + hand("kal-h", "muss noch zustimmen", 540, 1110, 60, GELB, -3, True))


def j6(a, d):
    return f'pop("#kal", {a}); stempeln("#kal-s", {cap("s6", 1)} + 0.3); pop("#kal-h", {cap("s6", 1)} + 0.8);'


# 7 Hinweis (ganz am Ende) --------------------------------------------------
S7 = (zettel("hw-z", "Keine Anlage&shy;beratung –<br/>nur eine Erklärung", 200, 560, 680, 86, GELB, -3) + stempel("hw-s", "INFO", 640, 940, OR, 70, 12))


def j7(a, d):
    return (f'tl.fromTo("#hw-z", {{ y: -500, rotation: -20, opacity: 0 }}, {{ y: 0, rotation: -3, opacity: 1, duration: 0.5, ease: "back.out(1.4)" }}, {a});'
            f' stempeln("#hw-s", {cap("s7", 1)});')


SZENEN = [(0.0, st("s2"), S1, j1), (st("s2"), st("s3"), S2, j2), (st("s3"), st("s4"), cta_html, cta_js), (st("s4"), st("s5"), S4, j4),
          (st("s5"), st("s6"), S5, j5), (st("s6"), st("s7"), S6, j6), (st("s7"), DAUER, S7, j7)]

SFX = [(0.0, "bass-schlag"), (0.25, "nv-boom-kurz"), (cap("s1", 1), "nv-boom-kurz"), (st("s2"), "whoosh-weich"), (cap("s2", 1), "kurve-hoch"), (cap("s2", 2) + 0.4, "nv-pling-idee"),
       (st("s3"), "swipe"), (st("s4"), "whoosh-weich"), (cap("s4", 2), "kurve-hoch"), (cap("s4", 3) + 1.0, "nv-pling-idee"), (st("s5"), "zaehler"), (cap("s5", 2), "pop"),
       (st("s6"), "whoosh-weich"), (cap("s6", 1) + 0.3, "stempel"), (st("s7"), "swipe"), (cap("s7", 1), "stempel")]

if __name__ == "__main__":
    build(HERE, SZENEN, SFX)
