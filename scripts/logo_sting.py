"""Logo-Intro nach dem Einstieg (Nutzer 18.11., Vorbild Finanzbär): Beagle-Logo knallt in die Mitte,
rutscht nach links, „HundeFinanzTv“ fährt von rechts rein, darunter „AKTIEN | FINANZEN | VERMÖGEN“.

  import logo_sting as ls
  html, code = ls.szene(querformat=False)          # Szene für SZENEN: (t0, t0+ls.DAUER, html, code)
  SFX += ls.sounds(t0)
Das Dauer-Logo oben wird während der Szene automatisch ausgeblendet.
"""
DAUER = 3.0
TAG = "AKTIEN <i>|</i> FINANZEN <i>|</i> VERMÖGEN"


def szene(querformat=False, hell=False):
    """hell=True: gleicher heller Hintergrund wie der neue News-Look (Nutzer 19.11.)."""
    if querformat:  # 1920×1080
        L, cy, lg, fn, ft, nx, w = 380, 540, 300, 112, 50, 720, 1920
    else:           # 1080×1920
        L, cy, lg, fn, ft, nx, w = 50, 880, 250, 80, 33, 320, 1080
    mitte = (w - lg) / 2
    if hell:
        import news_look as nl
        bg = "linear-gradient(180deg,#f7f8fa,#eceef2)"
        rand, name_f, name_sh, netz = "border:none;", "#1d2330", "none", nl._netz()
    else:
        bg = f"radial-gradient(ellipse at 50% {cy / (1080 if querformat else 1920) * 100:.0f}%, #ff8a1f55 0%, #ff8a1f14 30%, transparent 60%), #0e1012"
        rand, name_f, name_sh, netz = f"border:{22 if querformat else 26}px solid #DB8622;", "#fff", "0 0 40px #0008", ""
    html = f"""<style>
#ls-bg {{ position:absolute; inset:0; background: {bg}; {rand} box-sizing:border-box; z-index:11; overflow:hidden; }}
#ls-ring {{ position:absolute; left:{mitte - 40}px; top:{cy - lg / 2 - 40}px; width:{lg + 80}px; height:{lg + 80}px; border-radius:50%; border:6px solid #ff8a1f; z-index:12; }}
#ls-logo {{ position:absolute; left:{mitte}px; top:{cy - lg / 2}px; width:{lg}px; height:{lg}px; border-radius:50%; overflow:hidden;
  border:8px solid #DB8622; box-shadow:0 0 70px #ff8a1fbb, 0 20px 40px #000; z-index:13; }}
#ls-logo img {{ width:100%; height:100%; object-fit:cover; }}
#ls-txt {{ position:absolute; left:{nx}px; top:{cy - fn * 0.78}px; z-index:13; clip-path: inset(0 0 0 0); }}
#ls-name {{ font-weight:900; font-size:{fn}px; line-height:1; color:{name_f}; letter-spacing:-1px; white-space:nowrap; text-shadow:{name_sh}; }}
#ls-name b {{ color:#ff8a1f; text-shadow:0 0 40px #ff8a1faa; }}
#ls-tag {{ margin-top:{fn * 0.22:.0f}px; font-weight:900; font-size:{ft}px; color:#ff8a1f; letter-spacing:1px; white-space:nowrap; }}
#ls-tag i {{ font-style:normal; color:{"#1d2330aa" if hell else "#ffffffcc"}; padding:0 6px; }}
</style>
<div id="ls-bg">{netz}</div><div id="ls-ring"></div>
<div id="ls-logo"><img src="assets/beagle.png" alt="" /></div>
<div id="ls-txt"><div id="ls-name">HundeFinanz<b>Tv</b></div><div id="ls-tag">{TAG}</div></div>"""
    dx = L - mitte

    def code(a, d):
        return f"""var lsHide = ["#logo", "#brand"].concat(Array.from(document.querySelectorAll("#lb, #nk, #nk + div, #kopf")));
      tl.set(lsHide, {{ opacity: 0 }}, {a}); tl.set(lsHide, {{ opacity: 1 }}, {a + d});
      tl.fromTo("#ls-logo", {{ scale: 0, rotation: -25 }}, {{ scale: 1, rotation: 0, duration: 0.5, ease: "back.out(2.4)" }}, {a});
      flash({a + 0.12}, 0.35);
      tl.fromTo("#ls-ring", {{ scale: 0.6, opacity: 1 }}, {{ scale: 1.7, opacity: 0, duration: 0.7, ease: "power2.out" }}, {a + 0.15});
      tl.fromTo(["#ls-logo", "#ls-ring"], {{ x: 0 }}, {{ x: {dx}, duration: 0.5, ease: "power3.inOut" }}, {a + 0.75});
      tl.fromTo("#ls-txt", {{ x: 260, opacity: 0, clipPath: "inset(0 0 0 100%)" }}, {{ x: 0, opacity: 1, clipPath: "inset(0 0 0 0%)", duration: 0.55, ease: "power3.out" }}, {a + 0.9});
      tl.fromTo("#ls-tag", {{ y: 30, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.35, ease: "power2.out" }}, {a + 1.35});
      tl.fromTo("#ls-bg", {{ scale: 1 }}, {{ scale: 1.08, duration: {d}, ease: "none" }}, {a});
      tl.to(["#ls-logo", "#ls-txt"], {{ scale: 1.02, duration: 1.2, ease: "none" }}, {a + 1.4});
      tl.to(["#ls-logo", "#ls-txt"], {{ opacity: 0, duration: 0.2 }}, {a + d - 0.2});"""
    return html, code


