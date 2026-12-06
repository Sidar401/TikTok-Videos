#!/usr/bin/env python3
"""FORMAT-VIRAL: Wochenvorschau 07.–11.12.2026 (Fed 9.12., US-Inflation + Huang 10.12., Nvidia-Bericht). Sonntag 06.12.2026."""
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).parent
W_ = HERE.parent.parent
sys.path.insert(0, str(W_ / "scripts"))
from analyse_kit import (GELB, GRAU, GRUEN, KIT_CSS, KIT_JS, OR, ROT, hand, kalender, karte, kasten, kit_assets, kreis, logo_karte, pfeil, spanne, stempel, ticker, zettel)  # noqa: E402
from glow_short import TEILEN_SVG, build, cta_szene, t, zeiten  # noqa: E402

kit_assets(HERE, ["nvidia", "flagge-usa"])
shutil.copy(W_ / "brand/logos/fed.png", HERE / "assets/logos/fed.png")
cap, st, en, DAUER = zeiten(HERE)


def lpng(id_, name, x, y, w, h, **k):
    return logo_karte(id_, name, x, y, w, h, **k).replace(f"{name}.svg", f"{name}.png")


# 1 Hook
TICK = ticker("tk", [("FED", OR), ("MI 9.12. 20 UHR", GELB), ("3,75–4 %", None), ("▲ +0,25", ROT), ("US-INFLATION DO", None)], 1190, ROT)
S1 = (KIT_CSS + lpng("h-fed", "fed", 340, 450, 400, 190) + t("h1", '<span class="box">ZINSEN ▲</span>', 700, 130) + hand("h-h", "diese Woche!", 540, 940, 84, GELB, -3, True) + TICK)


def j1(a, d):
    return (KIT_JS + f' tl.fromTo("#h-fed", {{ y: 300, opacity: 0, rotation: 8 }}, {{ y: 0, opacity: 1, rotation: -2, duration: 0.45, ease: "back.out(1.7)" }}, {a} + 0.05);'
            f' slam("#h1", {cap("s1", 1)}); flash({cap("s1", 1)}, 0.6); pop("#h-h", {cap("s1", 1)} + 0.8);'
            f' tl.fromTo("#tk", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, {a} + 0.3); lauf("#tk", {a}, {d});')


# 2 Mittwoch 9.12. 20 Uhr
S2 = (kalender("k2", "DEZ", "9", 380, 470, 320, ROT, "Mittwoch") + stempel("k2s", "20 UHR", 330, 920, OR, 84, -8) + hand("k2h", "Fed-Entscheidung", 540, 1110, 66, GELB, -3, True))


def j2(a, d):
    return f'pop("#k2", {a}); stempeln("#k2s", {cap("s2", 1)}); pop("#k2h", {cap("s2", 1)} + 0.6);'


# 3 93 Ökonomen
S3 = (t("o-z", "0", 470, 340, "glow-o") + t("o-u", "von 93 Ökonomen", 820, 80) + kreis("o-k", 540, 640, 360, 230, GELB, 8) + hand("o-h", "erwarten + 0,25", 540, 1000, 76, GELB, -3, True)
      + hand("o-q", "Reuters-Umfrage", 540, 1120, 50, GRAU, -2, True))


def j3(a, d):
    return (f'pop("#o-z", {a}); zaehl("#o-z", 0, 93, {a} + 0.1, 1.2); pop("#o-u", {a} + 0.6); draw("#o-k-p", {cap("s3", 1)}, 0.5); pop("#o-h", {cap("s3", 1)} + 0.6); pop("#o-q", {cap("s3", 1)} + 1.1);')


# 4 4 - 4,25 %
S4 = (karte("n-k", 90, 440, 900, 800, "Leitzins USA", "danach") + spanne("n-s", 170, 740, 740, 0.45, 0.8, "4 %", "4,25 %", ROT) + t("n-z", "4 – 4,25 %", 900, 130, "glow-r")
      + hand("n-h", "heute 3,75 – 4 %", 540, 1100, 60, GELB, -3, True))


def j4(a, d):
    return f'pop("#n-k", {a}); spann("#n-s", {a} + 0.3); slam("#n-z", {cap("s4", 1)}); pop("#n-h", {cap("s4", 1)} + 0.8);'


# 5 Teilen
cta_html, cta_js = cta_szene("te", TEILEN_SVG, "Schick das jemandem,<br/>der Aktien hat!")

