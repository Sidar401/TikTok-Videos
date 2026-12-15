# TikTok-Videos

Videos werden mit HyperFrames (HTML + GSAP → MP4) gebaut. Skills: `.claude/skills/hyperframes*`.

- Setup (läuft automatisch per SessionStart-Hook): `scripts/setup.sh`
- Neues Video: `scripts/new-video.sh <name>` → kopiert `vorlage/` nach `videos/<name>/`
- **Videos immer mit dem Skill `/finanz-video` bauen** (Kanal-Daten: `kanal.json`)
- **Stil-Regeln: `STIL.md` immer einhalten**
- Prüfen: `cd videos/<name> && npx hyperframes lint && npx hyperframes check --json`
- Rendern: `npx hyperframes render --quality delivery --output ../../renders/<name>.mp4`
- CDNs (jsdelivr, unpkg) sind gesperrt: Libraries lokal einbinden (GSAP liegt in `node_modules/gsap`).
- Fertige MP4s in `renders/` committen, damit sie auf dem iPad abrufbar sind.
- **Virale Videos ansehen** (TikTok-Link oder Datei): Skill `/video-ansehen` → `scripts/video_ansehen.py`. YouTube-Links gehen in der Cloud nicht (Bildschirm-Aufnahme schicken lassen).

## Kanäle des Nutzers (TikTok)
1. **HundeWissenTv** (@hundewissentv): Hunde-Wissen als Slideshow-Bilder (macht der Nutzer selbst).
2. **HundeWissenTv 2.0**: ab Nov. 2026 **reiner TikTok-Shop-Kanal** (nur Hundesachen) → Skill `/shop-video`.
3. **HundeFinanzTV**: Geld & Finanzen (faceless, animierte Grafiken) → Skill `/finanz-video`, `kanal.json`, `STIL.md`.

## Kanal 3: HundeFinanzTV
- Nische: **Geld & Finanzen** (faceless, animierte Grafiken, Zahlen, Diagramme)
- Ziele: maximale Reichweite, Sympathie, später Monetarisierung
- Finanzvideos per Code (HyperFrames), **ohne Higgsfield**.

## Kanal 2: HundeWissenTv 2.0 (TikTok Shop)
- Videos **immer mit dem Skill `/shop-video`** bauen. Anleitung: `shop/ANLEITUNG.md`, Vorlage: `scripts/shop_video.py`.
- Immer **9:16**. Länge: ab 3.12. **15–17 s** (vorher 25–30 s). Ca. 3 Videos/Tag.
- Einstiege (3.12., aus vidIQ-Trends): „Zeig das bloß keinem Hundehalter …“, „Jeder Hundehalter braucht das …“.
- Bilder müssen zur Szene passen (z. B. LED-Geschirr → dunkel/abends, nicht heller Tag). Neue Motive macht der Nutzer per ChatGPT; ich schreibe die Aufträge.
- Einstiegs-Tipps (4.12.): Negativ-Einstieg testen, Text im Bild anders als die Stimme, erste Zeile der Beschreibung spannend → `shop/ANLEITUNG.md`.
- **Videos erst bauen, wenn der Nutzer Bescheid sagt.**
- **Bild-Regeln 4.12. (keine Kreise, nur detaillierter Aussie, nichts abgeschnitten, keine einzelnen Hände, Mann+Frau erwünscht, lustige Button-Aufforderung am Schluss): `shop/ANLEITUNG.md` unten.**
- **Stimme (ab 16.11.): immer die Novaro-Stimme** – ElevenLabs „Dan – Engaging Science Instructor“
  (`BHr135B5EUBtaWheVj8S`, Modell `eleven_v4`). Selbst erzeugen mit `python3 scripts/shop_stimme.py videos/<name> sprechtext.txt`
  (Schlüssel liegt in der Umgebung, Nutzer muss nichts tun).
- **Erster Satz immer LAUTER** (ca. +5 dB, wie Novaro „Stern frisst Stern“), danach normal – macht `shop_stimme.py`
  automatisch (→ `assets/voice.wav`). Erster Satz = starker Einstieg (max. 3 s) und endet mit „!“.
- Name „HundeWissenTv 2.0“ und Beagle-Logo bleiben. Nur Hundeprodukte.
- **Higgsfield ist hier erlaubt:** Bilder (`gpt_image_2_5`) und kurze Clips (`kling3_0`, 5 s). Vor größeren
  Ausgaben Kosten mit `get_cost` prüfen und dem Nutzer nennen. Schnitt/Text/Endkarte immer per HyperFrames.
- Ziel: ab ca. Mitte Nov. 2026 **ca. 5 Videos pro Tag**.
- Freigegebenes Muster (Nutzer: „super“, 31.10.): `shop/spielball/` – 4 Videos, Links in `shop/spielball/videos.md`.

## Regeln vom Nutzer
- Alles auf Deutsch, Antworten sehr kurz und iPad-tauglich, ohne Fachwörter
- Higgsfield nur für Kanal 2 (siehe oben), sonst nicht (kostet Credits)

## Kanal 4 (Probe, Englisch): 3D-Drunk-Stories
- Format wie @decoded.universe, aber eigene Figur „Gary“ und eigene Geschichten (keine 1:1-Kopie). Muster: `videos/drunk-kebab/` (Blender `szene.py` → Frames, HyperFrames `build.py` für Untertitel/Zähler/Folgen-Knopf).
- **Stimme immer ElevenLabs „Liam“** (`TX3LPaxmHKxFdv7VOQHJ`, Modell `eleven_v4`), Englisch.
- Länge **1:00–1:10**. Erster Satz beginnt mit „You're fucking drunk …“. **Untertitel immer** (ein großes Wort, gelb/weiß).
- Rendern dauert lange (ca. 4 s pro Bild bei 432×768, 24 fps) → im Hintergrund laufen lassen.
- **Zu jedem Video immer eine kurze TikTok-Beschreibung (Englisch) + Hashtags** mitliefern → `videos/<name>/beschreibung.txt`.
- **Fluchen: nur „You're fucking drunk“ am Anfang (Markenzeichen), im restlichen Text max. 1–2 Flüche.**
- Plan (15.12.): 2 Videos pro Tag (eins mittags/nachmittags, eins nachts ~1 Uhr).
- **Folgen-Knopf (Logo + „Follow“) ab 15.12. in der MITTE des Videos (ca. 30–35 s), nicht am Ende. Ab 15.12. abends ca. 4 s sichtbar (2 s länger als vorher).**
- **Jeden Vorbild-Link in `videos/drunk-links.md` eintragen. Kommt ein Link doppelt → dem Nutzer Bescheid sagen, nicht nochmal bauen.**
- Profilbild: `renders/profilbild-gary.png` (`python3 szene.py --avatar --big`).
