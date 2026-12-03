#!/usr/bin/env python3
"""HundeFinanzTv Longform „Der digitale Euro“ (~7 Min.), dunkler Look, ohne Maskottchen.
python3 build.py        → 9:16 (TikTok/Instagram)
python3 build.py quer   → 16:9 (YouTube)
Quellen: Bundesbank-Interviews, EZB, netzpolitik.org, heise, Tagesspiegel Background, DATEV-Magazin, altii/Bankenverband, Börsen-Zeitung."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).parent
W_ = HERE.parent.parent
sys.path.insert(0, str(W_ / "scripts"))
import logo_sting as ls  # noqa: E402

QUER = "quer" in sys.argv
_t = json.loads((HERE / "timings.json").read_text())
T0 = ls.einfuegen(HERE, next(s["end"] for s in _t["saetze"] if s["id"] == "s5") - 0.05)  # Logo-Intro nach dem Einstieg (s5)

import glow_short as gs  # noqa: E402
if QUER:
    gs.querformat()
from analyse_kit import KIT_JS, news_kopf  # noqa: E402
from lf_kit import Kit  # noqa: E402
import lf_kit as _lk  # noqa: E402
_lk.rahmen = lambda html, quer: html  # eigene 16:9-Layouts, keine automatische Skalierung der 9:16-Szenen

W, H = (1920, 1080) if QUER else (1080, 1920)
CX = W // 2
G, R, O, WH, BL = "#22c55e", "#ff4d4d", "#ff8a1f", "#ffffff", "#38bdf8"
LOGOS = ["ezb.svg", "bundesbank.png", "visa.svg", "mastercard.svg", "paypal.png", "flagge-eu.svg", "flagge-usa.svg"]
HGS = ["frei-euro", "frei-50euro", "frei-code-monitor", "frei-sitzung", "frei-smartphone", "frei-frankfurt-nacht", "frei-frankfurt-staedel", "frei-laptop"]
K = Kit(HERE, 56, HGS, quer=QUER, logos=LOGOS)
cap, st = K.cap, K.st
S = K.szene
SFX_CTA = []


def pos(p, q):
    return q if QUER else p


TOP = pos(520, 190)          # Titelzeile
CSS = f"""<style>
.tt {{ position:absolute; left:0; width:{W}px; text-align:center; font-weight:900; color:#fff; line-height:1.08; text-shadow:0 6px 20px #000; z-index:4 }}
.kk {{ position:absolute; background:linear-gradient(180deg,#14171bf0,#0c0e11f5); border:2px solid #ffffff2a; border-radius:26px; box-shadow:0 0 60px #000a; z-index:3; padding:22px 30px }}
.kk .kt {{ font-weight:900; font-size:{pos(38, 40)}px; color:#fff; border-bottom:2px solid #ffffff22; padding-bottom:12px; margin-bottom:6px }}
.kk .kr {{ display:flex; justify-content:space-between; align-items:center; font-weight:800; font-size:{pos(40, 44)}px; color:#e5e7eb; padding:12px 0; gap:24px }}
.kk .kr b {{ font-weight:900; white-space:nowrap }}
.wk {{ position:absolute; background:#fff; border-radius:22px; box-shadow:0 0 50px #000a; z-index:4; display:flex; align-items:center; justify-content:center }}
.wk img {{ max-width:80%; max-height:68% }}
</style>"""


def ti(id_, text, y=None, farbe=WH, gr=None):
    gr = gr or pos(64, 70)
    return f'<div id="{id_}" class="tt" style="top:{TOP if y is None else y}px;font-size:{gr}px;color:{farbe}">{text}</div>'


def gross(id_, text, y, farbe, gr=170):
    return f'<div id="{id_}" class="tt" style="top:{y}px;font-size:{gr}px;color:{farbe};text-shadow:0 0 50px {farbe}99,0 6px 20px #000">{text}</div>'


def pille(id_, text, y, farbe, schrift="#fff", gr=None, x=None):
    gr = gr or pos(50, 54)
    pos_ = f"left:{x}px;transform:translateX(-50%)" if x is not None else f"left:0;width:{W}px;display:flex;justify-content:center"
    return (f'<div id="{id_}" style="position:absolute;{pos_};top:{y}px;z-index:5"><span style="display:inline-block;padding:14px 42px;border-radius:60px;background:{farbe};'
            f'color:{schrift};font-weight:900;font-size:{gr}px;box-shadow:0 0 40px {farbe}88;white-space:nowrap">{text}</span></div>')


def wk(id_, datei, x, y, w, h):
    return f'<div id="{id_}" class="wk" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"><img src="assets/logos/{datei}" alt=""/></div>'


def emoji(id_, zeichen, x, y, gr):
    return f'<div id="{id_}" style="position:absolute;left:{x}px;top:{y}px;width:{gr}px;text-align:center;font-size:{gr}px;line-height:1;z-index:4">{zeichen}</div>'


def kk(id_, titel, rows, x, y, w, extra=""):
    zeilen = "".join(f'<div id="{rid}" class="kr"><span>{lab}</span><b style="color:{farbe}">{wert}</b></div>' for rid, lab, wert, farbe in rows)
    return f'<div id="{id_}" class="kk" style="left:{x}px;top:{y}px;width:{w}px;{extra}"><div class="kt">{titel}</div>{zeilen}</div>'


def stempel(id_, text, x, y, farbe=R, gr=70, rot=-7):
    return (f'<div id="{id_}" style="position:absolute;left:{x}px;top:{y}px;transform:translateX(-50%) rotate({rot}deg);z-index:6;padding:8px 34px;border:10px solid {farbe};'
            f'border-radius:16px;color:{farbe};font-weight:900;font-size:{gr}px;letter-spacing:3px;white-space:nowrap;background:#0c0e11cc;box-shadow:0 0 40px {farbe}66">{text}</div>')


def beagle(id_, y):
    return (f'<div id="{id_}" style="position:absolute;left:{CX - 200}px;top:{y}px;width:400px;height:400px;border-radius:50%;overflow:hidden;border:10px solid {O};'
            f'box-shadow:0 0 50px {O}88;background:#1b1f22;z-index:4"><img src="assets/beagle.png" style="width:100%;height:100%;object-fit:cover"/></div>')


def weg(sel, at):
    return f' tl.to("{sel}", {{ opacity: 0, duration: 0.25 }}, {at});'


def kopf():
    if QUER:
        return ('<div style="position:absolute;right:70px;top:64px;display:flex;gap:16px;align-items:center;z-index:8">'
                '<span style="padding:8px 22px;border-radius:10px;background:#DB8622;color:#fff;font-weight:900;font-size:30px">NEWS</span>'
                '<span style="color:#ffffffaa;font-size:30px;font-weight:700">03.12.2026</span></div>')
    return news_kopf("03.12.2026")


# ================= Einstieg =================
y_r = pos(520, 200); gr_r = pos(500, 400)
S("s1", "frei-euro", CSS + gs.ring("r1", '<div style="font-size:%dpx;font-weight:900;color:#fff;line-height:1">€</div><div style="font-size:36px;font-weight:800;color:#ff8a1f">DIGITAL</div>' % pos(230, 190), CX - gr_r // 2, y_r, gr_r)
  + gross("n1", "DIGITALER EURO", y_r + gr_r + pos(40, 28), O, pos(92, 92)) + pille("p1", "Obergrenze fürs Guthaben?", pos(1230, 800), R, "#fff", pos(52, 50)),
  lambda a, d: KIT_JS + f' pop("#r1", {a}); pop("#n1", {a} + 0.3); pop("#p1", {cap("s1", 2)});', [(0.05, "bass-schlag")], bis="s2")
S("s2", "frei-euro", ti("t2", "Brüssel verhandelt", pos(640, 220), WH, pos(84, 90)) + pille("p2", "Digitaler Euro", pos(840, 420), O, "#111", pos(80, 84))
  + pille("p2b", "Einigung gesucht", pos(1000, 560), "#1d2330", "#fff", pos(56, 56)),
  lambda a, d: f'pop("#t2", {a}); pop("#p2", {cap("s2", 1)}); pop("#p2b", {cap("s2", 2)});')
cw = pos(900, 700); cx0 = pos(90, 330)
S("s3", "frei-euro", ti("t3", "Neu: eine digitale Form", pos(560, 230), WH, pos(70, 76))
  + kk("k3", "Zentralbank-Geld", [("r3a", "💶 Bargeld", "seit jeher", G), ("r3b", "📱 Digital", "neu", O)], pos(90, 610), pos(700, 400), pos(900, 700)),
  lambda a, d: f'pop("#t3", {a}); pop("#k3", {a} + 0.1); pop("#r3a", {cap("s3", 1)}); pop("#r3b", {cap("s3", 4)});')
S("s4", "frei-code-monitor", ti("t4", "Drei Fragen", pos(560, 230), O, pos(80, 90))
  + pille("p4a", "Ende des Bargelds?", pos(720, 400), "#1d2330", "#fff", pos(56, 60)) + pille("p4b", "Wer verdient daran?", pos(870, 520), "#1d2330", "#fff", pos(56, 60))
  + pille("p4c", "Was ändert sich für dich?", pos(1020, 640), O, "#111", pos(56, 60)),
  lambda a, d: f'pop("#t4", {a}); pop("#p4a", {cap("s4", 0)}); pop("#p4b", {cap("s4", 2)}); pop("#p4c", {cap("s4", 3)});')
S("s5", "frei-code-monitor", ti("t5", "Das klären wir", pos(560, 230), WH, pos(76, 84))
  + pille("p5a", "1 · Was ist das?", pos(720, 400), O, "#111", pos(58, 62)) + pille("p5b", "2 · Wann kommt es?", pos(870, 520), O, "#111", pos(58, 62))
  + pille("p5c", "3 · Was bedeutet es für dich?", pos(1020, 640), O, "#111", pos(58, 62)),
  lambda a, d: f'pop("#t5", {a}); pop("#p5a", {cap("s5", 1)}); pop("#p5b", {cap("s5", 2)}); pop("#p5c", {cap("s5", 3)});')

# ================= Kommentar (nur dieses Bild) =================
import news_look as nl  # noqa: E402
TXT = "Freust du dich auf den digitalen Euro?"
ky = pos(660, 360)
kom = (f'<div style="position:absolute;left:{(W - 1080) // 2}px;top:0;width:1080px;height:{H}px;transform:scale({pos(1.0, 1.55)});transform-origin:540px {ky + 190}px">'
       + nl.cta_overlay("co", "Kommentare", TXT, "Kommentieren", "DEINE MEINUNG", "IN DIE KOMMENTARE", ky) + '</div>')
S("s6", "frei-code-monitor", kom, lambda a, d: nl.cta_overlay_js("co", a + 0.2, len(TXT), SFX_CTA, 1.6), SFX_CTA)

# ================= Kapitel 2: Was ist der digitale Euro? =================
S("s7", "frei-smartphone", ti("t7", "Bargeld fürs Handy", pos(520, 190), WH, pos(70, 74))
  + gs.handy("h7", CX - pos(140, 520), pos(770, 290), pos(280, 230), '<div style="font-size:%dpx;font-weight:900;color:#fff;line-height:1">€</div><div style="font-size:34px;font-weight:800;color:#ff8a1f">digital</div>' % pos(140, 110))
  + wk("e7", "ezb.svg", pos(CX - 200, CX + 20), pos(630, 330), 400, 120),
  lambda a, d: f'pop("#t7", {a}); pop("#h7", {a} + 0.2); pop("#e7", {cap("s7", 3)});', bis="s8")
S("s8", "frei-smartphone", ti("t8", "Überall im Euroraum", pos(520, 190), WH, pos(66, 72)) + wk("f8", "flagge-eu.svg", CX - 190, pos(620, 300), 380, 220)
  + pille("p8a", "Online", pos(900, 560), O, "#111", pos(56, 60), pos(CX - 230, CX - 330)) + pille("p8b", "Offline", pos(900, 560), O, "#111", pos(56, 60), pos(CX + 230, CX))
  + pille("p8c", "Gesetzliches Zahlungsmittel", pos(1080, 700), G, "#fff", pos(54, 56)),
  lambda a, d: f'pop("#t8", {a}); pop("#f8", {a} + 0.1); pop("#p8a", {cap("s8", 2)}); pop("#p8b", {cap("s8", 2)} + 0.5); pop("#p8c", {cap("s9", 1)});', bis="s10")
S("s10", "frei-50euro", ti("t10", "Ergänzung, kein Ersatz", pos(520, 190), WH, pos(66, 72))
  + kk("k10", "Bezahlen in Zukunft", [("r10a", "💶 Bargeld", "bleibt", G), ("r10b", "📱 Digitaler Euro", "kommt dazu", O)], pos(90, 460), pos(640, 360), pos(900, 840))
  + pille("p10", "+  statt  −", pos(1130, 620), "#1d2330", "#fff", pos(58, 60)),
  lambda a, d: f'pop("#t10", {a}); pop("#k10", {a} + 0.15); pop("#r10a", {cap("s10", 1)}); pop("#r10b", {cap("s10", 3)}); pop("#p10", {cap("s10", 3)} + 0.6);')
lw, lh = pos(380, 420), pos(140, 200)
S("s11", "frei-smartphone", ti("t11", "Oft aus den USA", pos(520, 190), WH, pos(60, 66))
  + wk("v11", "visa.svg", pos(CX - lw // 2, 160), pos(600, 320), lw, lh) + wk("m11", "mastercard.svg", pos(CX - lw // 2, 760), pos(760, 320), lw, lh)
  + wk("pp11", "paypal.png", pos(CX - lw // 2, 1360), pos(920, 320), lw, lh) + wk("u11", "flagge-usa.svg", pos(CX - 110, CX - 130), pos(1090, 600), 220, 130),
  lambda a, d: f'pop("#t11", {a}); pop("#u11", {cap("s11", 3)}); pop("#v11", {cap("s11", 4)}); pop("#m11", {cap("s11", 5)}); pop("#pp11", {cap("s11", 5)} + 0.8);')
S("s12", "frei-frankfurt-nacht", ti("t12", "Unabhängiger werden", pos(520, 190), WH, pos(70, 76)) + wk("f12", "flagge-eu.svg", pos(CX - 190, CX - 520), pos(640, 280), 380, 220)
  + wk("b12", "bundesbank.png", pos(CX - 230, CX + 140), pos(910, 280), 460, 220) + pille("p12", "„Souveränität“", pos(1180, 620), O, "#111", pos(60, 64)),
  lambda a, d: f'pop("#t12", {a}); pop("#f12", {a} + 0.1); pop("#b12", {cap("s12", 2)}); pop("#p12", {cap("s12", 3)});')
S("s13", "frei-frankfurt-nacht", ti("t13", "Nicht allein", pos(520, 190), WH, pos(80, 86)) + emoji("e13", "🌍", CX - pos(180, 150), pos(660, 340), pos(360, 300))
  + pille("p13", "Viele Zentralbanken testen digitale Währungen", pos(1120, 730), "#1d2330", "#fff", pos(34, 50)),
  lambda a, d: f'pop("#t13", {a}); pop("#e13", {a} + 0.2); pop("#p13", {cap("s13", 3)});')

# ================= Vergleich =================
cwv, chv = pos(900, 540), pos(190, 400)
def vcard(id_, ico, titel, text, farbe, x, y):
    return (f'<div id="{id_}" class="kk" style="left:{x}px;top:{y}px;width:{cwv}px;height:{chv}px;border-color:{farbe}aa;text-align:{"left" if not QUER else "center"}">'
            f'<div style="font-size:{pos(64, 90)}px;line-height:1;{"float:left;margin-right:24px" if not QUER else ""}">{ico}</div>'
            f'<div style="font-weight:900;font-size:{pos(48, 52)}px;color:{farbe};{"" if not QUER else "margin-top:14px"}">{titel}</div>'
            f'<div style="font-weight:700;font-size:{pos(34, 36)}px;color:#e5e7eb;margin-top:8px;line-height:1.25;{"clear:both" if not QUER else ""}">{text}</div></div>')
S("s14", "frei-laptop", ti("t14", "Drei Wege zu bezahlen", pos(520, 190), WH, pos(66, 72)) + pille("p14", "Wo liegt der Unterschied?", pos(720, 420), "#1d2330", "#fff", pos(56, 60)),
  lambda a, d: f'pop("#t14", {a}); pop("#p14", {cap("s14", 2)});')
S("s15", "frei-laptop", ti("t15", "Bargeld · Karte · Digitaler Euro", pos(500, 180), WH, pos(52, 56))
  + vcard("c15a", "💶", "BARGELD", "anfassen · kein Internet · anonym", G, pos(90, 120), pos(580, 300))
  + vcard("c15b", "💳", "KARTE / HANDY", "Bank + Netz nötig · Anbieter wickelt ab", BL, pos(90, 690), pos(790, 300))
  + vcard("c15c", "📱", "DIGITALER EURO", "digital + offline · nahezu anonym", O, pos(90, 1260), pos(1000, 300))
  + pille("p15", "Digitaler Euro = Geld der Zentralbank", pos(1230, 780), "#1d2330", "#fff", pos(40, 44)),
  lambda a, d: f'pop("#t15", {a}); pop("#c15a", {cap("s15", 0)}); pop("#c15b", {cap("s16", 0)}); pop("#c15c", {cap("s17", 0)}); pop("#p15", {cap("s18", 1)});', bis="s19")

# ================= Kapitel 3: Fahrplan =================
items = [("19.12.2025", "EU-Staaten: Position", O, "s20", 1), ("9.7.2026", "EU-Parlament: Position", O, "s20", 3), ("18./19.11.2026", "7. Runde: keine Einigung", R, "s22", 1),
         ("Ende 2026", "Ziel: Einigung", G, "s24", 0), ("Mitte 2027", "Testlauf (EZB-Plan)", O, "s25", 1), ("ab 2029", "Start, frühestens", G, "s25", 3)]
tl_html = ti("t19", "Der Fahrplan", pos(500, 180), WH, pos(70, 76))
tl_js = ""
for i, (dat, txt, farbe, sid, idx) in enumerate(items):
    if QUER:
        x = 150 + i * 290
        tl_html += (f'<div id="i19{i}" style="position:absolute;left:{x}px;top:330px;width:270px;text-align:center;z-index:4;opacity:0">'
                    f'<div style="display:inline-block;padding:10px 18px;border-radius:40px;background:{farbe};color:#111;font-weight:900;font-size:30px;white-space:nowrap">{dat}</div>'
                    f'<div style="width:6px;height:60px;background:{farbe};margin:0 auto"></div>'
                    f'<div style="font-weight:800;font-size:36px;color:#fff;line-height:1.2">{txt}</div></div>')
    else:
        y = 560 + i * 98
        tl_html += (f'<div id="i19{i}" style="position:absolute;left:90px;top:{y}px;width:900px;height:84px;display:flex;align-items:center;gap:26px;z-index:4;opacity:0">'
                    f'<span style="width:330px;text-align:center;padding:8px 0;border-radius:40px;background:{farbe};color:#111;font-weight:900;font-size:32px;flex:none;white-space:nowrap">{dat}</span>'
                    f'<span style="font-weight:800;font-size:38px;color:#fff;line-height:1.15">{txt}</span></div>')
    tl_js += f' pop("#i19{i}", {cap(sid, idx)});'
tl_html += pille("p19a", "Trilog = Länder + Parlament + Kommission", pos(1190, 760), "#1d2330", "#fff", pos(36, 42))
tl_html += pille("p19b", "Streit: Haltegrenze + Gebühren", pos(1190, 760), R, "#fff", pos(42, 50))
S("s19", "frei-sitzung", tl_html, lambda a, d: f'pop("#t19", {a});' + tl_js + f' pop("#p19a", {cap("s21", 2)});' + weg("#p19a", st("s23") - 0.1) + f' pop("#p19b", {cap("s23", 2)});', bis="s26")
S("s26", "frei-sitzung", ti("t26", "Das kostet die EZB", pos(520, 190), WH, pos(70, 76)) + gross("n26a", "1,3 Mrd. €", pos(680, 300), O, pos(150, 170))
  + pille("p26a", "bis zum Start", pos(900, 520), "#1d2330", "#fff", pos(52, 54)) + gross("n26b", "320 Mio. €", pos(1010, 600), O, pos(110, 120)) + pille("p26b", "danach pro Jahr", pos(1170, 770), "#1d2330", "#fff", pos(52, 54)),
  lambda a, d: f'pop("#t26", {a}); pop("#n26a", {cap("s26", 1)}); pop("#p26a", {cap("s26", 2)}); pop("#n26b", {cap("s26", 4)}); pop("#p26b", {cap("s26", 4)} + 0.4);')

# ================= Kapitel 4: Haltegrenze =================
S("s27", "frei-frankfurt-nacht", ti("t27", "Die Haltegrenze", pos(640, 330), O, pos(96, 130)) + pille("p27", "Größter Streitpunkt", pos(900, 560), "#1d2330", "#fff", pos(56, 60)),
  lambda a, d: f'pop("#t27", {a}); pop("#p27", {cap("s27", 1)});')
jw, jh = pos(400, 420), pos(480, 460)
jx1, jx2 = pos(110, CX - 560), pos(560, CX + 140)
jy = pos(620, 270)
def glas(id_, x, w, h, fuellung, farbe, linie_y=None, beschr=""):
    li = (f'<div id="{id_}-l" style="position:absolute;left:-30px;right:-30px;top:{linie_y}px;border-top:8px dashed {R};filter:drop-shadow(0 0 10px {R});z-index:5"></div>' if linie_y is not None else "")
    return (f'<div id="{id_}" style="position:absolute;left:{x}px;top:{jy}px;width:{w}px;height:{h}px;border:8px solid #ffffff88;border-top:none;border-radius:0 0 40px 40px;z-index:3">'
            f'<div style="position:absolute;left:0;right:0;bottom:0;height:{fuellung}px;background:linear-gradient(180deg,{farbe},{farbe}88);border-radius:0 0 30px 30px;box-shadow:0 0 40px {farbe}77"></div>{li}'
            f'<div style="position:absolute;left:-40px;right:-40px;top:{h + 20}px;text-align:center;font-weight:900;font-size:{pos(40, 42)}px;color:#fff">{beschr}</div></div>')
S("s28", "frei-frankfurt-nacht", ti("t28", "Obergrenze fürs Guthaben", pos(500, 160), WH, pos(60, 64))
  + glas("g28a", jx1, jw, jh, jh * 0.62, O, jh * 0.38, "Digitaler Euro") + pille("c28a", "Obergrenze", jy + 40, R, "#fff", 36, jx1 + jw // 2)
  + glas("g28b", jx2, jw, jh, jh * 0.95, G, None, "Bargeld") + emoji("e28", "∞", jx2 + jw // 2 - 90, jy + 150, 180) + pille("c28b", "keine Grenze", jy + 40, G, "#fff", 36, jx2 + jw // 2),
  lambda a, d: f'pop("#t28", {a}); pop("#g28a", {cap("s28", 1)}); tl.fromTo("#g28a-l", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.5 }}, {cap("s28", 1)} + 0.5); pop("#c28a", {cap("s28", 1)} + 0.9);'
               f' pop("#g28b", {cap("s28", 4)}); pop("#e28", {cap("s28", 4)} + 0.3); pop("#c28b", {cap("s28", 5)});', bis="s29")
bw = pos(880, 1300); bx = (W - bw) // 2; by = pos(780, 420)
S("s29", "frei-frankfurt-nacht", ti("t29", "Wie hoch soll sie sein?", pos(520, 190), WH, pos(66, 72))
  + f'<div id="b29" style="position:absolute;left:{bx}px;top:{by}px;width:{bw}px;height:60px;border-radius:30px;background:linear-gradient(90deg,{G},{O},{R});box-shadow:0 0 50px #ff8a1f66;z-index:4"></div>'
  + f'<div id="a29" class="tt" style="left:{bx - 20}px;width:300px;text-align:left;top:{by + 80}px;font-size:{pos(60, 66)}px;color:{G}">500 €</div>'
  + f'<div id="z29" class="tt" style="left:{bx + bw - 300}px;width:320px;text-align:right;top:{by + 80}px;font-size:{pos(60, 66)}px;color:{R}">3.000 €</div>'
  + stempel("s29x", "NOCH NICHT BESCHLOSSEN", CX, pos(1100, 650), O, pos(46, 54), -4) + pille("p29", "Parlament: Kommission legt später fest", pos(1215, 780), "#1d2330", "#fff", pos(36, 42)) + pille("p29b", "Offline: eigene Grenzen", pos(1215, 780), "#1d2330", "#fff", pos(36, 42)),
  lambda a, d: (f'pop("#t29", {a}); tl.fromTo("#b29", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.7, transformOrigin: "0% 50%" }}, {cap("s29", 3)}); pop("#a29", {cap("s29", 4)}); pop("#z29", {cap("s29", 4)} + 0.3);'
                f' stempeln("#s29x", {cap("s29", 5)}); pop("#p29", {cap("s30", 3)});'
                + weg("#p29", cap("s31", 0) - 0.05) + f' pop("#p29b", {cap("s31", 0)});'), bis="s32")
S("s32", "frei-frankfurt-nacht", ti("t32", "Warum eine Grenze?", pos(520, 190), WH, pos(66, 72))
  + pille("p32a", "BEZAHLEN ✓", pos(720, 330), G, "#fff", pos(70, 80), pos(CX, CX - 300)) + pille("p32b", "SPAREN ✗", pos(900, 330), R, "#fff", pos(70, 80), pos(CX, CX + 300))
  + pille("p32c", "Sonst: Geld fließt von den Banken ab", pos(1090, 600), "#1d2330", "#fff", pos(40, 46)),
  lambda a, d: f'pop("#t32", {a}); pop("#p32a", {cap("s32", 2)}); pop("#p32b", {cap("s32", 3)}); pop("#p32c", {cap("s32", 5)});')
hmax = pos(420, 440); bwid = pos(220, 240); bxx = pos(200, CX - 520); base = pos(1180, 760)
h30, h5 = int(hmax * 3000 / 3500), int(hmax * 500 / 3500)
S("s33", "frei-frankfurt-nacht", ti("t33", "Beispiel: Einkauf 3.500 €", pos(520, 190), WH, pos(60, 66))
  + f'<div id="w33a" style="position:absolute;left:{bxx}px;top:{base - h30}px;width:{bwid}px;height:{h30}px;border-radius:0 0 12px 12px;background:linear-gradient(180deg,{O},{O}aa);box-shadow:0 0 40px {O}77;z-index:4;transform-origin:50% 100%"></div>'
  + f'<div id="w33b" style="position:absolute;left:{bxx}px;top:{base - h30 - h5}px;width:{bwid}px;height:{h5}px;border-radius:12px 12px 0 0;background:linear-gradient(180deg,{BL},{BL}aa);box-shadow:0 0 40px {BL}77;z-index:4"></div>'
  + f'<div id="l33a" style="position:absolute;left:{bxx + bwid + 30}px;top:{base - h30 // 2 - 40}px;font-weight:900;font-size:{pos(44, 48)}px;color:{O};z-index:5;white-space:nowrap">Grenze 3.000 €<br><span style="font-size:{pos(32, 36)}px;color:#fff">im digitalen Euro</span></div>'
  + f'<div id="l33b" style="position:absolute;left:{bxx + bwid + 30}px;top:{base - h30 - h5 - 30}px;font-weight:900;font-size:{pos(44, 48)}px;color:{BL};z-index:5;white-space:nowrap">+ 500 €<br><span style="font-size:{pos(32, 36)}px;color:#fff">vom Girokonto</span></div>'
  + pille("p33", "Bezahlen klappt · Sparen ist begrenzt", base + pos(50, 30), "#1d2330", "#fff", pos(40, 44)),
  lambda a, d: (f'pop("#t33", {a}); tl.fromTo("#w33a", {{ scaleY: 0 }}, {{ scaleY: 1, duration: 0.7 }}, {cap("s33", 1)}); pop("#l33a", {cap("s33", 1)} + 0.5);'
                f' pop("#w33b", {cap("s34", 2)}); pop("#l33b", {cap("s34", 2)} + 0.2); pop("#p33", {cap("s35", 1)});'), bis="s36")

# ================= Kapitel 5: Datenschutz =================
S("s36", "frei-code-monitor", ti("t36", "Sieht der Staat alles?", pos(560, 230), WH, pos(80, 90)) + emoji("e36", "👁️", CX - pos(160, 160), pos(780, 330), pos(320, 300))
  + pille("p36", "Die größte Sorge", pos(1180, 740), "#1d2330", "#fff", pos(52, 56)),
  lambda a, d: f'pop("#t36", {a}); pop("#e36", {a} + 0.3); pop("#p36", {cap("s36", 3)});')
cw2 = pos(900, 760); ch2 = pos(300, 330)
S("s37", "frei-code-monitor", ti("t37", "Offline vs. online", pos(500, 180), WH, pos(66, 72))
  + kk("k37a", "OFFLINE", [("r37a", "Privatsphäre", "nahezu anonym", G), ("r37b", "wie", "Bargeld", G)], pos(90, 170), pos(660, 300), cw2)
  + kk("k37b", "ONLINE", [("r37c", "läuft über", "deine Bank", O), ("r37d", "anonym?", "nein", R)], pos(90, 1000), pos(1000, 300), cw2)
  + wk("b37", "bundesbank.png", pos(760, 700), pos(668, 312), 200, 84),
  lambda a, d: (f'pop("#t37", {a}); pop("#k37a", {cap("s37", 1)}); pop("#r37a", {cap("s37", 1)} + 0.3); pop("#r37b", {cap("s37", 2)}); pop("#b37", {cap("s37", 3)});'
                f' pop("#k37b", {cap("s38", 0)}); pop("#r37c", {cap("s38", 1)}); pop("#r37d", {cap("s38", 2)});'), bis="s39")
S("s39", "frei-code-monitor", ti("t39", "Gerücht: Ablaufdatum?", pos(560, 220), WH, pos(70, 76)) + emoji("e39", "⏳", CX - 150, pos(740, 320), 300)
  + stempel("s39x", "KEINE GRUNDLAGE", CX, pos(1130, 690), R, pos(70, 80), -6) + pille("p39", "Das Gesetz entscheidet", pos(1230, 800), "#1d2330", "#fff", pos(44, 46)),
  lambda a, d: f'pop("#t39", {a}); pop("#e39", {a} + 0.3); stempeln("#s39x", {cap("s39", 3)}); pop("#p39", {cap("s40", 2)});', bis="s41")

# ================= Kapitel 6: Wer verdient? =================
S("s41", "frei-frankfurt-staedel", ti("t41", "Wer verdient? Wer verliert?", pos(640, 330), WH, pos(78, 100)) + emoji("e41", "⚖️", CX - 140, pos(1000, 520), 280),
  lambda a, d: f'pop("#t41", {a}); pop("#e41", {a} + 0.3);')
cw3 = pos(900, 580); ch3 = pos(220, 440)
def pcard(id_, ico, titel, zeilen, farbe, x, y):
    t = "".join(f'<div id="{id_}{i}" style="font-weight:800;font-size:{pos(36, 40)}px;color:#e5e7eb;margin-top:8px;opacity:0">{z}</div>' for i, z in enumerate(zeilen))
    return (f'<div id="{id_}" class="kk" style="left:{x}px;top:{y}px;width:{cw3}px;border-color:{farbe}aa"><div style="font-weight:900;font-size:{pos(48, 52)}px;color:{farbe}">{ico} {titel}</div>{t}</div>')
S("s42", "frei-frankfurt-staedel", ti("t42", "Die Gewinner und Verlierer", pos(500, 180), WH, pos(60, 66))
  + pcard("c42a", "🙂", "DU", ["Grundfunktionen weitgehend kostenlos", "Banken: Zusatzleistungen bepreisen?"], G, pos(90, 90), pos(560, 280))
  + pcard("c42b", "🏪", "HÄNDLER", ["Gebühren noch offen", "Bankenverband: max. 0,2 %"], O, pos(90, 680), pos(780, 280))
  + pcard("c42c", "🏦", "BANKEN & CO.", ["Sorge: Geld fließt ab", "US-Anbieter: Konkurrenz aus Europa"], R, pos(90, 1270), pos(1000, 280))
  + pille("p42", "Günstiger fürs Bezahlen? Offen.", pos(1210, 790), "#1d2330", "#fff", pos(40, 46)),
  lambda a, d: (f'pop("#t42", {a}); pop("#c42a", {cap("s42", 0)}); pop("#c42a0", {cap("s42", 1)}); pop("#c42a1", {cap("s42", 4)}); pop("#c42b", {cap("s43", 0)}); pop("#c42b0", {cap("s43", 1)});'
                f' pop("#c42b1", {cap("s43", 4)}); pop("#p42", {cap("s44", 0)}); pop("#c42c", {cap("s45", 0)}); pop("#c42c0", {cap("s45", 1)}); pop("#c42c1", {cap("s45", 3)});'), bis="s46")

# ================= Mythen =================
def myth(id_, text, tag, x, y, w):
    return (f'<div id="{id_}" class="kk" style="left:{x}px;top:{y}px;width:{w}px;height:{pos(160, 150)}px;opacity:0">'
            f'<span style="font-weight:800;font-size:{pos(38, 44)}px;color:#e5e7eb">{text}</span></div>' + stempel(id_ + "x", tag, x + w - pos(200, 250), y + pos(112, 100), R, pos(34, 40), -5))
mw = pos(900, 1500); mx = (W - mw) // 2
S("s46", "frei-euro", ti("t46", "Drei Mythen", pos(500, 180), O, pos(86, 94))
  + myth("m46a", "„Bargeld wird abgeschafft“", "FALSCH", mx, pos(600, 300), mw) + myth("m46b", "„Der Staat sieht jeden Einkauf“", "SO NICHT", mx, pos(810, 480), mw)
  + myth("m46c", "„Das Geld bekommt ein Ablaufdatum“", "OHNE GRUNDLAGE", mx, pos(1020, 660), mw),
  lambda a, d: (f'pop("#t46", {a}); pop("#m46a", {cap("s46", 2)}); stempeln("#m46ax", {cap("s46", 3)}); pop("#m46b", {cap("s47", 0)}); stempeln("#m46bx", {cap("s47", 2)});'
                f' pop("#m46c", {cap("s48", 0)}); stempeln("#m46cx", {cap("s48", 2)});'), bis="s49")

# ================= Kapitel 7: Für dich =================
def chk(id_, nr, text, y, farbe=O):
    return (f'<div id="{id_}" style="position:absolute;left:{(W - pos(900, 1300)) // 2}px;top:{y}px;width:{pos(900, 1300)}px;display:flex;align-items:center;gap:26px;z-index:4;opacity:0">'
            f'<span style="width:90px;height:90px;border-radius:50%;background:{farbe};color:#111;font-weight:900;font-size:56px;display:flex;align-items:center;justify-content:center;flex:none">{nr}</span>'
            f'<span style="font-weight:900;font-size:{pos(48, 56)}px;color:#fff;line-height:1.1">{text}</span></div>')
S("s49", "frei-euro", ti("t49", "Was heißt das für dich?", pos(500, 180), WH, pos(70, 76))
  + chk("k49a", "1", "Bargeld bleibt (Annahmepflicht)", pos(640, 290)) + chk("k49b", "2", "Du musst nichts tun", pos(790, 420))
  + chk("k49c", "3", "Beobachten: Grenze · Gebühren · Datenschutz", pos(940, 550))
  + pille("p49a", "Erspartes bleibt, wo es ist", pos(1160, 710), G, "#fff", pos(40, 44), pos(CX, CX - 330)) + pille("p49b", "Weitere Runden im Dezember", pos(1160, 710), "#1d2330", "#fff", pos(40, 44), pos(CX, CX + 330)),
  lambda a, d: (f'pop("#t49", {a}); pop("#k49a", {cap("s50", 0)}); pop("#k49b", {cap("s51", 0)}); pop("#p49a", {cap("s51", 3)}); pop("#k49c", {cap("s52", 0)}); pop("#p49b", {cap("s53", 2)});'), bis="s54")


def merk(sid):
    html = (ti("tm", "Merk dir", pos(520, 200), O, pos(80, 90))
            + kk("km", "Der digitale Euro", [("rm", "Zusatz zum Bargeld, kein Ersatz", "", O)], pos(90, 330), pos(660, 340), pos(900, 1260))
            + pille("pm", "Die Details entscheiden", pos(1000, 580), "#1d2330", "#fff", pos(54, 58)))
    return html, lambda a, d: f'pop("#tm", {a}); pop("#km", {a} + 0.15); pop("#pm", {cap(sid, 3)});'


def cta(sid, statisch=False):
    html = (beagle(f"fl{sid}", pos(520, 150)) + gross(f"n{sid}", 'HundeFinanz<span style="color:#ff8a1f">Tv</span>', pos(940, 580), WH, pos(64, 72))
            + pille(f"c{sid}", "+ Folgen", pos(1060, 700), O, "#fff", pos(58, 64), pos(CX - 0, CX - 250)) + pille(f"t{sid}", "Video teilen ↗", pos(1190, 700), "#1d2330", "#fff", pos(52, 58), pos(CX, CX + 250)))
    if statisch:
        return html, lambda a, d: ""
    return html, lambda a, d: f'pop("#fl{sid}", {a}); pop("#n{sid}", {a} + 0.2); pop("#c{sid}", {cap(sid, 3)}); pop("#t{sid}", {cap(sid, 0)} + 0.4);'


h, j = merk("s54")
S("s54", "frei-euro", h, j)
h, j = cta("s55")
S("s55", "frei-code-monitor", h, j, [(cap("s55", 3), "klick")])
h, j = cta("s56", True)
S("s56", "frei-code-monitor", h, j)

html, code = ls.szene(querformat=QUER, hell=False)
K.SZ.append((T0, T0 + ls.DAUER, html, code, 7))
K.SFX.extend(ls.sounds(T0))
K.SZ.append((0.0, K.dauer, kopf(), lambda a, d: "", 8))

if __name__ == "__main__":
    gs.build(HERE, K.SZ, K.SFX)
    nl.ohne_untertitel_zwischen(HERE, st("s6"), st("s7"))  # kein Untertitel beim Kommentar-Bild
