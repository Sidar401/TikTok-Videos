#!/usr/bin/env python3
"""HundeFinanzTv Short 30.11.2026, dunkler Look, Hook-Stil A: Apple überholt Nvidia. LSEG/boerse.de 20.11.: Apple 5,08 Bio. $, Nvidia 4,82, Microsoft 3,72, Alphabet 3,44; Apple +5,3 %; Juli kurz überholt (CNBC 27.07.)."""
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
LOGOS = ["apple.svg", "nvidia.svg", "microsoft.svg", "google.svg"]
K = Kit(HERE, 9, ["frei-code-monitor"], logos=LOGOS)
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



# s1 Hook
S("s1", HG, nl.CSS + DUNKEL_CSS + firma("c1", "apple.svg", "Apple", 90, 520, 400, 170) + firma("c1b", "nvidia.svg", "Nvidia", 590, 520, 400, 170)
  + gross("n1", "Platz 1", 760, O, 230) + pille("p1", "wertvollster Konzern", 1060, G, "#fff", 56),
  lambda a, d: f'tl.set("#n1", {{ opacity: 1 }}, 0); pop("#c1", {a}); pop("#c1b", {a} + 0.1); pop("#n1", {a} + 0.25); pop("#p1", {cap("s1", 1)});')

TXT = "Welche Aktie hältst du?"
CTA = nl.cta_overlay("co", "Kommentare", TXT, "Kommentieren", "DEINE MEINUNG", "IN DIE KOMMENTARE", 960)
cta_js = nl.cta_overlay_js("co", st("s2"), len(TXT), SFX_CTA, 1.2)
S("s2", HG, titel("t2", "Börsenwert am 20. November", 510, W, 54)
  + nl.karte("k2", "in Billionen Dollar", nl.zeile("r2a", lg("apple.svg", 46) + " Apple", "5,08", G, pf(G)) + nl.zeile("r2b", lg("nvidia.svg", 46) + " Nvidia", "4,82", R, pf(R)) + nl.zeile("r2c", "Apple-Aktie an dem Tag", "+5,3 %", G, pf(G)), y=590) + CTA,
  lambda a, d: f'pop("#t2", {a}); pop("#k2", {a} + 0.15); pop("#r2a", {a} + 0.6); pop("#r2b", {cap("s2", 1)}); pop("#r2c", {cap("s3", 0)});' + cta_js, SFX_CTA, bis="s4")

S("s4", HG, titel("t4", "Mehr wert als …", 520, W, 62)
  + nl.karte("k4", "in Billionen Dollar", nl.zeile("r4a", lg("apple.svg", 46) + " Apple", "5,08", G, pf(G)) + nl.zeile("r4b", lg("microsoft.svg", 46) + " Microsoft", "3,72", O, "") + nl.zeile("r4c", lg("google.svg", 46) + " Google", "3,44", O, ""), y=640)
  + pille("p4", "1 Billion = 1.000 Milliarden", 1130, "#1d2330", "#fff", 46),
  lambda a, d: f'pop("#t4", {a}); pop("#k4", {a} + 0.1); pop("#r4a", {a} + 0.9); pop("#r4b", {cap("s4", 8)}); pop("#r4c", {cap("s4", 11)}); pop("#p4", {cap("s4", 1)});')

S("s5", HG, titel("t5", "Nvidia im Oktober", 520, W, 62) + firma("c5", "nvidia.svg", "Nvidia", 330, 640, 420, 170) + gross("n5", "fast 5 Bio. $", 860, O, 130)
  + pille("p5", "lange die Nummer eins", 1050, "#1d2330", "#fff", 50),
  lambda a, d: f'pop("#t5", {a}); pop("#c5", {a} + 0.1); pop("#n5", {cap("s5", 4)}); pop("#p5", {cap("s5", 1)});')

S("s6", HG, titel("t6", "Der Thron wechselt", 520, W, 62)
  + nl.karte("k6", "Apple vs. Nvidia", nl.zeile("r6a", "Juli: Apple kurz vorn", "▲", G, "") + nl.zeile("r6b", "danach wieder zurück", "▼", R, ""), y=640),
  lambda a, d: f'pop("#t6", {a}); pop("#k6", {a} + 0.1); pop("#r6a", {cap("s6", 5)}); pop("#r6b", {cap("s6", 12)});')


def merk(sid):
    html = (titel(f"t{sid}", "Merk dir", 520, O, 70)
            + nl.karte(f"k{sid}", "Börsenwert = Momentbild", f'<div style="font-weight:900;font-size:62px;color:{O};text-align:center;padding:14px 0;line-height:1.15">Platz 1 kann sich schnell ändern</div>', y=660))
    return html, lambda a, d: f'pop("#t{sid}", {a}); pop("#k{sid}", {a} + 0.15);'


def cta(sid, statisch=False):
    html = (beagle(f"fl{sid}", 520) + f'<div id="n{sid}" class="nk-gross" style="top:940px;font-size:64px">HundeFinanz<span style="color:{O}">Tv</span></div>'
            + pille(f"c{sid}", "+ Folgen", 1060, O, "#fff", 58) + pille(f"t{sid}", "Video teilen ↗", 1190, "#1d2330", "#fff", 52))
    if statisch:
        return html, lambda a, d: ""
    return html, lambda a, d: f'pop("#fl{sid}", {a}); pop("#n{sid}", {a} + 0.2); pop("#c{sid}", {cap(sid, 1)}); pop("#t{sid}", {cap(sid, 0)} + 0.4);'


h7, j7 = merk("s7")
S("s7", HG, h7, j7)
h8, j8 = cta("s8")
S("s8", HG, h8, j8)
h9, j9 = cta("s9", True)
S("s9", HG, h9, j9)

K.SFX.extend([(0.05, "bass-schlag"), (cap("s2", 1), "richtig"), (cap("s6", 12), "falsch"), (cap("s8", 1), "klick")])
html, code = ls.szene(hell=False)
K.SZ.append((T0, T0 + ls.DAUER, html, code, 7))
K.SFX.extend(ls.sounds(T0))
K.SZ.append((0.0, K.dauer, news_kopf("30.11.2026"), lambda a, d: "", 8))

if __name__ == "__main__":
    gs.build(HERE, K.SZ, K.SFX)
    nl.ohne_untertitel_zwischen(HERE, st("s2"), T0)
