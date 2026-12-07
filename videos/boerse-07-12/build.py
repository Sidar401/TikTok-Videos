#!/usr/bin/env python3
"""FORMAT-VIRAL Börsenrückblick Mo 07.12.2026: Dax 25.799 (−0,45 %), Nvidia-Sorge, Nasdaq 100 −1,7 %, Dow −0,6 %, Infineon −3,5 %, Fed Mi 9.12. Laufband ganze Länge."""
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).parent
W_ = HERE.parent.parent
sys.path.insert(0, str(W_ / "scripts"))
from analyse_kit import (GELB, GRAU, GRUEN, KIT_CSS, KIT_JS, OR, ROT, balken, hand, kalender, karte, kasten, kit_assets, kreis, laufband_szene, logo_karte, pfeil, stempel, zettel)  # noqa: E402
from glow_short import TEILEN_SVG, build, cta_szene, partikel, t, zeiten  # noqa: E402

kit_assets(HERE, ["nvidia", "nasdaq", "infineon"])
shutil.copy(W_ / "brand/logos/fed.png", HERE / "assets/logos/fed.png")
cap, st, en, DAUER = zeiten(HERE)


def lpng(id_, name, x, y, w, h, **k):
    return logo_karte(id_, name, x, y, w, h, **k).replace(f"{name}.svg", f"{name}.png")


# 1 Hook
S1 = (KIT_CSS + t("h1", "BÖRSE HEUTE", 620, 124, "glow-o") + hand("h-h", "in 60 Sekunden", 540, 860, 90, GELB, -3, True) + partikel("h-p", 540, 700, 22, (OR, GELB, "#fff"), 560))


def j1(a, d):
    return KIT_JS + f' slam("#h1", {a} + 0.3); flash({a} + 0.3, 0.4); burst("#h-p", {a} + 0.4); pop("#h-h", {cap("s1", 2)});'


# 2 Dax
S2 = (hand("d-t", "Dax-Schlusskurs", 540, 470, 76, GELB, -3, True) + t("d-z", "25.799", 640, 170, "glow-r") + t("d-p", "−0,45 %", 860, 130, "glow-r") + kreis("d-kr", 540, 960, 330, 90, GELB, 6)
      + hand("d-h", "Punkte", 540, 1060, 70, GELB, -3, True))


def j2(a, d):
    return f'pop("#d-t", {a}); slam("#d-z", {cap("s2", 0)} + 0.5); slam("#d-p", {cap("s2", 1)} + 0.6); draw("#d-kr-p", {cap("s2", 2)}, 0.45); pop("#d-h", {cap("s2", 2)} + 0.5);'


# 3 Marke 26.000
S3 = (kasten("m-k", "Marke 26.000", 150, 480, 780, 190, OR, 76, "Vorwoche") + stempel("m-s", "GESCHEITERT", 250, 780, ROT, 80, -7) + hand("m-h", "knapp daneben", 540, 1020, 70, GELB, -3, True))


def j3(a, d):
    return f'pop("#m-k", {a}); stempeln("#m-s", {cap("s3", 1)}); pop("#m-h", {cap("s3", 1)} + 0.8);'


# 4 Nvidia
S4 = (logo_karte("n-l", "nvidia", 290, 460, 500, 260, pad=0.1) + stempel("n-s", "UNTER DRUCK", 240, 800, ROT, 78, -7) + hand("n-h", "wieder Sorge um Nvidia", 540, 1020, 62, GELB, -3, True))


def j4(a, d):
    return f'pop("#n-l", {a}); stempeln("#n-s", {cap("s4", 1)}); pop("#n-h", {cap("s4", 2)});'


# 5 Nasdaq / Dow
B5 = 1130
S5 = (karte("u-k", 90, 440, 900, 780, "USA zum Handelsende in Europa", "Veränderung") + balken("u-a", 230, B5, 230, 450, ROT, "−1,7 %", "Nasdaq 100", 56) + balken("u-b", 620, B5, 230, 160, ROT, "−0,6 %", "Dow Jones", 56))


def j5(a, d):
    return f'pop("#u-k", {a}); wachs("#u-a", {cap("s5", 0)} + 0.5, 0.8); pop("#u-a-o", {cap("s5", 2)} + 0.1); wachs("#u-b", {cap("s5", 3)}, 0.8); pop("#u-b-o", {cap("s5", 3)} + 0.7);'


