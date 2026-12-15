#!/usr/bin/env python3
"""FORMAT-VIRAL 15.12.2026: China-Autos (KBA Nov. 2026: BYD 7.681 (+90,8 %, 2,9 %) vor Tesla 6.292 (2,4 %), Gesamtmarkt 261.709, BEV 38,0 %, BYD 4.658 PHEV von 7.681, Leapmotor +199 %). Tempo 1.25."""
import sys
from pathlib import Path

HERE = Path(__file__).parent
W_ = HERE.parent.parent
sys.path.insert(0, str(W_ / "scripts"))
from analyse_kit import (donut, GELB, GRAU, GRUEN, KIT_CSS, KIT_JS, OR, ROT, balken, hand, icon_gross, kalender, karte, kasten, kit_assets, kreis, laufband_szene, linie, pfeil, raster, stempel, vergleich, zettel)  # noqa: E402
from glow_short import TEILEN_SVG, build, cta_szene, partikel, t, zeiten  # noqa: E402

kit_assets(HERE, [])
cap, st, en, DAUER = zeiten(HERE)

def karte_logo(id_, x, y, w, h, datei, glow):
    return (f'<div id="{id_}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;padding:26px 40px;border-radius:34px;background:#fff;box-shadow:0 0 50px {glow}66,0 20px 40px #000a;'
            f'display:flex;align-items:center;justify-content:center;z-index:3"><img src="assets/logos/{datei}" alt="" style="max-width:100%;max-height:100%;display:block"/></div>')


def quadrate(id_, n1, c1, c2, x=105, y=520, gr=150, ab=30):
    q = []
    for i in range(10):
        r, c = divmod(i, 5)
        f = c1 if i < n1 else c2
        q.append(f'<div class="q" style="position:absolute;left:{c * (gr + ab)}px;top:{r * (gr + ab)}px;width:{gr}px;height:{gr}px;border-radius:{gr * 0.22:.0f}px;background:{f};box-shadow:0 0 14px {f}88"></div>')
    return f'<div id="{id_}" style="position:absolute;left:{x}px;top:{y}px;z-index:3">{"".join(q)}</div>'


# 1 Hook
S1 = (KIT_CSS + karte_logo("c1", 80, 450, 420, 230, "byd.svg", GRUEN) + karte_logo("c2", 580, 450, 420, 230, "tesla-symbol.png", ROT) + t("h1", "&gt;", 700, 150, "glow-g") + hand("h-h", "im November", 540, 960, 80, GELB, -3, True)
      + stempel("h-s", "ÜBERHOLT", 280, 1060, GRUEN, 80, -6) + partikel("h-p", 540, 560, 22, (GRUEN, GELB, "#fff"), 560))


def j1(a, d):
    return KIT_JS + f' pop("#c1", {a}); pop("#c2", {cap("s1", 1)} - 0.3); slam("#h1", {cap("s1", 1)} + 0.1); burst("#h-p", {cap("s1", 1)} + 0.2); pop("#h-h", {cap("s1", 1)} + 0.5); stempeln("#h-s", {cap("s1", 2)} + 0.2);'


# 2 7.681 + 91 %
S2 = (icon_gross("a-i", "🚗", 0, 430, 200, GRUEN, True) + t("a-z", "7.681", 650, 230, "glow-g") + hand("a-h", "BYD-Neuwagen", 540, 930, 76, GELB, -3, True) + kasten("a-k", "+91 % zum Vorjahr", 140, 1020, 800, 140, GRUEN, 58, ""))


def j2(a, d):
    return f'pop("#a-i", {a}); slam("#a-z", {a} + 0.15); pop("#a-h", {cap("s2", 0)} + 0.6); pop("#a-k", {cap("s2", 1)} + 0.2);'


# 3 BYD vs Tesla Balken
B3 = 1090
S3 = (karte("b-k", 90, 440, 900, 720, "Neuzulassungen November", "Deutschland") + balken("b-a", 230, B3, 230, 400, GRUEN, "7.681", "BYD", 56) + balken("b-b", 620, B3, 230, 328, GRAU, "6.292", "Tesla", 56))


def j3(a, d):
    return f'pop("#b-k", {a}); wachs("#b-a", {a} + 0.2, 0.6); pop("#b-a-o", {a} + 0.7); wachs("#b-b", {cap("s3", 1)} - 0.4, 0.6); pop("#b-b-o", {cap("s3", 1)} + 0.2);'


# 4 Teilen
cta_html, cta_js = cta_szene("te", TEILEN_SVG, "Schick das jemandem,<br/>der noch nie ein<br/>China-Auto fuhr!")

# 5 Marktanteil > 6 %
S5 = (donut("d5", 540, 740, 230, [(0.065, ROT), (0.935, GRAU)], 90) + t("d5-z", "6 %+", 680, 130, "glow-r") + hand("d5-h", "Marktanteil China-Marken", 540, 1050, 62, GELB, -3, True))


