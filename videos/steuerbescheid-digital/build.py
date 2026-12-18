#!/usr/bin/env python3
"""FORMAT-VIRAL 19.12.2026 Mittag: Steuerbescheid ab 1.1.2027 elektronisch (ELSTER-Nutzer, ohne Einwilligung, Postversand beantragbar, Einspruchsfrist ab Bereitstellung in der Regel, ohne ELSTER-Konto Brief, Mails mit Link/Anhang verdaechtig). Tempo 1.25."""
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
S1 = (KIT_CSS + icon_gross("i1", "📭", 0, 430, 250, ROT, True) + t("h1", "DIGITAL", 710, 190, "glow-o") + hand("h-h", "statt Post vom Finanzamt", 540, 960, 70, GELB, -3, True) + partikel("h-p", 540, 800, 22, (OR, GELB, "#fff"), 560))


def j1(a, d):
    return KIT_JS + f' pop("#i1", {a}); slam("#h1", {cap("s1", 1)} - 0.3); flash({cap("s1", 1)} - 0.3, 0.4); burst("#h-p", {cap("s1", 1)} - 0.2); pop("#h-h", {cap("s1", 3)});'


# 2 ab 2027 ELSTER
S2 = (kalender("k2", "AB", "2027", 290, 450, 500, OR, "") + kasten("k2-k", "bei ELSTER-Abgabe", 140, 990, 800, 140, GRUEN, 56, ""))


def j2(a, d):
    return f'pop("#k2", {a} + 0.2); pop("#k2-k", {cap("s2", 2)} - 0.3);'


# 3 keine Einwilligung
S3 = (icon_gross("w-i", "✅", 0, 430, 240, GRUEN, True) + kasten("w-k", "Keine Einwilligung nötig", 80, 720, 920, 150, GRUEN, 54, ""))


def j3(a, d):
    return f'pop("#w-i", {a}); pop("#w-k", {cap("s3", 0)} + 0.4);'


# 4 Teilen
cta_html, cta_js = cta_szene("te", TEILEN_SVG, "Schick das jemandem,<br/>der seine Steuer<br/>selbst macht!")

# 5 ELSTER-Postfach
S5 = (icon_gross("p-i", "📥", 0, 430, 240, OR, True) + kasten("p-k", "ELSTER-Postfach", 140, 720, 800, 150, OR, 62, "") + hand("p-h", "dort liegt dein Bescheid", 540, 940, 72, GELB, -3, True))


def j5(a, d):
    return f'pop("#p-i", {a}); pop("#p-h", {cap("s5", 1)}); pop("#p-k", {cap("s5", 2)} - 0.2);'


# 6 Einspruchsfrist
S6 = (icon_gross("f-i", "⏳", 0, 430, 240, GELB, True) + kasten("f-k", "Einspruchsfrist", 140, 720, 800, 150, GELB, 62, "") + hand("f-h", "läuft ab Bereitstellung", 540, 940, 72, GELB, -3, True))


def j6(a, d):
    return f'pop("#f-i", {a}); pop("#f-k", {cap("s6", 1)} - 0.2); pop("#f-h", {cap("s6", 1)} + 0.6);'


# 7 Postversand beantragen
S7 = (icon_gross("b-i", "✉️", 0, 430, 240, GRUEN, True) + kasten("b-k", "Postversand beantragen", 80, 720, 920, 150, GRUEN, 54, "") + hand("b-h", "am besten über ELSTER", 540, 940, 72, GELB, -3, True))


def j7(a, d):
    return f'pop("#b-i", {a}); pop("#b-k", {cap("s7", 1)} - 0.2); pop("#b-h", {cap("s7", 2)});'


# 8 ohne Konto
S8 = (icon_gross("o-i", "📮", 0, 430, 240, OR, True) + kasten("o-k", "Ohne ELSTER-Konto", 140, 720, 800, 150, OR, 60, "") + hand("o-h", "bleibt es beim Brief", 540, 940, 74, GELB, -3, True))


def j8(a, d):
    return f'pop("#o-i", {a}); pop("#o-k", {a} + 0.4); pop("#o-h", {cap("s8", 1)});'


# 9 verdaechtige Mails
S9 = (icon_gross("m-i", "⚠️", 0, 430, 240, ROT, True) + kasten("m-k", "Mail mit Link oder Anhang", 80, 720, 920, 150, ROT, 52, "") + stempel("m-s", "VERDÄCHTIG", 250, 940, ROT, 84, -5))


def j9(a, d):
    return f'pop("#m-i", {a}); pop("#m-k", {cap("s9", 0)} + 0.3); stempeln("#m-s", {cap("s9", 1)} + 0.3);'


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
SZENEN.append(laufband_szene([("STEUERBESCHEID AB 2027 DIGITAL", OR), ("ELSTER-POSTFACH", GRUEN), ("KEINE EINWILLIGUNG NÖTIG", GRUEN), ("POSTVERSAND BEANTRAGEN", GELB), ("MAILS MIT LINK = VERDÄCHTIG", ROT)], DAUER, top=1190, farbe=OR))

SFX = [(0.0, "bass-schlag"), (cap("s1", 1) - 0.3, "nv-boom-kurz")] + [(st(f"s{i}"), "whoosh-weich" if i % 2 else "whoosh-schnell") for i in range(2, 11) if i != 4] + [(st("s4"), "swipe"), (cap("s9", 1) + 0.3, "stempel"), (cap("s10", 1), "stempel")]

if __name__ == "__main__":
    build(HERE, SZENEN, SFX)
