#!/usr/bin/env python3
"""DEMO FORMAT-VIRAL 4 (Nutzer 06.12.): Fed-Zinsentscheid 9.12., ~32 s, Original-Logos (Fed, Goldman Sachs, USA), Hook-Betonung. Nicht posten."""
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).parent
W_ = HERE.parent.parent
sys.path.insert(0, str(W_ / "scripts"))
from analyse_kit import (GELB, GRAU, GRUEN, KIT_CSS, KIT_JS, OR, ROT, balken, hand, kalender, karte, kasten, kit_assets, kreis, logo_karte, pfeil, spanne, stempel, ticker, zettel)  # noqa: E402
from glow_short import TEILEN_SVG, build, cta_szene, t, zeiten  # noqa: E402

kit_assets(HERE, ["goldman", "flagge-usa"])
shutil.copy(W_ / "brand/logos/fed.png", HERE / "assets/logos/fed.png")
cap, st, en, DAUER = zeiten(HERE)


def lpng(id_, name, x, y, w, h, **k):
    return logo_karte(id_, name, x, y, w, h, **k).replace(f"{name}.svg", f"{name}.png")


# 1 Hook
TICK = ticker("tk", [("FED", OR), ("9. DEZEMBER", GELB), ("3,75–4 %", None), ("▲ +0,25", ROT), ("ZINSEN", OR)], 1190, ROT)
S1 = (KIT_CSS + lpng("h-fed", "fed", 340, 450, 400, 190) + t("h1", '<span class="box">ZINSEN ▲</span>', 700, 130) + hand("h-h", "schon am Mittwoch!", 540, 940, 80, GELB, -3, True) + TICK)


def j1(a, d):
    return (KIT_JS + f' tl.fromTo("#h-fed", {{ y: 300, opacity: 0, rotation: 8 }}, {{ y: 0, opacity: 1, rotation: -2, duration: 0.45, ease: "back.out(1.7)" }}, {a} + 0.05);'
            f' slam("#h1", {cap("s1", 1)}); flash({cap("s1", 1)}, 0.6); pop("#h-h", {cap("s1", 1)} + 0.8);'
            f' tl.fromTo("#tk", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, {a} + 0.3); lauf("#tk", {a}, {d});')


# 2 Termin
S2 = (kalender("k2", "DEZ", "9", 380, 470, 320, ROT, "Fed-Sitzung") + stempel("k2s", "ENTSCHEIDUNG", 150, 920, OR, 78, -8) + hand("k2h", "14 Uhr US-Zeit", 540, 1110, 62, GELB, -3, True))


def j2(a, d):
    return f'pop("#k2", {a}); stempeln("#k2s", {cap("s2", 1)}); pop("#k2h", {cap("s2", 1)} + 0.6);'


# 3+4 heutiger Zins + erwartete Erhöhung
S34 = (karte("z-k", 90, 440, 900, 800, "Leitzins USA", "Zielspanne") + spanne("z-s", 170, 740, 740, 0.22, 0.78, "3,75 %", "4 %", OR)
       + t("z-z", "3,75 – 4 %", 900, 120, "glow-o") + pfeil("z-pf", 640, 1010, 800, 760, -0.3, GELB, 8) + t("z-p", "+ 0,25", 1060, 150, "glow-r") + hand("z-h", "Märkte rechnen damit", 540, 1210, 52, GELB, -2, True))


def j34(a, d):
    return (f'pop("#z-k", {a}); spann("#z-s", {a} + 0.4); slam("#z-z", {cap("s3", 1)}); draw("#z-pf-p", {st("s4")} + 0.3, 0.45); pop("#z-pf-k", {st("s4")} + 0.75);'
            f' slam("#z-p", {cap("s4", 1)}); pop("#z-h", {cap("s4", 1)} + 0.7);')


# 5 Teilen
cta_html, cta_js = cta_szene("te", TEILEN_SVG, "Schick das jemandem,<br/>der einen Kredit hat!")

# 6 danach 4 - 4,25
S6 = (karte("n-k", 90, 440, 900, 800, "Leitzins USA", "danach") + spanne("n-s", 170, 740, 740, 0.45, 0.8, "4 %", "4,25 %", ROT) + t("n-z", "4 – 4,25 %", 900, 130, "glow-r")
      + hand("n-h", "ein Schritt nach oben", 540, 1100, 60, GELB, -3, True) + kreis("n-kr", 540, 960, 400, 90, GELB, 7))


