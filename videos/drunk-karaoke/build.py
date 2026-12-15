"""Baut index.html: 3D-Film (assets/scene.mp4) + Stimme + Musik + Wort-Untertitel + Zähler + Folgen-Knopf."""
import json

DUR = 67.4
words = json.load(open("words.json"))

# Zahlen als Ziffern zeigen
MERGE = {("THREE", "AM"): "3 AM", ("FUCKING",): "F*CKING", ("FUCK",): "F*CK", ("SIX", "AM"): "6 AM", ("SHUT", "UP"): "SHUT UP!"}
caps, i = [], 0
while i < len(words):
    hit = None
    for k, v in MERGE.items():
        if tuple(w["w"] for w in words[i:i + len(k)]) == k:
            hit = (k, v)
            break
    if hit:
        k, v = hit
        caps.append({"w": v, "s": words[i]["s"], "end": words[i + len(k) - 1]["end"]})
        i += len(k)
    else:
        caps.append({"w": words[i]["w"], "s": words[i]["s"], "end": words[i]["end"]})
        i += 1

WHITE = {"YOU'RE", "IT'S", "AND", "BUT", "THE", "IS", "SO", "YOU", "UP", "A", "INTO", "ON", "IN", "HE", "HIM", "OF",
         "OUT", "JUST", "CAN'T", "FIND", "HEY", "THERE'S", "DON'T", "HALF", "YOU'RE", "WITH", "ONTO", "THEN", "THROUGH", "HAVE", "WERE", "THERE", "THEY", "WHOLE", "SOMETHING", "BY", "HAS", "CALLS", "INSIDE", "OUTSIDE", "EVERYBODY", "NOW", "HE'S", "YOUR", "ARE", "WHAT", "DON'T", "WHERE", "STILL", "F*CKING", "F*CK", "ALL", "ARE", "IT'S", "LIKE", "RIGHT", "AT", "TO", "GET", "ONE", "FROM", "PAST", "IT", "EVERY", "COMES", "WHOLE", "BELOW", "OFF", "WITH", "HIS", "HER", "TOO", "WE", "HERE'S", "THE", "AT", "SAYS", "NOW", "IS"}

POPS = [("&#9835;", 6.7, 1.0, 330, -8), ("&#9835; &#9834;", 9.0, 1.2, 300, 6), ("CLICK! CLICK!", 9.6, 1.4, 380, -5),
        ("AWOOOOO!", 13.0, 1.8, 300, 5), ("&#9835;&#9835;&#9835;", 18.6, 1.3, 300, -6), ("WEE-OO! WEE-OO!", 30.6, 2.4, 340, 5),
        ("...", 33.9, 1.0, 330, 0), ("&#9835;", 39.4, 1.2, 300, -6), ("BOOM! BOOM!", 41.7, 1.6, 340, 6),
        ("TSSS!", 43.3, 0.7, 300, -5), ("VROOOM", 51.2, 1.4, 360, -5), ("SCRIBBLE!", 58.9, 1.2, 330, 5),
        ("HOOOONK!!", 63.6, 1.6, 300, -6), ("HOOONK!", 65.5, 1.2, 330, 6)]
cap_html, cap_js = [], []
for n, (w, s0, d0, top, rot) in enumerate(POPS):
    cap_html.append(f'      <div id="p{n}" class="clip pop" data-start="{s0}" data-duration="{d0}" style="top:{top}px"><span class="pw" style="transform:rotate({rot}deg)">{w}</span></div>')
    cap_js.append(f'tl.fromTo("#p{n} .pw", {{scale: 0.3}}, {{scale: 1, duration: 0.18, ease: "back.out(4)"}}, {s0});')
for n, c in enumerate(caps):
    s = round(c["s"], 3)
    d = round(min(c["end"], c["s"] + 1.4) - c["s"], 3)
    if n + 1 < len(caps):
        d = round(max(0.12, min(d, caps[n + 1]["s"] - c["s"])), 3)
    cls = "w" if c["w"] in WHITE else "w y"
    cap_html.append(f'      <div id="c{n}" class="clip cap" data-start="{s}" data-duration="{d}"><span class="{cls}">{c["w"]}</span></div>')
    cap_js.append(f'tl.fromTo("#c{n} .w", {{scale: 0.72}}, {{scale: 1, duration: 0.12, ease: "back.out(3)"}}, {s});')

