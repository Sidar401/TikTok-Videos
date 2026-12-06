#!/usr/bin/env python3
"""FORMAT-VIRAL: Bitcoin unter 50.000 $, Angst-Index Rekordtief (Sonntag 06.12.2026, für Mo 07.12. Mittag). Laufband über die GANZE Länge."""
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).parent
W_ = HERE.parent.parent
sys.path.insert(0, str(W_ / "scripts"))
from analyse_kit import (GELB, GRAU, GRUEN, KIT_CSS, KIT_JS, OR, ROT, balken, hand, kalender, karte, kasten, kit_assets, kreis, laufband_szene, logo_karte, pfeil, spanne, stempel, ticker, zettel)  # noqa: E402
from glow_short import TEILEN_SVG, build, cta_szene, partikel, t, zeiten  # noqa: E402

kit_assets(HERE, ["bitcoin", "nsa"])
shutil.copy(W_ / "brand/logos/fed.png", HERE / "assets/logos/fed.png")
cap, st, en, DAUER = zeiten(HERE)


def lpng(id_, name, x, y, w, h, **k):
    return logo_karte(id_, name, x, y, w, h, **k).replace(f"{name}.svg", f"{name}.png")


# 1 Hook
S1 = (KIT_CSS + logo_karte("h-bt", "bitcoin", 390, 430, 300, 300, pad=0.06).replace("max-width:100%;max-height:100%", "width:100%;height:100%;object-fit:contain") + t("h1", "&lt; 50.000 $", 770, 150, "glow-r") + hand("h-h", "Angst wie nie!", 540, 980, 84, GELB, -3, True)
      + partikel("h-p", 540, 800, 26, (ROT, GELB, "#fff"), 560))


def j1(a, d):
    return (KIT_JS + f' tl.fromTo("#h-bt", {{ y: 300, opacity: 0, rotation: 8 }}, {{ y: 0, opacity: 1, rotation: -2, duration: 0.45, ease: "back.out(1.7)" }}, {a} + 0.05);'
            f' slam("#h1", {a} + 1.0); flash({a} + 1.0, 0.5); burst("#h-p", {a} + 1.1); pop("#h-h", {cap("s1", 1)});')


# 2 vom Rekord 126.000 auf unter 50.000
B2 = 1130
S2 = (karte("r-k", 90, 440, 900, 780, "Bitcoin in Dollar", "Rekord vs. jetzt") + balken("r-a", 230, B2, 230, 470, GRAU, "126.000 $", "Rekord", 50) + balken("r-b", 620, B2, 230, 187, ROT, "&lt; 50.000 $", "jetzt", 50)
      + pfeil("r-pf", 400, 700, 640, 940, 0.3, GELB, 8) + hand("r-h", "− 60 %!", 700, 640, 110, GELB, 8) + kreis("r-kr", 735, 880, 200, 70, GELB, 6))


def j2(a, d):
    return (f'pop("#r-k", {a}); wachs("#r-a", {a} + 0.3, 0.8); pop("#r-a-o", {a} + 1.0); wachs("#r-b", {cap("s2", 1)}, 0.8); pop("#r-b-o", {cap("s2", 1)} + 0.7);'
            f' draw("#r-pf-p", {cap("s2", 1)} + 0.8, 0.45); pop("#r-pf-k", {cap("s2", 1)} + 1.2); slam("#r-h", {cap("s2", 1)} + 1.1); draw("#r-kr-p", {cap("s2", 1)} + 1.5, 0.45);')


# 3 Angst-Index
S3 = (karte("a-k", 90, 440, 900, 800, "Angst-Index Krypto", "0 = extreme Angst · 100 = extreme Gier") + spanne("a-s", 170, 740, 740, 0.0, 0.06, "", "", ROT) + '<div class="mono" style="position:absolute;left:170px;top:810px;font-size:44px;color:#fff;z-index:4">0 = Angst</div><div class="mono" style="position:absolute;left:560px;top:810px;width:350px;text-align:right;font-size:44px;color:#fff;z-index:4">100 = Gier</div>'
      + t("a-z", "unter 10", 900, 130, "glow-r") + hand("a-h", "Rekordtief!", 540, 1090, 76, GELB, -3, True))


def j3(a, d):
    return f'pop("#a-k", {a}); spann("#a-s", {a} + 0.3); slam("#a-z", {cap("s3", 1)}); pop("#a-h", {cap("s3", 1)} + 0.7);'


# 4 Teilen
cta_html, cta_js = cta_szene("te", TEILEN_SVG, "Schick das jemandem,<br/>der Bitcoin hat!")

# 5+6 Quantencomputer + NSA
S56 = (kasten("q-k", "Quantencomputer", 190, 470, 700, 190, OR, 62, "knacken Verschlüsselung?") + logo_karte("q-nsa", "nsa", 340, 720, 400, 200, pad=0.12)
       + stempel("q-s", "NSA MAHNT", 270, 960, ROT, 74, -8) + hand("q-h", "schnellere Umstellung", 540, 1130, 60, GELB, -3, True))


