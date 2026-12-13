#!/usr/bin/env python3
"""Video ansehen: TikTok-/Instagram-Link oder eigene Datei → Standbilder + gesprochener Text + Zahlen.

Aufruf:
  python3 scripts/video_ansehen.py <link-oder-datei> [ordner] [--alle 2.5]

Ergebnis im Ordner (Standard: analyse/<id>/):
  video.mp4      – das Video
  info.txt       – Kanal, Titel, Beschreibung, Länge, Aufrufe, Likes, Kommentare, Geteilt
  raster.jpg     – Standbilder alle 2,5 s mit Zeitstempel (mit Read ansehen)
  text.txt       – gesprochener Text mit Zeiten (ElevenLabs, Schlüssel setzt der Proxy ein)

Hinweis: YouTube blockiert Downloads aus der Cloud („kein Bot“). TikTok klappt.
Bei YouTube: Nutzer nimmt das Video per Bildschirm-Aufnahme auf und schickt die Datei.
"""
import json, math, subprocess, sys, urllib.request, uuid
from pathlib import Path

args = [a for a in sys.argv[1:] if not a.startswith("--")]
alle = 2.5
if "--alle" in sys.argv:
    alle = float(sys.argv[sys.argv.index("--alle") + 1])
    args = [a for a in args if a != sys.argv[sys.argv.index("--alle") + 1]]
if not args:
    sys.exit(__doc__)
quelle = args[0]
ist_datei = Path(quelle).exists()
ziel = Path(args[1]) if len(args) > 1 else Path("analyse") / (Path(quelle).stem if ist_datei else uuid.uuid4().hex[:8])
ziel.mkdir(parents=True, exist_ok=True)
video = ziel / "video.mp4"

# 1) Video holen
info = {}
if ist_datei:
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", quelle, "-c", "copy", str(video)], check=True)
else:
    subprocess.run(["yt-dlp", "-q", "--no-warnings", "-f", "mp4/best", "-o", str(ziel / "video.%(ext)s"),
                    "--write-info-json", "--merge-output-format", "mp4", quelle], check=True)
    ij = next(ziel.glob("video*.info.json"), None)
    if ij:
        info = json.loads(ij.read_text()); ij.unlink()
dauer = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(video)],
                             capture_output=True, text=True).stdout.strip() or 0)

zeilen = [f"Quelle: {quelle}", f"Länge: {dauer:.1f} s"]
for k, n in [("uploader", "Kanal"), ("title", "Titel"), ("description", "Beschreibung"), ("upload_date", "Datum"),
             ("view_count", "Aufrufe"), ("like_count", "Likes"), ("comment_count", "Kommentare"), ("repost_count", "Geteilt")]:
    if info.get(k) is not None:
        zeilen.append(f"{n}: {info[k]}")
(ziel / "info.txt").write_text("\n".join(zeilen) + "\n")

# 2) Standbilder als Raster mit Zeitstempel
from PIL import Image, ImageDraw
fd = ziel / "frames"; fd.mkdir(exist_ok=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(video), "-vf", f"fps=1/{alle},scale=270:-2", str(fd / "%03d.jpg")], check=True)
bilder = sorted(fd.glob("*.jpg"))
if bilder:
    ims = [Image.open(b) for b in bilder]
    w, h = ims[0].size
    spalten = 7 if h > w else 5
    reihen = math.ceil(len(ims) / spalten)
    raster = Image.new("RGB", (w * spalten, h * reihen), "black")
    for i, im in enumerate(ims):
        d = ImageDraw.Draw(im); d.rectangle((0, 0, 56, 22), fill="black"); d.text((4, 4), f"{i * alle:.1f}s", fill="yellow")
        raster.paste(im, ((i % spalten) * w, (i // spalten) * h))
    raster.save(ziel / "raster.jpg", quality=85)

# 3) Gesprochener Text mit Zeiten (ElevenLabs scribe)
wav = ziel / "ton.wav"
r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(video), "-vn", "-ac", "1", "-ar", "16000", str(wav)])
text = "(kein Ton)"
if r.returncode == 0 and wav.exists():
    bnd = uuid.uuid4().hex
    body = (f"--{bnd}\r\nContent-Disposition: form-data; name=\"model_id\"\r\n\r\nscribe_v1\r\n"
            f"--{bnd}\r\nContent-Disposition: form-data; name=\"file\"; filename=\"t.wav\"\r\nContent-Type: audio/wav\r\n\r\n").encode() \
        + wav.read_bytes() + f"\r\n--{bnd}--\r\n".encode()
    req = urllib.request.Request("https://api.elevenlabs.io/v1/speech-to-text", data=body,
                                 headers={"Content-Type": f"multipart/form-data; boundary={bnd}", "xi-api-key": "proxy-injected"})
    try:
        d = json.load(urllib.request.urlopen(req, timeout=300))
        out, satz, t0 = [], "", None
        for x in d.get("words", []):
            if x.get("type") != "word":
                continue
            t0 = x["start"] if t0 is None else t0
            satz += x["text"] + " "
            if x["text"].endswith((".", "!", "?")):
                out.append(f"[{t0:.1f}s] {satz.strip()}"); satz, t0 = "", None
        if satz:
            out.append(f"[{t0:.1f}s] {satz.strip()}")
        text = "\n".join(out) or d.get("text", "")
    except Exception as e:  # Transkript ist optional
        text = f"(Text nicht verfügbar: {e})"
    wav.unlink()
(ziel / "text.txt").write_text(text + "\n")

print((ziel / "info.txt").read_text())
print("Text:\n" + text)
print(f"\nRaster: {ziel / 'raster.jpg'}  ({len(bilder)} Bilder, alle {alle} s)")
