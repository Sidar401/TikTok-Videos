#!/usr/bin/env python3
"""FORMAT-VIRAL: Vodafone Geld zurueck (OLG Duesseldorf 26.11.2026 Klausel unwirksam; vzbv-Sammelklage OLG Hamm; bis 200 EUR laut ARD; Anmeldung kostenlos). So 13.12.2026, Tempo 1.25."""
import sys
from pathlib import Path

HERE = Path(__file__).parent
W_ = HERE.parent.parent
sys.path.insert(0, str(W_ / "scripts"))
from analyse_kit import (GELB, GRAU, GRUEN, KIT_CSS, KIT_JS, OR, ROT, balken, hand, icon_gross, kalender, karte, kasten, kit_assets, kreis, laufband_szene, linie, pfeil, raster, stempel, vergleich, zettel)  # noqa: E402
from glow_short import TEILEN_SVG, build, cta_szene, partikel, t, zeiten  # noqa: E402

kit_assets(HERE, [])
cap, st, en, DAUER = zeiten(HERE)

LOGO = ('<div id="lg" style="position:absolute;left:290px;top:440px;width:500px;height:170px;padding:22px 40px;border-radius:34px;background:#fff;box-shadow:0 0 50px #ff303066,0 20px 40px #000a;'
        'display:flex;align-items:center;justify-content:center;z-index:3"><img src="assets/logos/vodafone.png" alt="" style="max-width:100%;max-height:100%;display:block"/></div>')

# 1 Hook
S1 = (KIT_CSS + LOGO + hand("h-b", "bis zu", 540, 660, 80, GELB, -3, True) + t("h1", "200 €", 750, 230, "glow-g") + kreis("h-kr", 540, 900, 440, 170, GELB, 7) + partikel("h-p", 540, 850, 22, (GRUEN, GELB, "#fff"), 560))


def j1(a, d):
    return KIT_JS + f' pop("#lg", {a}); pop("#h-b", {a} + 0.5); slam("#h1", {cap("s1", 1)} - 0.4); flash({cap("s1", 1)} - 0.4, 0.4); burst("#h-p", {cap("s1", 1)} - 0.3); draw("#h-kr-p", {cap("s1", 1)} + 0.2, 0.5);'


# 2 Klausel gekippt
S2 = (icon_gross("g-i", "⚖️", 0, 430, 240, OR, True) + kasten("g-k", "Preisklausel", 140, 720, 800, 150, OR, 62, "") + stempel("g-s", "UNWIRKSAM", 250, 940, ROT, 90, -6))


def j2(a, d):
    return f'pop("#g-i", {a}); pop("#g-k", {cap("s2", 1)} - 0.3); stempeln("#g-s", {cap("s2", 2)} + 0.1);'


# 3 +5 EUR
S3 = (kasten("b-k", "Festnetz & Kabel", 140, 450, 800, 150, GRUEN, 62, "") + t("b-z", "+5 €", 700, 230, "glow-r") + hand("b-h", "pro Monat", 540, 1020, 76, GELB, -3, True))


def j3(a, d):
    return f'pop("#b-k", {a}); slam("#b-z", {cap("s3", 3)} - 0.5); pop("#b-h", {cap("s3", 3)} + 0.2);'


# 4 Teilen
cta_html, cta_js = cta_szene("te", TEILEN_SVG, "Schick das jemandem,<br/>der Vodafone-Internet<br/>hat!")

# 5 nicht automatisch
S5 = (icon_gross("n-i", "💸", 0, 430, 240, GRUEN, True) + stempel("n-s", "NICHT AUTOMATISCH", 100, 760, ROT, 64, -5) + hand("n-h", "aufs Konto", 540, 1000, 76, GELB, -3, True))


def j5(a, d):
    return f'pop("#n-i", {a}); stempeln("#n-s", {cap("s5", 1)} + 0.1); pop("#n-h", {cap("s5", 2)} + 0.3);'


# 6 Klageregister
S6 = (icon_gross("k-i", "📝", 0, 430, 240, OR, True) + kasten("k-k", "Klageregister", 140, 720, 800, 150, OR, 62, "") + kasten("k-k2", "Bundesamt für Justiz", 140, 910, 800, 150, GRUEN, 54, ""))