def j56(a, d):
    return (f'pop("#q-k", {a}); pop("#q-nsa", {st("s6")} + 0.1); stempeln("#q-s", {cap("s6", 1)}); pop("#q-h", {cap("s6", 1)} + 0.7);')


# 7 Fed
S7 = (lpng("f-fed", "fed", 100, 500, 320, 170, pad=0.1) + kalender("f-k", "DEZ", "9", 560, 480, 300, ROT, "Mittwoch") + stempel("f-s", "ZINSANGST", 270, 800, OR, 76, -6) + hand("f-h", "Fed-Entscheidung", 540, 990, 66, GELB, -3, True))


def j7(a, d):
    return f'pop("#f-fed", {a}); pop("#f-k", {cap("s7", 1)}); stempeln("#f-s", {cap("s7", 1)} + 0.5); pop("#f-h", {cap("s7", 1)} + 1.1);'


# 8 Liquidationen
S8 = (t("l-z", "3,65", 470, 300, "glow-r") + t("l-u", "Mrd. $ zwangsgeschlossen", 800, 66) + kreis("l-k", 540, 600, 360, 190, GELB, 8) + hand("l-h", "Wetten auf Kredit", 540, 1000, 70, GELB, -3, True))


def j8(a, d):
    return f'pop("#l-z", {cap("s8", 1)} - 0.3); slam("#l-z", {cap("s8", 1)} - 0.3); pop("#l-u", {cap("s8", 1)} + 0.4); draw("#l-k-p", {cap("s8", 1)} + 0.7, 0.5); pop("#l-h", {cap("s8", 1)} + 1.3);'


# 9 überverkauft, Erholung unsicher
S9 = (kasten("u-a", "Stark überverkauft", 150, 470, 780, 190, GRUEN, 56, "Analysten") + hand("u-ha", "Erholung möglich", 540, 690, 70, GRUEN, -3, True)
      + kasten("u-b", "Erholung sicher?", 150, 850, 780, 190, ROT, 56, "") + hand("u-hb", "nein!", 540, 1070, 80, ROT, -3, True))


def j9(a, d):
    return f'pop("#u-a", {a}); pop("#u-ha", {cap("s9", 0)} + 1.0); pop("#u-b", {cap("s9", 1)}); pop("#u-hb", {cap("s9", 1)} + 0.8);'


# 10 Hinweis (ganz am Ende)
S10 = (zettel("hw-z", "Keine Anlage&shy;beratung –<br/>nur eine Erklärung", 200, 560, 680, 86, GELB, -3) + stempel("hw-s", "INFO", 640, 940, OR, 70, 12))


def j10(a, d):
    return (f'tl.fromTo("#hw-z", {{ y: -500, rotation: -20, opacity: 0 }}, {{ y: 0, rotation: -3, opacity: 1, duration: 0.5, ease: "back.out(1.4)" }}, {a});'
            f' stempeln("#hw-s", {cap("s10", 1)});')


SZENEN = [(0.0, st("s2"), S1, j1), (st("s2"), st("s3"), S2, j2), (st("s3"), st("s4"), S3, j3), (st("s4"), st("s5"), cta_html, cta_js), (st("s5"), st("s7"), S56, j56),
          (st("s7"), st("s8"), S7, j7), (st("s8"), st("s9"), S8, j8), (st("s9"), st("s10"), S9, j9), (st("s10"), DAUER, S10, j10)]
# Laufband über die GANZE Länge (Nutzer 06.12.)
SZENEN.append(laufband_szene([("BITCOIN ▼ UNTER 50.000 $", ROT), ("ANGST-INDEX REKORDTIEF", ROT), ("−60 % VOM REKORD", ROT), ("FED MI 9.12.", GELB), ("NSA ▶ QUANTEN", OR)], DAUER, top=1190, farbe=ROT))

SFX = [(0.0, "bass-schlag"), (1.0, "nv-boom-kurz"), (st("s2"), "whoosh-weich"), (cap("s2", 1) + 1.1, "kurve-runter"), (st("s3"), "whoosh-schnell"), (cap("s3", 1), "nv-boom-kurz"),
       (st("s4"), "swipe"), (st("s5"), "whoosh-weich"), (cap("s6", 1), "stempel"), (st("s7"), "whoosh-schnell"), (cap("s7", 1) + 0.5, "stempel"), (st("s8"), "zaehler"),
       (cap("s8", 1) + 0.7, "kurve-runter"), (st("s9"), "whoosh-weich"), (cap("s9", 1), "falsch"), (st("s10"), "swipe"), (cap("s10", 1), "stempel")]

if __name__ == "__main__":
    build(HERE, SZENEN, SFX)
