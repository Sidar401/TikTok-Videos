#!/usr/bin/env python3
"""FORMAT-VIRAL Faktencheck 18.12.2026: Ueberweisungen ueber 150 EUR werden blockiert? Falsch (CORRECTIV 30.11.2026, Mimikama); echt: Empfaengerueberpruefung seit Okt. 2025 (Name+IBAN, Ampel); VZ-Kritik. Tempo 1.25."""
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
S1 = (KIT_CSS + icon_gross("i1", "🏦", 0, 430, 250, ROT, True) + t("h1", "150 €", 710, 230, "glow-r") + hand("h-h", "gesperrt?!", 540, 1000, 88, GELB, -3, True) + partikel("h-p", 540, 800, 22, (ROT, GELB, "#fff"), 560))


def j1(a, d):
    return KIT_JS + f' pop("#i1", {a}); slam("#h1", {cap("s1", 2)} - 0.4); flash({cap("s1", 2)} - 0.4, 0.4); burst("#h-p", {cap("s1", 2)} - 0.3); pop("#h-h", {cap("s1", 2)} + 0.6);'


# 2 TikTok-Behauptung
S2 = (icon_gross("a-i", "📱", 0, 430, 240, OR, True) + kasten("a-k", "TikTok-Video", 140, 720, 800, 150, OR, 62, "") + hand("a-h", "Geld wird bei Verdacht gestoppt?", 540, 940, 62, GELB, -3, True))


def j2(a, d):
    return f'pop("#a-i", {a}); pop("#a-k", {a} + 0.4); pop("#a-h", {cap("s2", 2)} - 0.4);'


# 3 keine Grenze
S3 = (kasten("b-k", "150-Euro-Grenze", 140, 480, 800, 150, OR, 62, "") + stempel("b-s", "GIBT ES NICHT", 190, 720, ROT, 86, -5) + icon_gross("b-i", "✅", 0, 960, 170, GRUEN, True))


def j3(a, d):
    return f'pop("#b-k", {a} + 0.2); stempeln("#b-s", {cap("s3", 1)} - 0.2); pop("#b-i", {cap("s3", 2)});'


# 4 Teilen
cta_html, cta_js = cta_szene("te", TEILEN_SVG, "Schick das jemandem,<br/>der oft Geld<br/>überweist!")

# 5 Empfaengerueberpruefung
S5 = (icon_gross("e-i", "🔍", 0, 430, 240, GRUEN, True) + kasten("e-k", "Empfängerüberprüfung", 60, 720, 960, 150, GRUEN, 52, "") + hand("e-h", "seit Oktober 2025", 540, 940, 76, GELB, -3, True))


def j5(a, d):
    return f'pop("#e-i", {a}); pop("#e-h", {cap("s5", 1)} + 0.5); pop("#e-k", {cap("s5", 2)} - 0.2);'


# 6 Name + IBAN
S6 = vergleich("v6", "NAME", "Max<br/>Mustermann", "IBAN", "DE89<br/>•••• ••••", GRUEN, OR, 480, 380)


def j6(a, d):
    return f'pop("#v6-l", {cap("s6", 1)} - 0.3); pop("#v6-r", {cap("s6", 2)} - 0.2);'


# 7 Ampel
S7 = (icon_gross("m-i", "🚦", 0, 430, 260, GRUEN, True) + kasten("m-k", "Ampel im Online-Banking", 80, 740, 920, 150, OR, 54, "") + hand("m-h", "passt alles zusammen?", 540, 960, 70, GELB, -3, True))


def j7(a, d):
    return f'pop("#m-i", {cap("s7", 1)} - 0.3); pop("#m-k", {a} + 0.4); pop("#m-h", {cap("s7", 2)});'


# 8 Schutz, keine Sperre
S8 = (icon_gross("s-i", "🛡️", 0, 430, 240, GRUEN, True) + kasten("s-k", "Schutz vor Fehlern & Betrug", 60, 720, 960, 150, GRUEN, 50, "") + stempel("s-s", "KEINE BETRAGS-SPERRE", 70, 940, GRUEN, 52, -4))


def j8(a, d):
    return f'pop("#s-i", {a}); pop("#s-k", {cap("s8", 1)} - 0.2); stempeln("#s-s", {cap("s8", 3)} - 0.3);'


# 9 Kritik
S9 = (icon_gross("w-i", "⚠️", 0, 430, 240, OR, True) + kasten("w-k", "Zu viele Warnungen", 140, 720, 800, 150, OR, 62, "") + hand("w-h", "Kritik der Verbraucherzentrale", 540, 940, 64, GELB, -3, True))


def j9(a, d):
    return f'pop("#w-i", {a}); pop("#w-h", {a} + 0.4); pop("#w-k", {cap("s9", 1)});'


# 10 Hinweis
S10 = (zettel("hw-z", "Keine Anlage&shy;beratung –<br/>nur eine Erklärung", 200, 560, 680, 86, GELB, -3) + stempel("hw-s", "INFO", 640, 940, OR, 70, 12))


def j10(a, d):
    return (f'tl.fromTo("#hw-z", {{ y: -500, rotation: -20, opacity: 0 }}, {{ y: 0, rotation: -3, opacity: 1, duration: 0.5, ease: "back.out(1.4)" }}, {a});'
            f' stempeln("#hw-s", {cap("s10", 1)});')


FOLGE = [(S1, j1), (S2, j2), (S3, j3), (cta_html, cta_js), (S5, j5), (S6, j6), (S7, j7), (S8, j8), (S9, j9), (S10, j10)]
SZENEN = []
for i, (h, j) in enumerate(FOLGE):
    a0 = 0.0 if i == 0 else st(f"s{i + 1}")
    a1 = DAUER if i == len(FOLGE) - 1 else st(f"s{i + 2}")
    SZENEN.append((a0, a1, h, j))
SZENEN.append(laufband_szene([("KEINE 150-€-GRENZE FÜR ÜBERWEISUNGEN", GRUEN), ("CORRECTIV: FALSCH", ROT), ("EMPFÄNGERÜBERPRÜFUNG SEIT OKT. 2025", OR), ("NAME + IBAN-ABGLEICH", GELB), ("AMPEL IM ONLINE-BANKING", GRUEN)], DAUER, top=1190, farbe=GRUEN))

SFX = [(0.0, "bass-schlag"), (cap("s1", 2) - 0.4, "nv-boom-kurz")] + [(st(f"s{i}"), "whoosh-weich" if i % 2 else "whoosh-schnell") for i in range(2, 11) if i != 4] + [(st("s4"), "swipe"), (cap("s3", 1) - 0.2, "stempel"), (cap("s8", 3) - 0.3, "stempel"), (cap("s10", 1), "stempel")]

if __name__ == "__main__":
    build(HERE, SZENEN, SFX)
