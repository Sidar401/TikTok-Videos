#!/usr/bin/env python3
"""FORMAT-VIRAL 15.12.2026: neue Euro-Scheine (EZB-Rat 14.12.2026 waehlt Entwurf H Fluesse und Voegel, Atelier Regensburg, 10 Entwuerfe, Ausgabe Anfang 2030er, alte Scheine gueltig). Tempo 1.25."""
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


# 1 Hook
S1 = (KIT_CSS + karte_logo("c1", 290, 440, 500, 190, "ezb.svg", OR) + t("h1", "NEUE", 700, 150, "glow-o") + t("h2", "EURO-SCHEINE", 860, 100, "glow-o") + partikel("h-p", 540, 800, 22, (OR, GELB, "#fff"), 560))


def j1(a, d):
    return KIT_JS + f' pop("#c1", {a}); slam("#h1", {cap("s1", 1)} - 0.3); flash({cap("s1", 1)} - 0.3, 0.4); burst("#h-p", {cap("s1", 1)} - 0.2); slam("#h2", {cap("s1", 2)});'


# 2 Fluesse und Voegel
S2 = (icon_gross("a-i", "🐦", 0, 430, 240, GRUEN, True) + kasten("a-k", "Flüsse und Vögel", 140, 720, 800, 150, GRUEN, 62, "") + hand("a-h", "Atelier aus Regensburg", 540, 940, 70, GELB, -3, True))


def j2(a, d):
    return f'pop("#a-i", {a}); pop("#a-k", {cap("s2", 1)} - 0.3); pop("#a-h", {cap("s2", 3)});'


# 3 14. Dezember, 10 Entwuerfe
S3 = (kalender("j-k", "DEZ", "14", 290, 450, 500, OR, "Entscheidung") + hand("j-h", "aus 10 Entwürfen", 540, 1010, 76, GELB, -3, True))


def j3(a, d):
    return f'pop("#j-h", {cap("s3", 0)} + 0.2); pop("#j-k", {cap("s3", 2)} - 0.3);'


# 4 Teilen
cta_html, cta_js = cta_szene("te", TEILEN_SVG, "Schick das jemandem,<br/>der noch gern mit<br/>Bargeld bezahlt!")

# 5 Vorderseite Voegel
S5 = (icon_gross("v-i", "💶", 0, 430, 220, GRUEN, True) + kasten("v-k", "Eisvogel · 10 €", 140, 690, 800, 140, GRUEN, 58, "") + kasten("v-k2", "Weißstorch · 50 €", 140, 860, 800, 140, OR, 58, "") + hand("v-h", "Vorderseite", 540, 1030, 66, GELB, -3, True))


def j5(a, d):
    return f'pop("#v-i", {a}); pop("#v-h", {cap("s5", 1)} + 0.4); pop("#v-k", {cap("s5", 3)}); pop("#v-k2", {cap("s5", 4)} - 0.2);'


# 6 Rueckseite Gebaeude
S6 = (icon_gross("r-i", "🏛️", 0, 430, 240, OR, True) + kasten("r-k", "Rückseite: Gebäude", 140, 720, 800, 150, OR, 58, "") + hand("r-h", "EU-Institutionen", 540, 940, 70, GELB, -3, True))


def j6(a, d):
    return f'pop("#r-i", {a}); pop("#r-k", {cap("s6", 1)} - 0.2); pop("#r-h", {cap("s6", 3)});'


# 7 Ausgabe Anfang 2030er
S7 = (icon_gross("w-i", "⏳", 0, 430, 240, GELB, True) + kasten("w-k", "Anfang der 2030er", 140, 720, 800, 150, GELB, 62, "") + stempel("w-s", "JAHR OFFEN", 280, 940, ROT, 80, -6))


def j7(a, d):
    return f'pop("#w-i", {a}); pop("#w-k", {cap("s7", 2)} - 0.2); stempeln("#w-s", {cap("s7", 3)} - 0.2);'


# 8 alte Scheine gueltig
S8 = (icon_gross("g-i", "✅", 0, 430, 240, GRUEN, True) + kasten("g-k", "Alte Scheine gültig", 140, 720, 800, 150, GRUEN, 62, "") + hand("g-h", "gleicher Wert", 540, 940, 76, GELB, -3, True))


def j8(a, d):
    return f'pop("#g-i", {a}); pop("#g-k", {cap("s8", 0)} + 0.3); pop("#g-h", {cap("s8", 1)} + 0.3);'


# 9 nichts tun
S9 = (stempel("n-s", "NICHTS TUN", 210, 520, GRUEN, 100, -6) + kasten("n-k", "kein Umtausch nötig", 140, 780, 800, 150, GRUEN, 58, "") + icon_gross("n-i", "👍", 0, 980, 170, GRUEN, True))


def j9(a, d):
    return f'stempeln("#n-s", {a} + 0.2); pop("#n-k", {cap("s9", 1)}); pop("#n-i", {cap("s9", 1)} + 0.5);'


# 10 Hinweis
S10 = (zettel("hw-z", "Keine Anlage&shy;beratung –<br/>nur eine Erklärung", 200, 560, 680, 86, GELB, -3) + stempel("hw-s", "INFO", 640, 940, OR, 70, 12))


def j10(a, d):
    return (f'tl.fromTo("#hw-z", {{ y: -500, rotation: -20, opacity: 0 }}, {{ y: 0, rotation: -3, opacity: 1, duration: 0.5, ease: "back.out(1.4)" }}, {a});'
            f' stempeln("#hw-s", {cap("s10", 1)});')


SZENEN = [(0.0, st("s2"), S1, j1), (st("s2"), st("s3"), S2, j2), (st("s3"), st("s4"), S3, j3), (st("s4"), st("s5"), cta_html, cta_js), (st("s5"), st("s6"), S5, j5), (st("s6"), st("s7"), S6, j6),
          (st("s7"), st("s8"), S7, j7), (st("s8"), st("s9"), S8, j8), (st("s9"), st("s10"), S9, j9), (st("s10"), DAUER, S10, j10)]
SZENEN.append(laufband_szene([("NEUE EURO-SCHEINE: FLÜSSE UND VÖGEL", OR), ("ENTSCHEIDUNG AM 14.12.", GRUEN), ("10 ENTWÜRFE ZUR WAHL", GELB), ("AUSGABE: ANFANG 2030ER", ROT), ("ALTE SCHEINE BLEIBEN GÜLTIG", GRUEN)], DAUER, top=1190, farbe=OR))

SFX = [(0.0, "bass-schlag"), (cap("s1", 1) - 0.3, "nv-boom-kurz"), (st("s2"), "whoosh-weich"), (st("s3"), "whoosh-schnell"), (cap("s3", 2) - 0.3, "stempel"), (st("s4"), "swipe"), (st("s5"), "whoosh-weich"),
       (st("s6"), "whoosh-schnell"), (st("s7"), "whoosh-weich"), (cap("s7", 3) - 0.2, "stempel"), (st("s8"), "whoosh-schnell"), (st("s9"), "whoosh-weich"), (st("s9") + 0.2, "stempel"), (st("s10"), "swipe"), (cap("s10", 1), "stempel")]

if __name__ == "__main__":
    build(HERE, SZENEN, SFX)