def j6(a, d):
    return f'pop("#k-i", {a}); pop("#k-k", {cap("s6", 1)}); pop("#k-k2", {cap("s6", 2)} - 0.2);'


# 7 kostenlos
S7 = (t("o-z", "0 €", 470, 280, "glow-g") + hand("o-h", "kostenlos", 540, 840, 84, GELB, -3, True) + kasten("o-k", "keine Unterlagen", 140, 960, 800, 150, GRUEN, 58, ""))


def j7(a, d):
    return f'slam("#o-z", {a} + 0.1); pop("#o-h", {a} + 0.6); pop("#o-k", {cap("s7", 2)} - 0.2);'


# 8 Mobilfunk nicht dabei
S8 = (icon_gross("m-i", "📱", 0, 430, 240, OR, True) + kasten("m-k", "Mobilfunk", 140, 720, 800, 150, OR, 62, "") + stempel("m-s", "NICHT DABEI", 230, 940, ROT, 88, -6))


def j8(a, d):
    return f'pop("#m-i", {a}); pop("#m-k", {a} + 0.4); stempeln("#m-s", {cap("s8", 2)} + 0.1);'


# 9 Frist
S9 = (icon_gross("f-i", "⏳", 0, 430, 240, GELB, True) + kasten("f-k", "Frist hängt an der Verhandlung", 80, 720, 920, 160, GELB, 50, "") + hand("f-h", "nicht zu lange warten", 540, 990, 70, GELB, -3, True))


def j9(a, d):
    return f'pop("#f-i", {a}); pop("#f-k", {cap("s9", 1)} - 0.3); pop("#f-h", {cap("s9", 3)});'


# 10 Hinweis
S10 = (zettel("hw-z", "Keine Anlage&shy;beratung –<br/>nur eine Erklärung", 200, 560, 680, 86, GELB, -3) + stempel("hw-s", "INFO", 640, 940, OR, 70, 12))


def j10(a, d):
    return (f'tl.fromTo("#hw-z", {{ y: -500, rotation: -20, opacity: 0 }}, {{ y: 0, rotation: -3, opacity: 1, duration: 0.5, ease: "back.out(1.4)" }}, {a});'
            f' stempeln("#hw-s", {cap("s10", 1)});')


SZENEN = [(0.0, st("s2"), S1, j1), (st("s2"), st("s3"), S2, j2), (st("s3"), st("s4"), S3, j3), (st("s4"), st("s5"), cta_html, cta_js), (st("s5"), st("s6"), S5, j5), (st("s6"), st("s7"), S6, j6),
          (st("s7"), st("s8"), S7, j7), (st("s8"), st("s9"), S8, j8), (st("s9"), st("s10"), S9, j9), (st("s10"), DAUER, S10, j10)]
SZENEN.append(laufband_szene([("VODAFONE: BIS ZU 200 € ZURÜCK", GRUEN), ("PREISKLAUSEL GEKIPPT", OR), ("+5 € PRO MONAT SEIT 2023", ROT), ("ANMELDUNG KOSTENLOS", GRUEN), ("KEIN MOBILFUNK", ROT)], DAUER, top=1190, farbe=GRUEN))

SFX = [(0.0, "bass-schlag"), (cap("s1", 1) - 0.4, "nv-boom-kurz"), (st("s2"), "whoosh-weich"), (cap("s2", 2) + 0.1, "stempel"), (st("s3"), "whoosh-schnell"), (cap("s3", 3) - 0.5, "nv-boom-kurz"), (st("s4"), "swipe"), (st("s5"), "whoosh-weich"),
       (cap("s5", 1) + 0.1, "stempel"), (st("s6"), "whoosh-schnell"), (st("s7"), "whoosh-weich"), (st("s8"), "whoosh-schnell"), (cap("s8", 2) + 0.1, "stempel"), (st("s9"), "whoosh-weich"), (st("s10"), "swipe"), (cap("s10", 1), "stempel")]

if __name__ == "__main__":
    build(HERE, SZENEN, SFX)
