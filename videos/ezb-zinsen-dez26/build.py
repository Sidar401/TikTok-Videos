#!/usr/bin/env python3
"""FORMAT-VIRAL 18.12.2026 Mittag: EZB-Zinsentscheid 17.12.2026 (alle Leitzinsen +0,25, Einlagensatz 2,75 %, Hauptrefi 2,90 %, Spitzen 3,15 %, ab 23.12., dritte Erhoehung 2026, Energiepreise). Tempo 1.25."""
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


def notengrid(id_, pre, y1=470, y2=670, w=300, gap=30):
    out = []
    for i, n in enumerate(["5", "10", "20", "50", "100", "200"]):
        r, c = divmod(i, 3)
        out.append(f'<img class="nt" id="{id_}-{n}" src="assets/scheine/{pre}{n}.png" alt="" style="position:absolute;left:{60 + c * (w + gap)}px;top:{y1 if r == 0 else y2}px;width:{w}px;border-radius:8px;box-shadow:0 0 30px #ff8a1f66,0 10px 24px #000a;z-index:3"/>')
    return "".join(out)


def note(id_, datei, x, y, w, rot=0, glow="#ff8a1f"):
    return (f'<img id="{id_}" src="assets/scheine/{datei}" alt="" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;border-radius:10px;transform:rotate({rot}deg);'
            f'box-shadow:0 0 40px {glow}77,0 14px 30px #000a;z-index:3"/>')


def credit(id_):
    return f'<div id="{id_}" class="mono" style="position:absolute;left:0;width:1080px;text-align:center;top:1140px;font-size:28px;color:#ffffff99;z-index:5">Entwurf · Bild: EZB</div>'


def paar(p, f1, f2, l1, l2):
    return (note(p + "1", f1, 60, 450, 440, -3, "#2fd47a") + note(p + "2", f2, 580, 470, 440, 3, "#ff8a1f")
            + kasten(p + "k1", l1, 50, 800, 470, 130, GRUEN, 36, "") + kasten(p + "k2", l2, 560, 800, 470, 130, OR, 36, "") + credit(p + "c"))


# 1 Hook
S1 = (KIT_CSS + karte_logo("c1", 290, 430, 500, 170, "ezb.svg", ROT) + t("h1", "ZINSEN", 690, 160, "glow-r") + hand("h-h", "steigen!", 540, 940, 90, GELB, -3, True) + partikel("h-p", 540, 780, 22, (ROT, GELB, "#fff"), 560))


def j1(a, d):
    return KIT_JS + f' pop("#c1", {a}); slam("#h1", {cap("s1", 1)} - 0.3); flash({cap("s1", 1)} - 0.3, 0.4); burst("#h-p", {cap("s1", 1)} - 0.2); pop("#h-h", {cap("s1", 2)});'


# 2 2,50 -> 2,75
B2 = 1090
S2 = (karte("b-k", 90, 440, 900, 720, "Einlagensatz der EZB", "pro Jahr") + balken("b-a", 230, B2, 230, 400, GRAU, "2,50 %", "vorher", 56) + balken("b-b", 620, B2, 230, 440, ROT, "2,75 %", "ab 23.12.", 56)
      + stempel("b-s", "+0,25", 400, 560, ROT, 80, -8))


def j2(a, d):
    return f'pop("#b-k", {a}); wachs("#b-a", {a} + 0.3, 0.6); pop("#b-a-o", {a} + 0.9); wachs("#b-b", {cap("s2", 1)} - 0.5, 0.6); pop("#b-b-o", {cap("s2", 1)} + 0.1); stempeln("#b-s", {cap("s2", 1)} + 0.6);'


# 3 dritte Erhoehung
S3 = (icon_gross("c-i", "📈", 0, 430, 240, ROT, True) + kasten("c-k", "3. Erhöhung in 2026", 140, 720, 800, 150, ROT, 60, ""))


def j3(a, d):
    return f'pop("#c-i", {a}); pop("#c-k", {cap("s3", 1)} - 0.2);'


# 4 Teilen
cta_html, cta_js = cta_szene("te", TEILEN_SVG, "Schick das jemandem,<br/>der einen Kredit<br/>abbezahlt!")

# 5 Energiepreise
S5 = (icon_gross("e-i", "⚡", 0, 430, 240, OR, True) + kasten("e-k", "Hohe Energiepreise", 140, 720, 800, 150, OR, 62, "") + hand("e-h", "Inflation bleibt hartnäckig", 540, 940, 70, GELB, -3, True))