# 6 Donnerstag US-Inflation
S6 = (kalender("d10", "DEZ", "10", 380, 470, 320, ROT, "Donnerstag") + stempel("d-s", "US-INFLATION", 230, 920, OR, 70, -8) + hand("d-h", "Preise im November", 540, 1110, 66, GELB, -3, True))


def j6(a, d):
    return f'pop("#d10", {a}); stempeln("#d-s", {cap("s6", 2)}); pop("#d-h", {cap("s6", 2)} + 0.7);'


# 7 Huang vor dem Geheimdienstausschuss
S7 = (kalender("d7k", "DEZ", "10", 100, 520, 300, ROT, "Huang") + logo_karte("d7nv", "nvidia", 450, 490, 540, 160, pad=0.16)
      + kasten("d7g", "Geheimdienst-<br/>ausschuss", 450, 690, 540, 240, ROT, 50, "US-Repräsentantenhaus") + hand("d7h", "hinter verschlossenen Türen", 540, 1030, 60, GELB, -3, True))


def j7(a, d):
    return f'pop("#d7k", {a}); pop("#d7nv", {a} + 0.3); pop("#d7g", {cap("s7", 1)}); pop("#d7h", {cap("s7", 2)});'


# 8 Nvidia-Bericht
S8 = (kalender("k8", "DEZ", "9", 100, 520, 300, OR, "bis etwa") + logo_karte("b-nv", "nvidia", 450, 540, 500, 170, pad=0.16) + kasten("b-b", "Quartalsbericht", 450, 740, 540, 170, GRUEN, 48, "soll kommen")
      + hand("b-h", "dann sehen Anleger mehr", 540, 1010, 60, GELB, -3, True))


def j8(a, d):
    return f'pop("#k8", {a}); pop("#b-nv", {a} + 0.3); pop("#b-b", {cap("s8", 1)}); pop("#b-h", {cap("s8", 1)} + 0.8);'


# 9 Dax
S9 = (t("x-z", "25.000", 470, 230, "glow-g") + t("x-u", "Punkte", 730, 80) + hand("x-h", "Dax-Schluss am Freitag", 540, 900, 70, GELB, -3, True) + kreis("x-k", 540, 590, 420, 130, GELB, 7))


def j9(a, d):
    return f'pop("#x-z", {a}); zaehl("#x-z", 25000, 25917, {a} + 0.2, 1.3); pop("#x-u", {a} + 0.4); draw("#x-k-p", {cap("s9", 1)}, 0.5); pop("#x-h", {cap("s9", 1)} + 0.5);'


# 10 Hinweis (ganz am Ende)
S10 = (zettel("hw-z", "Keine Anlage&shy;beratung –<br/>nur eine Erklärung", 200, 560, 680, 86, GELB, -3) + stempel("hw-s", "INFO", 640, 940, OR, 70, 12))


def j10(a, d):
    return (f'tl.fromTo("#hw-z", {{ y: -500, rotation: -20, opacity: 0 }}, {{ y: 0, rotation: -3, opacity: 1, duration: 0.5, ease: "back.out(1.4)" }}, {a});'
            f' stempeln("#hw-s", {cap("s10", 1)});')


SZENEN = [(0.0, st("s2"), S1, j1), (st("s2"), st("s3"), S2, j2), (st("s3"), st("s4"), S3, j3), (st("s4"), st("s5"), S4, j4), (st("s5"), st("s6"), cta_html, cta_js),
          (st("s6"), st("s7"), S6, j6), (st("s7"), st("s8"), S7, j7), (st("s8"), st("s9"), S8, j8), (st("s9"), st("s10"), S9, j9), (st("s10"), DAUER, S10, j10)]

SFX = [(0.0, "bass-schlag"), (cap("s1", 1), "nv-boom-kurz"), (st("s2"), "whoosh-weich"), (cap("s2", 1), "stempel"), (st("s3"), "zaehler"), (cap("s3", 1) + 0.6, "nv-pling-idee"),
       (st("s4"), "whoosh-schnell"), (cap("s4", 1), "kurve-hoch"), (st("s5"), "swipe"), (st("s6"), "whoosh-weich"), (cap("s6", 2), "stempel"), (st("s7"), "pop"),
       (st("s8"), "whoosh-schnell"), (cap("s8", 1), "pop"), (st("s9"), "zaehler"), (st("s10"), "swipe"), (cap("s10", 1), "stempel")]

if __name__ == "__main__":
    build(HERE, SZENEN, SFX)
