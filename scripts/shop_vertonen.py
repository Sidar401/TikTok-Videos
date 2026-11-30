#!/usr/bin/env python3
"""Shop-Video mit Novaro-Stimme vertonen und Szenen an die Sätze anpassen.

    python3 scripts/shop_vertonen.py shop/<ordner>/<video>.json sprechtext.txt

- sprechtext.txt: ein Satz pro Zeile. Zeile i gehört zu Szene i, letzte Zeile(n) zur Endkarte.
- erzeugt die Stimme (scripts/shop_stimme.py: erster Satz lauter), setzt Szenenlängen nach den
  Satzanfängen, Endkarte bis Stimmende + 1 s, baut das Video (scripts/shop_studio.py).
"""
import json, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
cfg_p, txt_p = Path(sys.argv[1]), Path(sys.argv[2])
cfg = json.loads(cfg_p.read_text())
proj = ROOT / "videos" / cfg["name"]
proj.mkdir(parents=True, exist_ok=True)
lines = [l.strip() for l in txt_p.read_text().splitlines() if l.strip()]
(proj / "sprechtext.txt").write_text("\n".join(lines) + "\n")
subprocess.run([sys.executable, str(ROOT / "scripts/shop_stimme.py"), str(proj), str(proj / "sprechtext.txt")], check=True)

al = json.loads((proj / "alignment.json").read_text())["alignment"]
starts, ends = al["character_start_times_seconds"], al["character_end_times_seconds"]
pos, line_start = 0, []
for l in lines:
    line_start.append(starts[min(pos, len(starts) - 1)])
    pos += len(l) + 1
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                            str(proj / "assets/voice.wav")], capture_output=True, text=True).stdout)
n = len(cfg["szenen"])
cut = [0.0] + [max(line_start[i] - 0.1, 0) for i in range(1, n + 1)]  # Szene i beginn kurz vor Satz i
for i, sz in enumerate(cfg["szenen"]):
    sz["dur"] = round(cut[i + 1] - cut[i], 2)
cfg["ende"] = round(max(dur - cut[n], 2.5) + 1.0, 2)
cfg["stimme"] = True
cfg_p.write_text(json.dumps(cfg, ensure_ascii=False, indent=1))
subprocess.run([sys.executable, str(ROOT / "scripts/shop_studio.py"), str(cfg_p)], check=True)
print(f"Stimme {dur:.1f} s · Szenen {[s['dur'] for s in cfg['szenen']]} · Ende {cfg['ende']} s")
