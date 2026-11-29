"""Kommentar-Karte (Nutzer 29.11.) im Stil der Folgen-Karte (cta-pro-3) für sauber_bau.py.
szene.json: "kommentar": [[start, dauer, "Frage-Zeile", "Beispiel-Kommentar"], ...]
Eine Glas-Karte mit Sprechblase, der Frage und einem Kommentarfeld, in das ein Beispiel getippt wird (+ Herz)."""
BUBBLE = ('<svg viewBox="0 0 100 100" width="118" height="118"><path d="M14 16 L86 16 Q94 16 94 24 L94 62 Q94 70 86 70 L44 70 L24 88 L28 70 L14 70 Q6 70 6 62 L6 24 Q6 16 14 16 Z" '
          'fill="none" stroke="#ffe7a8" stroke-width="6" stroke-linejoin="round"/><circle class="kd" cx="32" cy="43" r="6" fill="#ffd06a"/><circle class="kd" cx="50" cy="43" r="6" fill="#ffd06a"/><circle class="kd" cx="68" cy="43" r="6" fill="#ffd06a"/></svg>')
CSS = """
.km-box { transform-origin: 540px 995px; transform: translateY(330px) scale(.68); }
.km-wrap { position: absolute; left: 140px; top: 760px; width: 800px; z-index: 30; }
.km { position: relative; width: 800px; padding: 128px 52px 50px; border-radius: 52px; text-align: center; overflow: hidden; font-family: "Inter Display", Inter, sans-serif; color: #fff;
  background: linear-gradient(180deg, rgba(30,34,48,.74), rgba(10,12,20,.82)); border: 1.5px solid rgba(255,255,255,.16); backdrop-filter: blur(26px) saturate(1.2); -webkit-backdrop-filter: blur(26px) saturate(1.2);
  box-shadow: 0 40px 100px rgba(0,0,0,.6), inset 0 1px 0 rgba(255,255,255,.18); }
.km-ic { position: absolute; left: 50%; top: -100px; width: 200px; height: 200px; margin-left: -100px; z-index: 3; border-radius: 50%; background: radial-gradient(circle at 50% 40%, #2a2f42, #0e1018); display: flex; align-items: center; justify-content: center; box-shadow: 0 0 0 8px rgba(12,14,22,.9), 0 20px 50px rgba(0,0,0,.6); }
.km-ring { position: absolute; inset: -9px; border-radius: 50%; background: conic-gradient(from 0deg, #ffe7a8, rgba(255,231,168,.1), #ffd06a, rgba(255,231,168,.1), #ffe7a8);
  -webkit-mask: radial-gradient(farthest-side, transparent calc(100% - 5px), #000 calc(100% - 4px)); mask: radial-gradient(farthest-side, transparent calc(100% - 5px), #000 calc(100% - 4px)); }
.km .q { font-size: 58px; font-weight: 900; letter-spacing: -1px; line-height: 1.08; } .km .s { font: 600 34px Inter, sans-serif; color: rgba(255,255,255,.66); margin: 12px 0 34px; }
.km .f { position: relative; display: flex; align-items: center; gap: 22px; height: 112px; padding: 0 30px; border-radius: 56px; background: rgba(255,255,255,.1); border: 1.5px solid rgba(255,255,255,.18); text-align: left; }
.km .av { flex: none; width: 66px; height: 66px; border-radius: 50%; background: linear-gradient(135deg, #7ab8ff, #a78bfa); }
.km .tx { flex: 1; font: 600 40px Inter, sans-serif; color: #fff; white-space: nowrap; overflow: hidden; }
.km .cur { display: inline-block; width: 3px; height: 42px; margin-left: 4px; background: #ffd06a; vertical-align: middle; }
.km .ht { flex: none; font-size: 54px; opacity: 0; }
"""
def _ids(i): return f"km{i}"
def html(i, s, d, q, ex):
    k = _ids(i)
    return (f'<div id="{k}-box" class="km-box clip" data-start="{s}" data-duration="{d}" data-track-index="{11 + i}"><div id="{k}-wrap" class="km-wrap"><div class="km-ic"><div class="km-ring"></div>{BUBBLE}</div>'
            f'<div class="km" id="{k}"><div class="q">{q}</div><div class="s">Schreib es in die Kommentare 👇</div>'
            f'<div class="f"><div class="av"></div><div class="tx"><span id="{k}-t" data-full="{ex}"></span><span class="cur" id="{k}-c"></span></div><div class="ht" id="{k}-h">❤️</div></div></div></div></div>')
def js(i, s, d, q, ex):
    k = _ids(i); n = len(list(ex)); t0 = s + 1.0; dt = min(1.8, 0.06 * n)
    return f"""
      tl.fromTo("#{k}-wrap", {{ opacity: 0, y: 120, scale: 0.92 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.7, ease: "expo.out" }}, {s});
      tl.fromTo("#{k}-wrap .km-ring", {{ rotation: 0 }}, {{ rotation: 200, duration: {d}, ease: "none" }}, {s});
      tl.fromTo("#{k} .q, #{k} .s, #{k} .f", {{ opacity: 0, y: 24 }}, {{ opacity: 1, y: 0, duration: 0.45, stagger: 0.08, ease: "power3.out" }}, {s + 0.2});
      tl.fromTo("#{k}-wrap .kd", {{ y: 0 }}, {{ y: -7, duration: 0.25, stagger: 0.1, yoyo: true, repeat: 5, ease: "sine.inOut" }}, {s + 0.3});
      tl.fromTo({{ n: 0 }}, {{ n: 0 }}, {{ n: {n}, duration: {dt:.2f}, ease: "none", onUpdate: function () {{ const e = document.getElementById("{k}-t"); e.textContent = Array.from(e.dataset.full).slice(0, Math.round(this.targets()[0].n)).join(""); }} }}, {t0});
      tl.fromTo("#{k}-c", {{ opacity: 1 }}, {{ opacity: 0, duration: 0.3, yoyo: true, repeat: {int(d * 1.5)}, ease: "steps(1)" }}, {s + 0.6});
      tl.fromTo("#{k}-h", {{ opacity: 0, scale: 0.3 }}, {{ opacity: 1, scale: 1, duration: 0.45, ease: "back.out(3)" }}, {t0 + dt + 0.3});
      tl.to("#{k}-wrap", {{ opacity: 0, y: 40, scale: 0.96, duration: 0.45, ease: "power2.in" }}, {s + d - 0.5});
"""
def apply(h, items):
    css, hh, jj = CSS, "", ""
    for i, it in enumerate(items):
        s, d, q = it[0], it[1], it[2]; ex = it[3] if len(it) > 3 else "Schwarze Löcher! 🕳️"
        hh += html(i, s, d, q, ex) + "\n      "; jj += js(i, s, d, q, ex)
    h = h.replace("</style>", css + "</style>", 1)
    h = h.replace('<audio id="voice"', hh + '<audio id="voice"', 1)
    h = h.replace("      tl.to({}, { duration: 0.01 }", jj + "      tl.to({}, { duration: 0.01 }", 1)
    return h
