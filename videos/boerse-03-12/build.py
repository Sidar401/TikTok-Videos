#!/usr/bin/env python3
"""HundeFinanzTv Börsenrückblick 03.12.2026, dunkler Look, Laufband, ohne Maskottchen. Dax Schluss 25.812,68 (+0,04 %), Gründe: NSA-Warnung Verschlüsselung, Befragung Huang, ISM Dienste besser; Infineon/Siemens Energy gefragt; USA Zwischenstand (Dow −0,9 %, Nasdaq 100 knapp +, Nvidia −3 %). Quellen: finanzen.net, ARIVA, dpa-AFX, ANSA."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).parent
W_ = HERE.parent.parent
sys.path.insert(0, str(W_ / "scripts"))
import logo_sting as ls  # noqa: E402

_t = json.loads((HERE / "timings.json").read_text())
T0 = ls.einfuegen(HERE, next(s["end"] for s in _t["saetze"] if s["id"] == "s4") - 0.01)  # Logo-Intro nach s4

import glow_short as gs  # noqa: E402
import news_look as nl  # noqa: E402
from analyse_kit import KIT_JS, laufband_szene, news_kopf  # noqa: E402
from lf_kit import Kit  # noqa: E402

G, R, O, W = "#22c55e", "#ff4d4d", nl.ORANGE, "#ffffff"
LOGOS = ["infineon.svg", "siemens-energy.svg", "nvidia.svg", "nasdaq.svg", "flagge-usa.svg"]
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


def chip(id_, f, x, y, w=380, h=170):
    return (f'<div id="{id_}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:#fff;border-radius:22px;box-shadow:0 0 50px #000a;z-index:5;'
            f'display:flex;align-items:center;justify-content:center"><img src="assets/logos/{f}" style="max-width:82%;max-height:70%"/></div>')


def weg(sel, at):
    return f' tl.to("{sel}", {{ opacity: 0, duration: 0.25 }}, {at});'


def pf(farbe):
    return f'<span style="color:{farbe}">{"▲" if farbe == G else "▼"}</span>'


# s1
S("s1", HG, nl.CSS + DUNKEL_CSS + gross("n1", "+0,04 %", 520, O, 220) + pille("p1", "DAX heute", 820, "#1d2330", "#fff", 56) + pille("p1b", "25.813 Punkte", 960, O, "#fff", 50),
  lambda a, d: KIT_JS + f' tl.set("#n1", {{ opacity: 1 }}, 0); pop("#n1", {a}); pop("#p1", {a} + 0.15); pop("#p1b", {cap("s1", 2)});')

TXT = "Was machst du mit deinem Depot?"
CTA = nl.cta_overlay("co", "Kommentare", TXT, "Kommentieren", "DEINE MEINUNG", "IN DIE KOMMENTARE", 960)
cta_js = nl.cta_overlay_js("co", st("s2"), len(TXT), SFX_CTA, 1.2)
S("s2", HG, titel("t2", "Börse heute", 520, W, 62)
  + nl.karte("k2", "Deutschland · Schluss", nl.zeile("r2a", "Dax · 25.813 Punkte", "+0,04 %", O, ""), y=600)
  + pille("p3", "Gewinne wieder abgegeben", 790, "#1d2330", "#fff", 44) + pille("p3a", "NSA: Cyber-Warnung", 790, R, "#fff", 46) + pille("p3b", "Huang-Befragung", 870, R, "#fff", 46) + CTA,
  lambda a, d: (f'pop("#t2", {a}); pop("#k2", {a} + 0.15); pop("#r2a", {a} + 0.6); pop("#p3", {cap("s2", 4)});' + weg("#p3", cap("s3", 0) - 0.05)
                + f' pop("#p3a", {cap("s3", 2)}); pop("#p3b", {cap("s3", 4)});' + cta_js), SFX_CTA, bis="s4")

# s4 ISM
S("s4", HG, titel("t4", "US-Dienstleister", 520, W, 62) + gross("n4", "besser als erwartet", 680, G, 74) + pille("p4", "ISM-Index November", 900, "#1d2330", "#fff", 50) + pille("p4b", "stützt den Dax", 1030, G, "#fff", 54),
  lambda a, d: f'pop("#t4", {a}); pop("#n4", {cap("s4", 1)}); pop("#p4", {cap("s4", 2)}); pop("#p4b", {cap("s4", 3)});')

# s5 Gefragt
S("s5", HG, titel("t5", "Gefragt", 520, W, 70) + chip("c5a", "infineon.svg", 90, 680) + chip("c5b", "siemens-energy.svg", 610, 680) + pille("p5", "Infineon ▲ · Siemens Energy ▲", 960, G, "#fff", 46),
  lambda a, d: f'pop("#t5", {a}); pop("#c5a", {cap("s5", 0)}); pop("#c5b", {cap("s5", 1)}); pop("#p5", {cap("s5", 1)} + 0.4);')

# s6 USA
S("s6", HG, titel("t6", "Wall Street · Zwischenstand", 520, W, 52)
  + nl.karte("k6", lg("flagge-usa.svg", 46) + " Stand am Abend", nl.zeile("r6a", "Dow Jones", "ca. −0,9 %", R, pf(R)) + nl.zeile("r6b", lg("nasdaq.svg", 52) + " 100", "knapp +", G, pf(G))
             + nl.zeile("r6c", lg("nvidia.svg", 46), "ca. −3 %", R, pf(R)), y=610)
  + pille("p6", "Cyber- & IT-Werte gefragt", 1070, "#1d2330", "#fff", 46),
  lambda a, d: f'pop("#t6", {a}); pop("#k6", {a} + 0.1); pop("#r6a", {cap("s6", 1)}); pop("#r6b", {cap("s6", 3)}); pop("#r6c", {cap("s6", 6)}); pop("#p6", {cap("s6", 5)});')


def merk(sid):
    html = (titel(f"t{sid}", "Merk dir", 520, O, 70)
            + nl.karte(f"k{sid}", "Sicherheitsthemen", f'<div style="font-weight:900;font-size:58px;color:{O};text-align:center;padding:14px 0;line-height:1.15">drücken manche Aktien und treiben andere</div>', y=660))
    return html, lambda a, d: f'pop("#t{sid}", {a}); pop("#k{sid}", {a} + 0.15);'


def cta(sid, statisch=False):
    html = (beagle(f"fl{sid}", 520) + f'<div id="n{sid}" class="nk-gross" style="top:940px;font-size:64px">HundeFinanz<span style="color:{O}">Tv</span></div>'
            + pille(f"c{sid}", "+ Folgen", 1060, O, "#fff", 58) + pille(f"t{sid}", "Video teilen ↗", 1190, "#1d2330", "#fff", 52))
    if statisch:
        return html, lambda a, d: ""
    return html, lambda a, d: f'pop("#fl{sid}", {a}); pop("#n{sid}", {a} + 0.2); pop("#c{sid}", {cap(sid, 3)}); pop("#t{sid}", {cap(sid, 0)} + 0.4);'


h7, j7 = merk("s7")
S("s7", HG, h7, j7)
h8, j8 = cta("s8")
S("s8", HG, h8, j8)
h9, j9 = cta("s9", True)
S("s9", HG, h9, j9)

K.SFX.extend([(0.05, "bass-schlag"), (cap("s4", 1), "richtig"), (cap("s5", 1), "richtig"), (cap("s6", 1), "falsch"), (cap("s8", 3), "klick")])
html, code = ls.szene(hell=False)
K.SZ.append((T0, T0 + ls.DAUER, html, code, 7))
K.SFX.extend(ls.sounds(T0))
K.SZ.append(laufband_szene([("DAX ● +0,04 %", O), ("25.813", W), ("INFINEON ▲", G), ("SIEMENS ENERGY ▲", G), ("NVIDIA ▼ ca. −3 %", R),
                            ("DOW ▼ ca. −0,9 %", R), ("NASDAQ 100 ▲", G)], K.dauer, top=1560, farbe=G))
K.SZ.append((0.0, K.dauer, news_kopf("03.12.2026"), lambda a, d: "", 8))

if __name__ == "__main__":
    gs.build(HERE, K.SZ, K.SFX)
    nl.ohne_untertitel_zwischen(HERE, st("s2"), st("s4"))