def j6(a, d):
    return f'pop("#n-k", {a}); spann("#n-s", {cap("s6", 1)} - 0.3); slam("#n-z", {cap("s6", 1)} + 0.4); draw("#n-kr-p", {cap("s6", 1)} + 1.0, 0.5); pop("#n-h", {cap("s6", 1)} + 1.5);'


# 7+8 schwache Jobzahlen
S78 = (logo_karte("j-us", "flagge-usa", 400, 450, 280, 170, pad=0.2) + kasten("j-k", "Jobzahlen", 190, 660, 700, 180, ROT, 64, "USA · November") + stempel("j-s", "SCHWACH", 330, 880, ROT, 70, -8)
       + t("j-z", "6.000", 1060, 190, "glow-r") + hand("j-h", "Stellen weg", 540, 1250, 60, GELB, -3, True))


def j78(a, d):
    return (f'pop("#j-us", {a}); pop("#j-k", {a} + 0.2); stempeln("#j-s", {cap("s7", 1)}); slam("#j-z", {st("s8")} + 0.3); zaehl("#j-z", 0, 6000, {st("s8")} + 0.3, 0.8, "");'
            f' pop("#j-h", {cap("s8", 1)} + 0.4);')


# 9 Goldman Sachs im März
S9 = (logo_karte("g-gs", "goldman", 390, 430, 300, 300, pad=0.05).replace("max-width:100%;max-height:100%", "width:100%;height:100%;object-fit:contain") + kalender("g-k", "MÄR", "2027", 340, 770, 400, GRUEN, "nächster Schritt") + hand("g-h", "erwartet Goldman Sachs", 540, 1190, 60, GELB, -3, True))


def j9(a, d):
    return f'pop("#g-gs", {a}); pop("#g-k", {cap("s9", 1)}); pop("#g-h", {cap("s9", 1)} + 0.7);'


# 10 Kredite teurer
S10 = (kasten("c-k", "Dein Kredit", 190, 520, 700, 200, OR, 70, "Zinsen") + t("c-z", "▲ teurer", 800, 150, "glow-r") + hand("c-h", "höhere Zinsen = höhere Raten", 540, 1050, 56, GELB, -3, True))


def j10(a, d):
    return f'pop("#c-k", {a}); slam("#c-z", {cap("s10", 1)}); pop("#c-h", {cap("s10", 1)} + 0.7);'


# 11 Hinweis (ganz am Ende)
S11 = (zettel("hw-z", "Keine Anlage&shy;beratung –<br/>nur eine Erklärung", 200, 560, 680, 86, GELB, -3) + stempel("hw-s", "INFO", 640, 940, OR, 70, 12))


def j11(a, d):
    return (f'tl.fromTo("#hw-z", {{ y: -500, rotation: -20, opacity: 0 }}, {{ y: 0, rotation: -3, opacity: 1, duration: 0.5, ease: "back.out(1.4)" }}, {a});'
            f' stempeln("#hw-s", {cap("s11", 1)});')


SZENEN = [(0.0, st("s2"), S1, j1), (st("s2"), st("s3"), S2, j2), (st("s3"), st("s5"), S34, j34), (st("s5"), st("s6"), cta_html, cta_js), (st("s6"), st("s7"), S6, j6),
          (st("s7"), st("s9"), S78, j78), (st("s9"), st("s10"), S9, j9), (st("s10"), st("s11"), S10, j10), (st("s11"), DAUER, S11, j11)]

SFX = [(0.0, "bass-schlag"), (cap("s1", 1), "nv-boom-kurz"), (st("s2"), "whoosh-weich"), (cap("s2", 1), "stempel"), (st("s3"), "whoosh-schnell"), (cap("s3", 1), "zaehler"),
       (st("s4") + 0.3, "kurve-hoch"), (cap("s4", 1), "nv-pling-idee"), (st("s5"), "swipe"), (st("s6"), "whoosh-schnell"), (cap("s6", 1) + 0.4, "nv-boom-kurz"),
       (st("s7"), "whoosh-weich"), (cap("s7", 1), "stempel"), (st("s8") + 0.3, "zaehler"), (st("s9"), "whoosh-weich"), (cap("s9", 1), "pop"), (st("s10"), "whoosh-schnell"),
       (cap("s10", 1), "kurve-hoch"), (st("s11"), "swipe"), (cap("s11", 1), "stempel")]

if __name__ == "__main__":
    build(HERE, SZENEN, SFX)