# 6 Infineon
S6 = (logo_karte("i-l", "infineon", 290, 460, 500, 260, pad=0.12) + t("i-z", "−3,5 %", 900, 150, "glow-r") + hand("i-h", "Schlusslicht im Dax", 540, 1080, 70, GELB, -3, True))


def j6(a, d):
    return f'pop("#i-l", {a}); slam("#i-z", {cap("s6", 2)}); pop("#i-h", {cap("s6", 3)});'


# 7 Teilen
cta_html, cta_js = cta_szene("te", TEILEN_SVG, "Schick das jemandem,<br/>der sein Geld<br/>an der Börse hat!")

# 8 Fed
S8 = (lpng("f-fed", "fed", 100, 500, 320, 170, pad=0.1) + kalender("f-k", "DEZ", "9", 560, 480, 300, ROT, "Mittwoch") + stempel("f-s", "ZINSENTSCHEID", 200, 800, OR, 72, -6) + hand("f-h", "Mittwochabend", 540, 1000, 70, GELB, -3, True))


def j8(a, d):
    return f'pop("#f-fed", {a}); pop("#f-k", {cap("s8", 1)}); stempeln("#f-s", {cap("s8", 2)}); pop("#f-h", {cap("s8", 3)});'


# 9 Erwartung
S9 = (kasten("e-a", "Erwartet: kleine Erhöhung", 100, 470, 880, 190, OR, 52, "+0,25 Prozentpunkte") + kasten("e-b", "Wichtiger: Ausblick 2027", 100, 850, 880, 190, GRUEN, 52, "") + hand("e-h", "das bewegt die Börse", 540, 1090, 66, GELB, -3, True))


def j9(a, d):
    return f'pop("#e-a", {a}); pop("#e-b", {cap("s9", 2)}); pop("#e-h", {cap("s9", 3)} + 0.3);'


# 10 Hinweis
S10 = (zettel("hw-z", "Keine Anlage&shy;beratung –<br/>nur eine Erklärung", 200, 560, 680, 86, GELB, -3) + stempel("hw-s", "INFO", 640, 940, OR, 70, 12))


def j10(a, d):
    return (f'tl.fromTo("#hw-z", {{ y: -500, rotation: -20, opacity: 0 }}, {{ y: 0, rotation: -3, opacity: 1, duration: 0.5, ease: "back.out(1.4)" }}, {a});'
            f' stempeln("#hw-s", {cap("s10", 1)});')


SZENEN = [(0.0, st("s2"), S1, j1), (st("s2"), st("s3"), S2, j2), (st("s3"), st("s4"), S3, j3), (st("s4"), st("s5"), S4, j4), (st("s5"), st("s6"), S5, j5), (st("s6"), st("s7"), S6, j6),
          (st("s7"), st("s8"), cta_html, cta_js), (st("s8"), st("s9"), S8, j8), (st("s9"), st("s10"), S9, j9), (st("s10"), DAUER, S10, j10)]
SZENEN.append(laufband_szene([("DAX 25.799 ▼ −0,45 %", ROT), ("NASDAQ 100 −1,7 %", ROT), ("DOW −0,6 %", ROT), ("INFINEON −3,5 %", ROT), ("EUROSTOXX 50 −0,2 %", ROT), ("FED MI 9.12.", GELB)], DAUER, top=1190, farbe=ROT))

SFX = [(0.0, "bass-schlag"), (0.3, "nv-boom-kurz"), (st("s2"), "whoosh-weich"), (cap("s2", 1) + 0.6, "kurve-runter"), (st("s3"), "whoosh-schnell"), (cap("s3", 1), "stempel"),
       (st("s4"), "whoosh-weich"), (cap("s4", 1), "stempel"), (st("s5"), "whoosh-schnell"), (cap("s5", 0) + 0.5, "kurve-runter"), (st("s6"), "whoosh-weich"), (cap("s6", 2), "nv-boom-kurz"),
       (st("s7"), "swipe"), (st("s8"), "whoosh-schnell"), (cap("s8", 2), "stempel"), (st("s9"), "whoosh-weich"), (st("s10"), "swipe"), (cap("s10", 1), "stempel")]

if __name__ == "__main__":
    build(HERE, SZENEN, SFX)