def sounds(t0):
    return [(t0 + 0.05, "logo-jingle")]  # Nutzer 19.11.: Jingle Nr. 7 immer


from pathlib import Path  # noqa: E402


def _satzgrenze(a, sr, t0):
    """Echte Satzgrenze per Sprach-Erkennung (ElevenLabs scribe): erstes Wort mit . ? ! am Ende, das nach t0-0.3 endet.
    Grund (Nutzer 04.12.): Die Satzzeit in timings.json kann ~1 s zu früh liegen → letztes Wort kam NACH dem Logo-Intro.
    Rückgabe (wortende, naechster_start) in Sekunden; None bei Fehler."""
    import json, subprocess, tempfile
    import numpy as np, soundfile as sf
    m = a if a.ndim == 1 else a.mean(1)
    v0 = max(0.0, t0 - 4.0); v1 = min(len(m) / sr, t0 + 6.0)
    d = Path(tempfile.mkdtemp()); sf.write(str(d / "s.wav"), m[int(v0 * sr):int(v1 * sr)], sr)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(d / "s.wav"), "-ac", "1", "-ar", "16000", str(d / "s16.wav")], check=True)
    try:
        r = subprocess.run(["curl", "-s", "-X", "POST", "https://api.elevenlabs.io/v1/speech-to-text", "-F", "model_id=scribe_v1",
                            "-F", "language_code=deu", "-F", f"file=@{d / 's16.wav'}"], capture_output=True, text=True, timeout=120)
        w = [x for x in json.loads(r.stdout)["words"] if x["type"] == "word"]
    except Exception:
        return None
    for i, x in enumerate(w[:-1]):
        if x["text"].rstrip()[-1:] in ".?!" and x["end"] + v0 >= t0 - 0.3:
            return x["end"] + v0, w[i + 1]["start"] + v0
    return None


def _schnittpunkt(a, sr, t0):
    """Schnittpunkt = Mitte der Lücke an der echten Satzgrenze; Fallback: t0."""
    g = _satzgrenze(a, sr, t0)
    return (g[0] + g[1]) / 2 if g else t0, g


def einfuegen(here, ab=30.0):
    """Nach sync.py aufrufen: Pause von DAUER s an der ersten Satzgrenze ab `ab` Sekunden in voice.wav + timings.json.
    Schnitt sitzt an der ECHTEN Satzgrenze (per Spracherkennung geprüft), das letzte Wort wird nie abgeschnitten.
    Gibt die Startzeit des Logo-Intros zurück (für SZENEN/SFX). Mehrfach-Aufruf sicher (Merker in timings.json)."""
    import json
    from pathlib import Path
    import numpy as np, soundfile as sf
    here = Path(here); tp = here / "timings.json"; T = json.loads(tp.read_text())
    if "logo_intro" in T:
        return T["logo_intro"]
    t0 = next((s["end"] for s in T["saetze"] if s["end"] >= ab), T["saetze"][-1]["end"])
    vp = here / "assets/voice.wav"; a, sr = sf.read(str(vp))
    c, g = _schnittpunkt(a, sr, t0)
    S = T["saetze"]
    k = next((i for i, s in enumerate(S) if s["end"] == t0), None)
    if g and k is not None and k + 1 < len(S):
        _dehnen(S[k], S[k]["start"], S[k]["end"], S[k]["start"], g[0])
        _dehnen(S[k + 1], S[k + 1]["start"], S[k + 1]["end"], g[1], S[k + 1]["end"])
        t_shift = g[1] - 1e-3
    else:
        t_shift = t0 - 1e-3
    i = int(c * sr); stille = np.zeros((int(DAUER * sr),) + a.shape[1:])
    sf.write(str(vp), np.concatenate([a[:i], stille, a[i:]]), sr)
    for s in S:
        if s["start"] >= t_shift:
            s["start"] = round(s["start"] + DAUER, 3); s["end"] = round(s["end"] + DAUER, 3)
            for cc in s["captions"]:
                cc["start"] = round(cc["start"] + DAUER, 3); cc["end"] = round(cc["end"] + DAUER, 3)
    T["dauer"] = round(T["dauer"] + DAUER, 3); T["logo_intro"] = round(c, 3)
    tp.write_text(json.dumps(T, ensure_ascii=False, indent=1))
    return T["logo_intro"]


def _dehnen(s, a0, a1, b0, b1):
    for c in s["captions"]:
        for key in ("start", "end"):
            c[key] = round(b0 + (c[key] - a0) * (b1 - b0) / (a1 - a0), 3)
    s["start"], s["end"] = round(b0, 3), round(b1, 3)
