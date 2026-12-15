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
S1 = (KIT_CSS + karte_logo("c1", 290, 430, 500, 170, "ezb.svg", OR) + t("h1", "NEUE", 610, 130, "glow-o") + t("h2", "EURO-SCHEINE", 750, 90, "glow-o")
      + note("n1", "v10.png", 40, 920, 330, -5, "#ff4d4d") + note("n2", "v50.png", 375, 930, 330, 0, "#ff8a1f") + note("n3", "v200.png", 710, 920, 330, 5, "#ffd54a") + partikel("h-p", 540, 700, 22, (OR, GELB, "#fff"), 560))


def j1(a, d):
    return KIT_JS + f' pop("#c1", {a}); slam("#h1", {cap("s1", 1)} - 0.3); flash({cap("s1", 1)} - 0.3, 0.4); burst("#h-p", {cap("s1", 1)} - 0.2); slam("#h2", {cap("s1", 2)}); pop("#n1", {cap("s1", 2)} + 0.3); pop("#n2", {cap("s1", 2)} + 0.5); pop("#n3", {cap("s1", 2)} + 0.7);'


# 2 Fluesse und Voegel
S2 = (note("a-n1", "v10.png", 70, 455, 430, -4, "#2fd47a") + note("a-n2", "v50.png", 580, 475, 430, 4, "#ff8a1f") + kasten("a-k", "Flüsse und Vögel", 140, 780, 800, 150, GRUEN, 62, "")
      + hand("a-h", "Atelier aus Regensburg", 540, 990, 70, GELB, -3, True) + credit("a-c"))


def j2(a, d):
    return f'pop("#a-n1", {a}); pop("#a-n2", {a} + 0.3); pop("#a-k", {cap("s2", 1)} - 0.3); pop("#a-h", {cap("s2", 3)}); pop("#a-c", {a} + 0.6);'


# 3 1.200 Bewerbungen, 10 Entwuerfe
S3 = (t("b-z", "1.200+", 450, 200, "glow-o") + hand("b-h", "Bewerbungen", 540, 700, 80, GELB, -3, True) + kasten("b-k", "10 Entwürfe in der Auswahl", 100, 860, 880, 150, GRUEN, 56, ""))


def j3(a, d):
    return f'slam("#b-z", {a} + 0.2); pop("#b-h", {cap("s3", 1)}); pop("#b-k", {cap("s3", 2)} - 0.2);'


# 4 14. Dezember
S4 = (kalender("j-k", "DEZ", "14", 290, 450, 500, OR, "Entscheidung") + stempel("j-s", "ENTSCHIEDEN", 250, 1010, GRUEN, 80, -6))


def j4(a, d):
    return f'pop("#j-k", {a}); stempeln("#j-s", {cap("s4", 2)} - 0.2);'


# 5 Teilen
cta_html, cta_js = cta_szene("te", TEILEN_SVG, "Schick das jemandem,<br/>der noch gern mit<br/>Bargeld bezahlt!")

# 6 Persoenlichkeiten standen auch zur Wahl
S6 = (icon_gross("p-i", "🎭", 0, 430, 240, OR, True) + kasten("p-k", "Berühmte Persönlichkeiten", 100, 720, 880, 150, OR, 54, "") + stempel("p-s", "NICHT GEWÄHLT", 190, 940, ROT, 76, -5))


def j6(a, d):
    return f'pop("#p-i", {a}); pop("#p-k", {cap("s6", 1)} + 0.2); stempeln("#p-s", {cap("s6", 2)} + 0.8);'


# 7 5 und 10
S7 = paar("q7", "v5.png", "v10.png", "5 € · Mauerläufer", "10 € · Eisvogel")


def j7(a, d):
    return f'pop("#q71", {cap("s7", 2)} - 0.4); pop("#q7k1", {cap("s7", 2)} + 0.1); pop("#q72", {cap("s7", 3)} - 0.4); pop("#q7k2", {cap("s7", 3)} + 0.2); pop("#q7c", {a} + 0.4);'


# 8 20 und 50
S8 = paar("q8", "v20.png", "v50.png", "20 € · Bienenfresser", "50 € · Weißstorch")


def j8(a, d):
    return f'pop("#q81", {a} + 0.2); pop("#q8k1", {cap("s8", 1)}); pop("#q82", {cap("s8", 2)} - 0.3); pop("#q8k2", {cap("s8", 3)}); pop("#q8c", {a} + 0.4);'


# 9 100 und 200
S9 = paar("q9", "v100.png", "v200.png", "100 € · Säbelschnäbler", "200 € · Basstölpel")


def j9(a, d):
    return f'pop("#q91", {a} + 0.2); pop("#q9k1", {cap("s9", 1)}); pop("#q92", {cap("s9", 2)} - 0.3); pop("#q9k2", {cap("s9", 3)}); pop("#q9c", {a} + 0.4);'


# 10 Rueckseiten
S10 = (notengrid("r", "r") + hand("r-h", "Rückseite: Gebäude", 540, 880, 64, GELB, -3, True) + kasten("r-k", "z. B. EU-Institutionen", 140, 990, 800, 110, OR, 44, "") + credit("r-c"))