html = f"""<!doctype html>
<html lang="en" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #000; }}
      #root {{ position: relative; width: 1080px; height: 1920px; background: #000; overflow: hidden; }}
      #film {{ position: absolute; inset: 0; width: 1080px; height: 1920px; object-fit: cover; }}
      .cap {{ position: absolute; left: 0; top: 1060px; width: 1080px; height: 200px; display: flex;
              align-items: center; justify-content: center; z-index: 20; }}
      .cap .w {{ display: inline-block; font-family: "Archivo Black", sans-serif; font-size: 104px; color: #fff;
                letter-spacing: 1px; -webkit-text-stroke: 10px #000; paint-order: stroke fill;
                text-shadow: 0 8px 0 rgba(0,0,0,0.55); }}
      .cap .y {{ color: #e9ff3b; }}
      .pop {{ position: absolute; left: 0; width: 1080px; height: 200px; display: flex; align-items: center;
              justify-content: center; z-index: 19; }}
      .pop .pw {{ display: inline-block; font-family: "Archivo Black", sans-serif; font-size: 96px; color: #ff4d3a;
                 -webkit-text-stroke: 9px #fff; paint-order: stroke fill; text-shadow: 0 7px 0 rgba(0,0,0,0.5); }}
      #meter {{ position: absolute; left: 190px; top: 520px; width: 700px; height: 330px; z-index: 15;
                background: #121212; border: 10px solid #2b2b2b; border-radius: 28px;
                box-shadow: 0 20px 50px rgba(0,0,0,0.6); }}
      #meter .lab {{ position: absolute; left: 44px; top: 30px; font-family: "Archivo Black", sans-serif;
                     font-size: 40px; color: #bbb; letter-spacing: 3px; }}
      #meter .lab2 {{ position: absolute; right: 44px; top: 30px; font-family: "Archivo Black", sans-serif;
                      font-size: 40px; color: #bbb; letter-spacing: 3px; }}
      #meter .num {{ position: absolute; left: 0; width: 700px; top: 105px; text-align: center;
                     font-family: "Archivo Black", sans-serif; font-size: 100px; color: #ff3b30;
                     text-shadow: 0 0 30px rgba(255,59,48,0.6); }}
      #follow {{ position: absolute; left: 430px; top: 300px; width: 220px; height: 260px; z-index: 18; }}
      #follow .av {{ position: absolute; left: 0; top: 0; width: 220px; height: 220px; border-radius: 50%;
                     border: 8px solid #fff; background: #f5d33a; overflow: hidden; }}
      #follow .av img {{ width: 100%; height: 100%; object-fit: cover; }}
      #follow .badge {{ position: absolute; left: 80px; top: 186px; width: 64px; height: 64px; border-radius: 50%;
                        background: #fe2c55; color: #fff; font-family: "Archivo Black", sans-serif; font-size: 50px;
                        line-height: 62px; text-align: center; border: 5px solid #fff; }}
      #follow .ok {{ background: #fff; color: #fe2c55; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-width="1080" data-height="1920" data-start="0" data-duration="{DUR}">
      <video id="film" class="clip" src="assets/scene.mp4" data-start="0" data-duration="{DUR}" data-track-index="0" muted playsinline></video>
      <audio id="voice" class="clip" src="assets/voice.wav" data-start="0" data-track-index="1" data-volume="1"></audio>
      <audio id="music" class="clip" src="assets/music.wav" data-start="0" data-duration="{DUR}" data-track-index="2" data-volume="0.13" data-fade-out="1"></audio>
      <div id="meter" class="clip" data-start="47.1" data-duration="3.6" data-track-index="3">
        <div class="box"><div class="lab">VIEWS</div><div class="lab2">&#9650; LIVE</div><div class="num" id="num">0</div></div>
      </div>
      <div id="follow" class="clip" data-start="29.0" data-duration="1.9" data-track-index="4">
        <div class="inner">
          <div class="av"><img src="assets/avatar.png" alt="" /></div>
          <div class="badge plus">+</div>
          <div class="badge ok" style="opacity:0">&#10003;</div>
        </div>
      </div>
      <div id="caps" data-track-kind="captions">
{chr(10).join(cap_html)}
      </div>
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
{chr(10).join('      ' + j for j in cap_js)}
      tl.fromTo("#meter .box", {{scale: 0.4, opacity: 0}}, {{scale: 1, opacity: 1, duration: 0.25, ease: "back.out(2)"}}, 47.1);
      const cnt = {{ v: 0 }};
      const upd = () => {{ document.getElementById("num").textContent = Math.round(cnt.v).toLocaleString("en-US"); }};
      tl.to(cnt, {{ v: 1000000, duration: 0.4, ease: "power2.out", onUpdate: upd }}, 47.3);
      tl.to(cnt, {{ v: 5000000, duration: 0.5, ease: "power2.out", onUpdate: upd }}, 48.5);
      tl.to(cnt, {{ v: 10000000, duration: 0.5, ease: "power2.out", onUpdate: upd }}, 49.5);
      tl.fromTo("#follow .inner", {{scale: 0, opacity: 0}}, {{scale: 1, opacity: 1, duration: 0.3, ease: "back.out(2)"}}, 29.0);
      tl.to("#follow .plus", {{opacity: 0, duration: 0.1}}, 29.9);
      tl.fromTo("#follow .ok", {{opacity: 0, scale: 0.4}}, {{opacity: 1, scale: 1, duration: 0.2, ease: "back.out(3)"}}, 29.9);
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
open("index.html", "w").write(html)
print(len(caps), "Untertitel")
