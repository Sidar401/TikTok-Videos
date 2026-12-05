#!/usr/bin/env python3
"""HundeFinanzTv Wochenrückblick KW 49 (05.12.2026): Dax 25.917,05 (+1,87 % ggü. 25.441,24), Verlierer VW/Zalando/Mercedes/Commerzbank, US-Freitag Nasdaq 100 -2,6 %, Nvidia -8 %. Quellen: finanzen.net, ARIVA, ad-hoc-news, ms-aktuell."""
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
LOGOS = ["vw.svg", "zalando.svg", "mercedes.svg", "commerzbank.png", "nasdaq.svg", "nvidia.svg", "flagge-usa.svg", "fed.png"]
K = Kit(HERE, 12, ["handelssaal"], logos=LOGOS)
cap, st = K.cap, K.st
S = K.szene
HG = "handelssaal"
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
S("s1", HG, nl.CSS + DUNKEL_CSS + titel("t1", "Dax · ganze Woche", 520, W, 56) + gross("n1", "+ knapp 2 %", 640, G, 115) + pille("p1", "25.917 Punkte", 830, O, "#fff", 52),
  lambda a, d: KIT_JS + f' tl.set("#t1", {{ opacity: 1 }}, 0); pop("#t1", {a}); pop("#n1", {cap("s1", 1)}); pop("#p1", {cap("s1", 2)});')

S("s2", HG, titel("t2", "Wochenbilanz", 520, W, 62)
  + nl.karte("k2", "Deutschland · Schluss Freitag", nl.zeile("r2a", "Dax", "25.917", O, "") + nl.zeile("r2b", "Woche", "knapp +2 %", G, pf(G)), y=610)
  + pille("p2", "2. Gewinnwoche in Folge", 880, "#1d2330", "#fff", 46),
  lambda a, d: f'pop("#t2", {a}); pop("#k2", {a} + 0.1); pop("#r2a", {cap("s2", 1)}); pop("#r2b", {cap("s2", 1)} + 0.4); pop("#p2", {cap("s2", 3)});')

S("s3", HG, titel("t3", "Gleich", 520, O, 70) + pille("p3", "Wer verloren hat", 680, R, "#fff", 52) + pille("p3b", "Warum die USA wackelten", 810, "#1d2330", "#fff", 48),
  lambda a, d: f'pop("#t3", {a}); pop("#p3", {cap("s3", 1)}); pop("#p3b", {cap("s3", 3)});')

S("s4", HG, titel("t4", "Dax-Tage", 520, W, 62)
  + nl.karte("k4", "Tagesschluss", nl.zeile("r4a", "Montag", "−0,27 %", R, pf(R)) + nl.zeile("r4b", "Dienstag", "+0,73 %", G, pf(G)) + nl.zeile("r4c", "Mittwoch", "+0,95 %", G, pf(G))
             + nl.zeile("r4d", "Donnerstag", "+0,04 %", G, pf(G)) + nl.zeile("r4e", "Freitag", "+0,40 %", G, pf(G)), y=600),
  lambda a, d: f'pop("#t4", {a}); pop("#k4", {a} + 0.1); pop("#r4a", {cap("s4", 1)}); pop("#r4b", {cap("s4", 2)}); pop("#r4c", {cap("s4", 2)} + 0.3); pop("#r4d", {cap("s4", 2)} + 0.6); pop("#r4e", {cap("s4", 2)} + 0.9);')

S("s5", HG, titel("t5", "Verlierer der Woche", 520, R, 56)
  + nl.karte("k5", "Dax-Aktien", nl.zeile("r5a", lg("vw.svg", 52), "−6,7 %", R, pf(R)) + nl.zeile("r5b", lg("zalando.svg", 40), "−5,0 %", R, pf(R))
             + nl.zeile("r5c", lg("mercedes.svg", 52), "−3,8 %", R, pf(R)) + nl.zeile("r5d", lg("commerzbank.png", 46), "−3,8 %", R, pf(R)), y=600),
  lambda a, d: f'pop("#t5", {a}); pop("#k5", {a} + 0.1); pop("#r5a", {cap("s5", 0)}); pop("#r5b", {cap("s5", 1)}); pop("#r5c", {cap("s5", 2)}); pop("#r5d", {cap("s5", 2)} + 0.8);')