def j5(a, d):
    return f'draw("#d5-0", {cap("s5", 1)}, 0.7); draw("#d5-1", {cap("s5", 1)} + 0.2, 0.9); slam("#d5-z", {cap("s5", 3)} - 0.4); pop("#d5-h", {cap("s5", 3)});'


# 6 Leapmotor +199 %
S6 = (kasten("l-k", "Leapmotor", 240, 450, 600, 150, OR, 66, "") + t("l-z", "+199 %", 680, 230, "glow-g") + hand("l-h", "auch MG legt zu", 540, 1000, 70, GELB, -3, True))


def j6(a, d):
    return f'pop("#l-k", {cap("s6", 0)} + 0.3); slam("#l-z", {cap("s6", 3)} - 0.5); pop("#l-h", {cap("s6", 0)} + 1.0);'


# 7 4 von 10 elektrisch
S7 = (quadrate("q7", 4, GRUEN, GRAU) + hand("q7-h", "4 von 10 rein elektrisch", 540, 960, 70, GELB, -3, True))


def j7(a, d):
    return f'tl.fromTo("#q7 .q", {{ scale: 0 }}, {{ scale: 1, duration: 0.3, stagger: 0.12, ease: "back.out(1.6)" }}, {a} + 0.3); pop("#q7-h", {cap("s7", 2)});'


# 8 BYD 6 von 10 PHEV
S8 = (kasten("y-k", "BYD", 340, 440, 400, 120, OR, 60, "") + quadrate("q8", 6, OR, GRUEN, y=600) + hand("q8-h", "6 von 10 Plug-in-Hybride", 540, 1040, 66, GELB, -3, True))


def j8(a, d):
    return f'pop("#y-k", {a}); tl.fromTo("#q8 .q", {{ scale: 0 }}, {{ scale: 1, duration: 0.3, stagger: 0.12, ease: "back.out(1.6)" }}, {cap("s8", 1)}); pop("#q8-h", {cap("s8", 2)});'


# 9 Förderung
S9 = (icon_gross("f-i", "🔌", 0, 430, 240, GRUEN, True) + kasten("f-k", "E-Auto-Förderung", 140, 720, 800, 150, GRUEN, 60, "") + hand("f-h", "seit 2026 wieder da", 540, 940, 72, GELB, -3, True))


def j9(a, d):
    return f'pop("#f-i", {a}); pop("#f-k", {cap("s9", 1)} - 0.3); pop("#f-h", {cap("s9", 3)} - 0.3);'


# 10 Hinweis
S10 = (zettel("hw-z", "Keine Anlage&shy;beratung –<br/>nur eine Erklärung", 200, 560, 680, 86, GELB, -3) + stempel("hw-s", "INFO", 640, 940, OR, 70, 12))


def j10(a, d):
    return (f'tl.fromTo("#hw-z", {{ y: -500, rotation: -20, opacity: 0 }}, {{ y: 0, rotation: -3, opacity: 1, duration: 0.5, ease: "back.out(1.4)" }}, {a});'
            f' stempeln("#hw-s", {cap("s10", 1)});')


SZENEN = [(0.0, st("s2"), S1, j1), (st("s2"), st("s3"), S2, j2), (st("s3"), st("s4"), S3, j3), (st("s4"), st("s5"), cta_html, cta_js), (st("s5"), st("s6"), S5, j5), (st("s6"), st("s7"), S6, j6),
          (st("s7"), st("s8"), S7, j7), (st("s8"), st("s9"), S8, j8), (st("s9"), st("s10"), S9, j9), (st("s10"), DAUER, S10, j10)]
SZENEN.append(laufband_szene([("BYD 7.681 > TESLA 6.292", GRUEN), ("BYD +91 % ZUM VORJAHR", GRUEN), ("CHINA-MARKEN > 6 % MARKTANTEIL", ROT), ("LEAPMOTOR +199 %", GRUEN), ("E-AUTOS 38 % DER NEUWAGEN", OR)], DAUER, top=1190, farbe=GRUEN))

SFX = [(0.0, "bass-schlag"), (cap("s1", 1) + 0.1, "nv-boom-kurz"), (cap("s1", 2) + 0.2, "stempel"), (st("s2"), "whoosh-weich"), (st("s2") + 0.15, "nv-boom-kurz"), (st("s3"), "whoosh-schnell"), (st("s4"), "swipe"), (st("s5"), "whoosh-weich"),
       (cap("s5", 3) - 0.4, "nv-boom-kurz"), (st("s6"), "whoosh-schnell"), (cap("s6", 3) - 0.5, "nv-boom-kurz"), (st("s7"), "whoosh-weich"), (st("s8"), "whoosh-schnell"), (st("s9"), "whoosh-weich"), (st("s10"), "swipe"), (cap("s10", 1), "stempel")]

if __name__ == "__main__":
    build(HERE, SZENEN, SFX)
