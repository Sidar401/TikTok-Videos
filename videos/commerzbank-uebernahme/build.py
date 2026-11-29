#!/usr/bin/env python3
"""HundeFinanzTv Short 29.11.2026 (~44 s), dunkler Look, TREND-AUSNAHME (Nutzer): UniCredit/Commerzbank – letzte Genehmigung 26.11. (Polen/KNF, mBank), Umtausch 0,485:1, 17,6 % angedient,
UniCredit künftig knapp 50 % der Stimmrechte, Commerzbank bleibt börsennotiert, UniCredit beantragt außerordentliche HV (Aufsichtsrat), Commerzbank: Angebot unzureichend. Quellen: Euronews, Commerzbank, UniCredit."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).parent
W_ = HERE.parent.parent
sys.path.insert(0, str(W_ / "scripts"))
import logo_sting as ls  # noqa: E402

_t = json.loads((HERE / "timings.json").read_text())
T0 = ls.einfuegen(HERE, next(s["end"] for s in _t["saetze"] if s["id"] == "s3") - 0.01)  # Logo-Intro nach s3

import glow_short as gs  # noqa: E402
import news_look as nl  # noqa: E402
from analyse_kit import KIT_JS, news_kopf  # noqa: E402
from lf_kit import Kit  # noqa: E402

G, R, O, W = "#22c55e", "#ff4d4d", nl.ORANGE, "#ffffff"
import os
LOGOS = ["commerzbank.png", "unicredit-group-alt.svg", "unicredit-symbol.png", "flagge-italien.svg"]
K = Kit(HERE, 10, ["frei-code-monitor"], logos=LOGOS, fotos=["andrea-orcel.jpg"])
cap, st = K.cap, K.st
S = K.szene
HG = "frei-code-monitor"
SFX_CTA = []

DUNKEL_CSS = ("<style>.nk-karte{background:linear-gradient(180deg,#14171bf0,#0c0e11f5);border:2px solid #ffffff22;box-shadow:0 0 60px #000a}"
              ".nk-kt{color:#fff;border-bottom-color:#ffffff22}.nk-row{color:#e5e7eb}.nk-gross{color:#fff;text-shadow:0 6px 20px #000}"
              ".nk-row img,.nk-kt img{background:#fff;padding:6px 12px;border-radius:10px;margin-right:18px}</style>")


def titel(id_, text, y=520, farbe=W, gr=62):
    return f'<div id="{id_}" class="nk-gross" style="top:{y}px;font-size:{gr}px;color:{farbe};line-height:1.1">{text}</div>'


def gross(id_, text, y, farbe, gr=170):
    return f'<div id="{id_}" class="nk-gross" style="top:{y}px;font-size:{gr}px;color:{farbe};line-height:1.05;text-shadow:0 0 50px {farbe}99,0 6px 20px #000">{text}</div>'


def pille(id_, text, y, farbe, schrift="#fff", gr=50):
    return (f'<div id="{id_}" style="position:absolute;left:0;width:1080px;top:{y}px;display:flex;justify-content:center;z-index:5">'
            f'<span style="padding:16px 46px;border-radius:60px;background:{farbe};color:{schrift};font-weight:900;font-size:{gr}px;box-shadow:0 0 40px {farbe}88;white-space:nowrap">{text}</span></div>')


def beagle(id_, y=520):
    return (f'<div id="{id_}" style="position:absolute;left:340px;top:{y}px;width:400px;height:400px;border-radius:50%;overflow:hidden;border:10px solid {O};'
            f'box-shadow:0 0 50px {O}88;background:#1b1f22;z-index:4"><img src="assets/beagle.png" style="width:100%;height:100%;object-fit:cover"/></div>')


def lg(f, h=60):
    return f'<img src="assets/logos/{f}" style="height:{h}px;vertical-align:middle"/>'


def flagge(f, h=56):
    return f'<img src="assets/logos/{f}" style="height:{h}px;vertical-align:middle;border-radius:10px;box-shadow:0 0 0 5px #fff"/>'


def firma(id_, datei, name, x, y, w=420, h=170):
    inner = (f'<img src="assets/logos/{datei}" style="max-width:82%;max-height:70%"/>' if datei in LOGOS
             else f'<span style="font-weight:900;font-size:54px;color:#1d2330">{name}</span>')
    return (f'<div id="{id_}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:#fff;border-radius:22px;box-shadow:0 0 50px #000a;z-index:5;'
            f'display:flex;align-items:center;justify-content:center">{inner}</div>')


def chip(id_, f, x, y, w=380, h=170):
    return (f'<div id="{id_}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:#fff;border-radius:22px;box-shadow:0 0 50px #000a;z-index:5;'
            f'display:flex;align-items:center;justify-content:center"><img src="assets/logos/{f}" style="max-width:82%;max-height:70%"/></div>')


def pf(farbe):
    return f'<span style="color:{farbe}">{"▲" if farbe == G else "▼"}</span>'


def foto_kreis(id_, y=500, d=360):
    return (f'<div id="{id_}" style="position:absolute;left:{(1080 - d) // 2}px;top:{y}px;width:{d}px;height:{d}px;border-radius:50%;overflow:hidden;border:10px solid {O};box-shadow:0 0 60px {O}88;z-index:4">'
            f'<img src="assets/fotos/andrea-orcel.jpg" style="width:100%;height:100%;object-fit:cover;object-position:50% 20%"/></div>'
            f'<div style="position:absolute;left:0;width:1080px;top:{y + d + 14}px;text-align:center;font-size:26px;font-weight:600;color:#cbd5e1;z-index:5">UniCredit-Chef Andrea Orcel · Foto: UniCredit · CC BY 4.0</div>')


# s1: Hook – stärkste Zahl sofort
S("s1", HG, nl.CSS + DUNKEL_CSS + firma("c1a", "commerzbank.png", "Commerzbank", 70, 500, 440, 150) + firma("c1b", "unicredit-group-alt.svg", "UniCredit", 570, 500, 440, 150)
  + gross("n1", "≈ 50 %", 720, O, 240) + pille("p1", "der Commerzbank-Stimmrechte", 1010, "#1d2330", "#fff", 46),
  lambda a, d: KIT_JS + f' tl.set("#n1", {{ opacity: 1 }}, 0); pop("#c1a", {a}); pop("#c1b", {a} + 0.1); pop("#n1", {a} + 0.15); pop("#p1", {cap("s1", 2)});')

# s2–s3: Kommentar-Bild (ohne Untertitel)
TXT = "Bist du Commerzbank-Kunde?"
CTA = nl.cta_overlay("co", "Kommentare", TXT, "Kommentieren", "DEINE MEINUNG", "IN DIE KOMMENTARE", 960)
cta_js = nl.cta_overlay_js("co", st("s2"), len(TXT), SFX_CTA, 1.2)
S("s2", HG, titel("t2", "UniCredit · Commerzbank", 510, W, 56)
  + nl.karte("k2", "Das Angebot", nl.zeile("r2a", "Letzte Genehmigung", "26.11. Polen", G, pf(G)) + nl.zeile("r2b", "Tausch", "0,485 : 1", W, ""), y=590) + CTA,
  lambda a, d: f'pop("#t2", {a}); pop("#k2", {a} + 0.15); pop("#r2a", {cap("s2", 2)}); pop("#r2b", {cap("s3", 1)});' + cta_js, SFX_CTA, bis="s4")

# s4: 17,6 %
S("s4", HG, titel("t4", "Angenommen haben es", 520, W, 62) + gross("n4", "17,6 %", 650, G, 250) + pille("p4", "der Commerzbank-Aktien", 960, O, "#fff", 54),
  lambda a, d: f'pop("#t4", {a}); pop("#n4", {cap("s4", 1)}); pop("#p4", {cap("s4", 1)} + 0.4);')

# s5: bleibt an der Börse
S("s5", HG, firma("c5", "commerzbank.png", "Commerzbank", 290, 560, 500, 180) + pille("p5", "bleibt börsennotiert", 830, G, "#fff", 56),
  lambda a, d: f'pop("#c5", {a}); pop("#p5", {cap("s5", 1)});')

# s6: Aufsichtsrat
S("s6", HG, titel("t6", "Neuer Aufsichtsrat?", 520, W, 62) + foto_kreis("f6", 620, 340) + pille("p6", "Außerordentliche Hauptversammlung", 1050, O, "#fff", 42),
  lambda a, d: f'pop("#t6", {a}); pop("#f6", {a} + 0.15); pop("#p6", {cap("s6", 2)});')

# s7: Commerzbank findet Angebot zu niedrig
S("s7", HG, titel("t7", "Die Commerzbank selbst", 520, W, 58) + firma("c7", "commerzbank.png", "Commerzbank", 290, 640, 500, 170)
  + nl.karte("k7", "Ihre Meinung zum Angebot", nl.zeile("r7a", "Das Angebot ist", "zu niedrig", R, pf(R)), y=860),
  lambda a, d: f'pop("#t7", {a}); pop("#c7", {a} + 0.1); pop("#k7", {cap("s7", 1)}); pop("#r7a", {cap("s7", 2)});')


def merk(sid):
    html = (titel(f"t{sid}", "Merk dir", 520, O, 70)
            + nl.karte(f"k{sid}", "Wer fast die Hälfte hält", f'<div style="font-weight:900;font-size:62px;color:{O};text-align:center;padding:14px 0;line-height:1.15">hat bald viel Einfluss</div>', y=660))
    return html, lambda a, d: f'pop("#t{sid}", {a}); pop("#k{sid}", {a} + 0.15);'


def cta(sid, statisch=False):
    html = (beagle(f"fl{sid}", 520) + f'<div id="n{sid}" class="nk-gross" style="top:940px;font-size:64px">HundeFinanz<span style="color:{O}">Tv</span></div>'
            + pille(f"c{sid}", "+ Folgen", 1060, O, "#fff", 58) + pille(f"t{sid}", "Video teilen ↗", 1190, "#1d2330", "#fff", 52))
    if statisch:
        return html, lambda a, d: ""
    return html, lambda a, d: f'pop("#fl{sid}", {a}); pop("#n{sid}", {a} + 0.2); pop("#c{sid}", {cap(sid, 1)}); pop("#t{sid}", {cap(sid, 0)} + 0.4);'


h8, j8 = merk("s8")
S("s8", HG, h8, j8)
h9, j9 = cta("s9")
S("s9", HG, h9, j9)
h10, j10 = cta("s10", True)
S("s10", HG, h10, j10)

K.SFX.extend([(0.05, "bass-schlag"), (cap("s2", 2), "richtig"), (cap("s4", 1), "richtig"), (cap("s7", 2), "falsch"), (cap("s9", 1), "klick")])
html, code = ls.szene(hell=False)
K.SZ.append((T0, T0 + ls.DAUER, html, code, 7))
K.SFX.extend(ls.sounds(T0))
K.SZ.append((0.0, K.dauer, news_kopf("29.11.2026"), lambda a, d: "", 8))

if __name__ == "__main__":
    gs.build(HERE, K.SZ, K.SFX)
    nl.ohne_untertitel_zwischen(HERE, st("s2"), T0)  # kein Untertitel beim Kommentar-Bild (Nutzer 26.11.)
