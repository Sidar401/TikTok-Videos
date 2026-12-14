#!/usr/bin/env python3
"""Kanal 4 (Drunk-Stories): Stimme Liam von ElevenLabs + Pausen + Wortzeiten.

Aufruf: python3 scripts/drunk_stimme.py videos/<name> [min_pause=0.38]
  liest sprechtext.txt (ein Satz pro Zeile), schreibt
  assets/voice-orig.mp3, assets/voice.wav (Pausen zwischen Zeilen mind. min_pause),
  alignment.json (verschobene Zeichen-Zeiten), words.json, zeilen.txt (Startzeit je Zeile).
Der API-Schlüssel wird vom Proxy eingesetzt.
"""
import base64, json, re, subprocess, sys, urllib.request
from pathlib import Path
import numpy as np

VOICE, MODEL = "TX3LPaxmHKxFdv7VOQHJ", "eleven_v4"  # Liam
proj = Path(sys.argv[1])
gap = float(sys.argv[2]) if len(sys.argv) > 2 else 0.38
text = "\n".join(l.strip() for l in (proj / "sprechtext.txt").read_text().splitlines() if l.strip())
orig = proj / "assets" / "voice-orig.mp3"
alf = proj / "alignment-orig.json"
if not orig.exists() or "--neu" in sys.argv:
    body = json.dumps({"text": text, "model_id": MODEL, "output_format": "mp3_44100_192"}).encode()
    req = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}/with-timestamps", data=body,
                                 headers={"Content-Type": "application/json", "xi-api-key": "proxy-injected"})
    d = json.load(urllib.request.urlopen(req, timeout=240))
    orig.write_bytes(base64.b64decode(d["audio_base64"]))
    json.dump(d["alignment"], open(alf, "w"))
al = json.load(open(alf))
ch, cs, ce = al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]
txt = "".join(ch)

# Zeilen finden
lines, i = [], 0
for ln in txt.split("\n"):
    a = i + (len(ln) - len(ln.lstrip()))
    b = i + len(ln.rstrip()) - 1
    lines.append((a, b))
    i += len(ln) + 1
S = [cs[a] for a, b in lines]
E = [ce[b] for a, b in lines]

sr = 44100
pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", str(orig), "-f", "s16le", "-ac", "1", "-ar", str(sr), "-"],
                     capture_output=True, check=True).stdout
x = np.frombuffer(pcm, np.int16).astype(np.float32)
cuts = [0.0] + [(E[k] + S[k + 1]) / 2 for k in range(len(lines) - 1)] + [len(x) / sr]
out, shift, shifts = [], 0.0, []
for k in range(len(lines)):
    shifts.append(shift)
    out.append(x[int(cuts[k] * sr):int(cuts[k + 1] * sr)])
    if k + 1 < len(lines):
        pad = max(0.0, gap - (S[k + 1] - E[k]))
        out.append(np.zeros(int(pad * sr), np.float32))
        shift += int(pad * sr) / sr
y = np.concatenate(out)
y = np.clip(y, -32768, 32767).astype(np.int16)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(sr), "-ac", "1", "-i", "-",
                str(proj / "assets" / "voice.wav")], input=y.tobytes(), check=True)


def sh(idx):
    for k, (a, b) in enumerate(lines):
        if idx <= b + 1:
            return shifts[k]
    return shifts[-1]


ns = [cs[i] + sh(i) for i in range(len(ch))]
ne = [ce[i] + sh(i) for i in range(len(ch))]
json.dump({"text": text, "alignment": {"characters": ch, "character_start_times_seconds": ns,
                                       "character_end_times_seconds": ne}}, open(proj / "alignment.json", "w"))
words = []
for m in re.finditer(r"[A-Za-z0-9']+", txt):
    words.append({"w": m.group().upper(), "s": round(ns[m.start()], 3), "e": round(ne[m.end() - 1], 3)})
for k, w in enumerate(words):
    w["end"] = words[k + 1]["s"] if k + 1 < len(words) else round(w["e"] + 0.15, 3)
json.dump(words, open(proj / "words.json", "w"))
zl = [f"{S[k] + shifts[k]:6.2f}  {txt[a:b + 1]}" for k, (a, b) in enumerate(lines)]
(proj / "zeilen.txt").write_text("\n".join(zl) + f"\nENDE {len(y) / sr:.2f}\n")
print("\n".join(zl), f"\nLänge {len(y) / sr:.2f} s")