TXT = "Was machst du mit deinem Depot?"
CTA = nl.cta_overlay("co", "Kommentare", TXT, "Kommentieren", "DEINE MEINUNG", "IN DIE KOMMENTARE", 960)
cta_js = nl.cta_overlay_js("co", st("s6"), len(TXT), SFX_CTA, 1.2)
S("s6", HG, titel("t6", "US-Arbeitsmarkt · Freitag", 520, W, 56)
  + nl.karte("k6", lg("flagge-usa.svg", 46) + " November", nl.zeile("r6a", "Stellen", "−6.000", R, pf(R)), y=610)
  + pille("p6", "Zinsangst sinkt", 800, G, "#fff", 50) + CTA,
  lambda a, d: f'pop("#t6", {a}); pop("#k6", {a} + 0.1); pop("#r6a", {cap("s6", 2)}); pop("#p6", {cap("s6", 4)});' + cta_js, SFX_CTA)

S("s7", HG, titel("t7", "Wall Street · Freitag", 520, W, 56)
  + nl.karte("k7", lg("flagge-usa.svg", 46) + " Schluss", nl.zeile("r7a", lg("nasdaq.svg", 52) + " 100", "−2,6 %", R, pf(R)) + nl.zeile("r7b", "S&P 500", "−1,5 %", R, pf(R)) + nl.zeile("r7c", "Dow Jones", "−0,8 %", R, pf(R)), y=600)
  + pille("p7", "KI-Sorgen zurück", 960, "#1d2330", "#fff", 46),
  lambda a, d: f'pop("#t7", {a}); pop("#k7", {a} + 0.1); pop("#r7a", {cap("s7", 1)}); pop("#r7b", {cap("s7", 1)} + 0.4); pop("#r7c", {cap("s7", 1)} + 0.8); pop("#p7", {cap("s7", 3)});')

S("s8", HG, chip("c8", "nvidia.svg", 350, 520) + gross("n8", "−8 %", 740, R, 240) + pille("p8", "Nvidia am Freitag", 1050, "#1d2330", "#fff", 50),
  lambda a, d: f'pop("#c8", {a}); pop("#n8", {a} + 0.4); pop("#p8", {a} + 0.9);')

S("s9", HG, titel("t9", "Nächste Woche", 520, W, 62) + chip("c9", "fed.png", 350, 640) + pille("p9", "Mittwoch, 9. Dezember", 900, O, "#fff", 52) + pille("p9b", "Zinsentscheid", 1030, "#1d2330", "#fff", 50),
  lambda a, d: f'pop("#t9", {a}); pop("#c9", {a} + 0.2); pop("#p9", {cap("s9", 0)}); pop("#p9b", {cap("s9", 2)});')


def merk(sid):
    html = (titel(f"t{sid}", "Merk dir", 520, O, 70)
            + nl.karte(f"k{sid}", "Börse", f'<div style="font-weight:900;font-size:58px;color:{O};text-align:center;padding:14px 0;line-height:1.15">KI-Sorgen in den USA können auch den Dax bewegen</div>', y=660))
    return html, lambda a, d: f'pop("#t{sid}", {a}); pop("#k{sid}", {a} + 0.15);'


def cta(sid, statisch=False):
    html = (beagle(f"fl{sid}", 520) + f'<div id="n{sid}" class="nk-gross" style="top:940px;font-size:64px">HundeFinanz<span style="color:{O}">Tv</span></div>'
            + pille(f"c{sid}", "+ Folgen", 1060, O, "#fff", 58) + pille(f"t{sid}", "Video teilen ↗", 1190, "#1d2330", "#fff", 52))
    if statisch:
        return html, lambda a, d: ""
    return html, lambda a, d: f'pop("#fl{sid}", {a}); pop("#n{sid}", {a} + 0.2); pop("#c{sid}", {cap(sid, 3)}); pop("#t{sid}", {cap(sid, 0)} + 0.4);'


h10, j10 = merk("s10")
S("s10", HG, h10, j10)
h11, j11 = cta("s11")
S("s11", HG, h11, j11)
h12, j12 = cta("s12", True)
S("s12", HG, h12, j12)

K.SFX.extend([(0.05, "bass-schlag"), (cap("s5", 0), "falsch"), (cap("s7", 1), "falsch"), (cap("s11", 3), "klick")])
html, code = ls.szene(hell=False)
K.SZ.append((T0, T0 + ls.DAUER, html, code, 7))
K.SFX.extend(ls.sounds(T0))
K.SZ.append(laufband_szene([("DAX ● WOCHE knapp +2 %", G), ("25.917", W), ("NASDAQ 100 ▼ −2,6 %", R), ("S&P 500 ▼ −1,5 %", R), ("DOW ▼ −0,8 %", R),
                            ("NVIDIA ▼ ca. −8 %", R), ("VW ▼ −6,7 %", R)], K.dauer, top=1560, farbe=G))
K.SZ.append((0.0, K.dauer, news_kopf("05.12.2026"), lambda a, d: "", 8))

if __name__ == "__main__":
    gs.build(HERE, K.SZ, K.SFX)
    nl.ohne_untertitel_zwischen(HERE, st("s6"), st("s7"))