def j10(a, d):
    return (f'tl.fromTo("#r-5, #r-10, #r-20, #r-50, #r-100, #r-200", {{ scale: 0, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.3, stagger: 0.2, ease: "back.out(1.6)" }}, {a} + 0.2);'
            f' pop("#r-h", {cap("s10", 1)}); pop("#r-k", {cap("s10", 3)} - 0.2); pop("#r-c", {a} + 0.4);')


# 11 Ausgabe Anfang 2030er
S11 = (icon_gross("w-i", "⏳", 0, 430, 240, GELB, True) + kasten("w-k", "Anfang der 2030er", 140, 720, 800, 150, GELB, 62, "") + stempel("w-s", "JAHR OFFEN", 280, 940, ROT, 80, -6))


def j11(a, d):
    return f'pop("#w-i", {a}); pop("#w-k", {cap("s11", 2)} - 0.2); stempeln("#w-s", {cap("s11", 3)} - 0.2);'


# 12 heutige Scheine gelten
S12 = (icon_gross("h-i", "💶", 0, 430, 240, GRUEN, True) + kasten("h-k", "Heutige Scheine gelten", 100, 720, 880, 150, GRUEN, 58, "") + hand("h-h", "ganz normal weiter", 540, 940, 72, GELB, -3, True))


def j12(a, d):
    return f'pop("#h-i", {a}); pop("#h-k", {cap("s12", 0)} + 0.3); pop("#h-h", {cap("s12", 1)} + 0.3);'


# 13 alte Scheine gueltig
S13 = (icon_gross("g-i", "✅", 0, 430, 240, GRUEN, True) + kasten("g-k", "Alte Scheine gültig", 140, 720, 800, 150, GRUEN, 62, "") + hand("g-h", "gleicher Wert", 540, 940, 76, GELB, -3, True))


def j13(a, d):
    return f'pop("#g-i", {a}); pop("#g-k", {cap("s13", 0)} + 0.3); pop("#g-h", {cap("s13", 2)});'


# 14 nichts tun
S14 = (stempel("n-s", "NICHTS TUN", 210, 520, GRUEN, 100, -6) + kasten("n-k", "kein Umtausch nötig", 140, 780, 800, 150, GRUEN, 58, "") + icon_gross("n-i", "👍", 0, 980, 170, GRUEN, True))


def j14(a, d):
    return f'stempeln("#n-s", {a} + 0.2); pop("#n-k", {cap("s14", 1)}); pop("#n-i", {cap("s14", 1)} + 0.5);'


# 15 Merk dir
S15 = (zettel("m-z", "Merk dir:<br/>erst nur das Design,<br/>dann folgen<br/>weitere Schritte", 130, 500, 820, 70, GELB, -3) + stempel("m-s", "ENTWURF", 340, 1010, OR, 80, 8))


def j15(a, d):
    return (f'tl.fromTo("#m-z", {{ y: -500, rotation: -20, opacity: 0 }}, {{ y: 0, rotation: -3, opacity: 1, duration: 0.5, ease: "back.out(1.4)" }}, {a} + 0.2);'
            f' stempeln("#m-s", {cap("s15", 2)});')


# 16 Hinweis
S16 = (zettel("hw-z", "Keine Anlage&shy;beratung –<br/>nur eine Erklärung", 200, 560, 680, 86, GELB, -3) + stempel("hw-s", "INFO", 640, 940, OR, 70, 12))


def j16(a, d):
    return (f'tl.fromTo("#hw-z", {{ y: -500, rotation: -20, opacity: 0 }}, {{ y: 0, rotation: -3, opacity: 1, duration: 0.5, ease: "back.out(1.4)" }}, {a});'
            f' stempeln("#hw-s", {cap("s16", 1)});')


FOLGE = [(S1, j1), (S2, j2), (S3, j3), (S4, j4), (cta_html, cta_js), (S6, j6), (S7, j7), (S8, j8), (S9, j9), (S10, j10), (S11, j11), (S12, j12), (S13, j13), (S14, j14), (S15, j15), (S16, j16)]
SZENEN = []
for i, (h, j) in enumerate(FOLGE):
    a0 = 0.0 if i == 0 else st(f"s{i + 1}")
    a1 = DAUER if i == len(FOLGE) - 1 else st(f"s{i + 2}")
    SZENEN.append((a0, a1, h, j))
SZENEN.append(laufband_szene([("NEUE EURO-SCHEINE: FLÜSSE UND VÖGEL", OR), ("ENTSCHEIDUNG AM 14.12.", GRUEN), ("1.200+ BEWERBUNGEN", GELB), ("10 ENTWÜRFE ZUR WAHL", GRUEN), ("AUSGABE: ANFANG 2030ER", ROT), ("ALTE SCHEINE BLEIBEN GÜLTIG", GRUEN)], DAUER, top=1190, farbe=OR))

SFX = [(0.0, "bass-schlag"), (cap("s1", 1) - 0.3, "nv-boom-kurz")] + [(st(f"s{i}"), "whoosh-weich" if i % 2 else "whoosh-schnell") for i in range(2, 17) if i != 5] + [(st("s5"), "swipe"), (cap("s4", 2) - 0.2, "stempel"), (cap("s6", 2) + 0.8, "stempel"), (cap("s11", 3) - 0.2, "stempel"), (st("s14") + 0.2, "stempel"), (cap("s15", 2), "stempel"), (cap("s16", 1), "stempel")]

if __name__ == "__main__":
    build(HERE, SZENEN, SFX)