def j5(a, d):
    return f'pop("#e-i", {a}); pop("#e-k", {cap("s5", 2)} - 0.3); pop("#e-h", {cap("s5", 4)});'


# 6 ab 23.12.
S6 = (kalender("k6", "DEZ", "23", 290, 450, 500, OR, "gilt ab"))


def j6(a, d):
    return f'pop("#k6", {cap("s6", 1)} - 0.2);'


# 7 Sparer
S7 = (icon_gross("s-i", "🐷", 0, 430, 240, GRUEN, True) + kasten("s-k", "Tagesgeld", 140, 720, 800, 150, GRUEN, 62, "") + hand("s-h", "kann besser verzinst werden", 540, 940, 66, GELB, -3, True))


def j7(a, d):
    return f'pop("#s-i", {a}); pop("#s-k", {cap("s7", 1)} - 0.2); pop("#s-h", {cap("s7", 2)});'


# 8 Banken nicht automatisch
S8 = (icon_gross("n-i", "🏦", 0, 430, 240, OR, True) + kasten("n-k", "Banken", 240, 720, 600, 150, OR, 62, "") + stempel("n-s", "NICHT AUTOMATISCH", 100, 940, GELB, 64, -5))


def j8(a, d):
    return f'pop("#n-i", {a}); pop("#n-k", {a} + 0.4); stempeln("#n-s", {cap("s8", 1)} + 0.2);'


# 9 variable Kredite teurer
S9 = (icon_gross("v-i", "🏠", 0, 430, 240, ROT, True) + kasten("v-k", "Variabler Zins", 140, 720, 800, 150, ROT, 62, "") + hand("v-h", "tendenziell teurer", 540, 940, 76, GELB, -3, True))


def j9(a, d):
    return f'pop("#v-i", {a}); pop("#v-k", {cap("s9", 1)} - 0.2); pop("#v-h", {cap("s9", 2)} + 0.2);'


# 10 vergleichen
S10 = (icon_gross("p-i", "✅", 0, 430, 240, GRUEN, True) + kasten("p-k", "Zinsen vergleichen", 140, 720, 800, 150, GRUEN, 62, "") + hand("p-h", "Tagesgeld & Kredite", 540, 940, 72, GELB, -3, True))


def j10(a, d):
    return f'pop("#p-i", {a}); pop("#p-k", {cap("s10", 0)} + 0.6); pop("#p-h", {cap("s10", 2)});'


# 11 Hinweis
S11 = (zettel("hw-z", "Keine Anlage&shy;beratung –<br/>nur eine Erklärung", 200, 560, 680, 86, GELB, -3) + stempel("hw-s", "INFO", 640, 940, OR, 70, 12))


def j11(a, d):
    return (f'tl.fromTo("#hw-z", {{ y: -500, rotation: -20, opacity: 0 }}, {{ y: 0, rotation: -3, opacity: 1, duration: 0.5, ease: "back.out(1.4)" }}, {a});'
            f' stempeln("#hw-s", {cap("s11", 1)});')


FOLGE = [(S1, j1), (S2, j2), (S3, j3), (cta_html, cta_js), (S5, j5), (S6, j6), (S7, j7), (S8, j8), (S9, j9), (S10, j10), (S11, j11)]
SZENEN = []
for i, (h, j) in enumerate(FOLGE):
    a0 = 0.0 if i == 0 else st(f"s{i + 1}")
    a1 = DAUER if i == len(FOLGE) - 1 else st(f"s{i + 2}")
    SZENEN.append((a0, a1, h, j))
SZENEN.append(laufband_szene([("EZB: EINLAGENSATZ 2,50 → 2,75 %", ROT), ("HAUPTREFI 2,90 % · SPITZE 3,15 %", OR), ("GILT AB 23.12.", GELB), ("3. ERHÖHUNG 2026", ROT), ("KREDITE MIT VARIABLEM ZINS TEURER", ROT)], DAUER, top=1190, farbe=ROT))

SFX = [(0.0, "bass-schlag"), (cap("s1", 1) - 0.3, "nv-boom-kurz")] + [(st(f"s{i}"), "whoosh-weich" if i % 2 else "whoosh-schnell") for i in range(2, 12) if i != 4] + [(st("s4"), "swipe"), (cap("s2", 1) + 0.6, "stempel"), (cap("s8", 1) + 0.2, "stempel"), (cap("s11", 1), "stempel")]

if __name__ == "__main__":
    build(HERE, SZENEN, SFX)
