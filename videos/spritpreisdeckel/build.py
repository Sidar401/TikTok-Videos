#!/usr/bin/env python3
"""HundeFinanzTv Short 06.12.2026 (Nutzer-Datum): Spritpreisdeckel ab Jan. 2027, Kabinett 2.12. Quellen: Bundesregierung, ZDF, Euronews, ADAC, aktiencheck."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).parent
W_ = HERE.parent.parent
sys.path.insert(0, str(W_ / "scripts"))
import logo_sting as ls  # noqa: E402

_t = json.loads((HERE / "timings.json").read_text())
T0 = ls.einfuegen(HERE, next(s["end"] for s in _t["saetze"] if s["id"] == "s3") - 0.05)  # Logo-Intro nach s3

import glow_short as gs  # noqa: E402
import news_look as nl  # noqa: E402
from analyse_kit import KIT_JS, laufband_szene, news_kopf  # noqa: E402
from lf_kit import Kit  # noqa: E402

G, R, O, W = "#22c55e", "#ff4d4d", nl.ORANGE, "#ffffff"
LOGOS = []
K = Kit(HERE, 11, ["frei-sitzung"], logos=LOGOS)
cap, st = K.cap, K.st
S = K.szene
HG = "frei-sitzung"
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


def chip(id_, f, x, y, w=380, h=170):
    return (f'<div id="{id_}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:#fff;border-radius:22px;box-shadow:0 0 50px #000a;z-index:5;'
            f'display:flex;align-items:center;justify-content:center"><img src="assets/logos/{f}" style="max-width:82%;max-height:70%"/></div>')


def weg(sel, at):
    return f' tl.to("{sel}", {{ opacity: 0, duration: 0.25 }}, {at});'


def pf(farbe):
    return f'<span style="color:{farbe}">{"▲" if farbe == G else "▼"}</span>'


# s1
S("s1", HG, nl.CSS + DUNKEL_CSS + titel("t1", "Spritpreisdeckel", 520, W, 62) + gross("n1", "10–15 €", 650, O, 200) + pille("p1", "Ersparnis pro Jahr (Schätzung)", 960, "#1d2330", "#fff", 46),
  lambda a, d: KIT_JS + f' tl.set("#t1", {{ opacity: 1 }}, 0); pop("#t1", {a}); pop("#n1", {cap("s1", 2)}); pop("#p1", {cap("s1", 2)} + 0.4);')

S("s2", HG, titel("t2", "Kabinett · 2. Dezember", 520, W, 56)
  + nl.karte("k2", "Spritpreisdeckel", nl.zeile("r2a", "Beschlossen", "2. Dezember", W, "") + nl.zeile("r2b", "Start", "Januar 2027", O, ""), y=610),
  lambda a, d: f'pop("#t2", {a}); pop("#k2", {a} + 0.1); pop("#r2a", {cap("s2", 2)}); pop("#r2b", {cap("s2", 4)});')

S("s3", HG, titel("t3", "Gleich", 520, O, 70) + pille("p3", "So funktioniert er", 680, "#1d2330", "#fff", 52) + pille("p3b", "Das bringt er dir wirklich", 810, G, "#fff", 50),
  lambda a, d: f'pop("#t3", {a}); pop("#p3", {cap("s3", 1)}); pop("#p3b", {cap("s3", 2)});')

S("s4", HG, titel("t4", "Jeden Werktag", 520, W, 70) + pille("p4", "Höchstpreis Benzin + Diesel", 680, O, "#fff", 50) + pille("p4b", "Festlegung: Bundeskartellamt", 810, "#1d2330", "#fff", 44),
  lambda a, d: f'pop("#t4", {a}); pop("#p4", {cap("s4", 3)}); pop("#p4b", {cap("s4", 2)});')

S("s5", HG, titel("t5", "Höchstpreis besteht aus", 520, W, 56)
  + nl.karte("k5", "Zusammensetzung", nl.zeile("r5a", "Einkaufspreis", "+", W, "") + nl.zeile("r5b", "Feste Spanne Tankstelle", "+", W, "") + nl.zeile("r5c", "Steuern", "=", O, ""), y=610),
  lambda a, d: f'pop("#t5", {a}); pop("#k5", {a} + 0.1); pop("#r5a", {cap("s5", 1)}); pop("#r5b", {cap("s5", 2)}); pop("#r5c", {cap("s5", 4)});')

TXT = "Tankst du oft?"
CTA = nl.cta_overlay("co", "Kommentare", TXT, "Kommentieren", "DEINE MEINUNG", "IN DIE KOMMENTARE", 960)
cta_js = nl.cta_overlay_js("co", st("s6"), len(TXT), SFX_CTA, 1.2)
S("s6", HG, titel("t6", "Befristet", 520, W, 70) + pille("p6", "Zunächst bis Ende März 2027", 680, "#1d2330", "#fff", 46)
  + pille("p6b", "+3 Monate, max. Ende 2027", 790, G, "#fff", 46) + CTA,
  lambda a, d: f'pop("#t6", {a}); pop("#p6", {cap("s6", 1)}); pop("#p6b", {cap("s6", 3)});' + cta_js, SFX_CTA)

S("s7", HG, titel("t7", "Das Problem", 520, R, 70) + pille("p7", "Tankrabatt endet zum Jahreswechsel", 680, R, "#fff", 44) + pille("p7b", "Deckel gleicht das kaum aus", 810, "#1d2330", "#fff", 48),
  lambda a, d: f'pop("#t7", {a}); pop("#p7", {cap("s7", 1)}); pop("#p7b", {cap("s7", 3)});')

S("s8", HG, titel("t8", "RWI-Schätzung", 520, W, 62) + gross("n8", "10–15 €", 640, R, 190) + pille("p8", "Ersparnis im Schnitt pro Jahr", 940, "#1d2330", "#fff", 46),
  lambda a, d: f'pop("#t8", {a}); pop("#n8", {cap("s8", 2)}); pop("#p8", {cap("s8", 2)} + 0.3);')


def merk(sid):
    html = (titel(f"t{sid}", "Merk dir", 520, O, 70)
            + nl.karte(f"k{sid}", "Preisdeckel", f'<div style="font-weight:900;font-size:58px;color:{O};text-align:center;padding:14px 0;line-height:1.15">bremst Aufschläge, macht Sprit nicht billiger</div>', y=660))
    return html, lambda a, d: f'pop("#t{sid}", {a}); pop("#k{sid}", {a} + 0.15);'


def cta(sid, statisch=False):
    html = (beagle(f"fl{sid}", 520) + f'<div id="n{sid}" class="nk-gross" style="top:940px;font-size:64px">HundeFinanz<span style="color:{O}">Tv</span></div>'
            + pille(f"c{sid}", "+ Folgen", 1060, O, "#fff", 58) + pille(f"t{sid}", "Video teilen ↗", 1190, "#1d2330", "#fff", 52))
    if statisch:
        return html, lambda a, d: ""
    return html, lambda a, d: f'pop("#fl{sid}", {a}); pop("#n{sid}", {a} + 0.2); pop("#c{sid}", {cap(sid, 3)}); pop("#t{sid}", {cap(sid, 0)} + 0.4);'


h9, j9 = merk("s9")
S("s9", HG, h9, j9)
h10, j10 = cta("s10")
S("s10", HG, h10, j10)
h11, j11 = cta("s11", True)
S("s11", HG, h11, j11)

K.SFX.extend([(0.05, "bass-schlag"), (cap("s7", 1), "falsch"), (cap("s10", 3), "klick")])
html, code = ls.szene(hell=False)
K.SZ.append((T0, T0 + ls.DAUER, html, code, 7))
K.SFX.extend(ls.sounds(T0))
K.SZ.append((0.0, K.dauer, news_kopf("06.12.2026"), lambda a, d: "", 8))

if __name__ == "__main__":
    gs.build(HERE, K.SZ, K.SFX)
    nl.ohne_untertitel_zwischen(HERE, st("s6"), st("s7"))
