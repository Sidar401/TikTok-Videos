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
- Immer **9:16**, **max. 20 s**, vorerst **ohne Stimme** (Trend-Sound legt der Nutzer in TikTok drunter).
- Name „HundeWissenTv 2.0“ und Beagle-Logo bleiben. Nur Hundeprodukte.
- **Higgsfield ist hier erlaubt:** Bilder (`gpt_image_2_5`) und kurze Clips (`kling3_0`, 5 s). Vor größeren
  Ausgaben Kosten mit `get_cost` prüfen und dem Nutzer nennen. Schnitt/Text/Endkarte immer per HyperFrames.
- Ziel: ab ca. Mitte Nov. 2026 **ca. 5 Videos pro Tag**.
- Freigegebenes Muster (Nutzer: „super“, 31.10.): `shop/spielball/` – 4 Videos, Links in `shop/spielball/videos.md`.

## Kanal 4: Novaro (Wissens-Kanal)
- Stil wie die viralen Mathe/Physik-Videos: Frage → Zahl zählt hoch → Überraschung → Frage an Zuschauer.
- **Regeln in `wissen/REGELN.md` IMMER einhalten** (große Hook am Anfang, „Folg uns für mehr!“-Aufruf am Ende, 30 s, ohne Musik).
- Baukasten: `wissen/kit/` · Ideen & Post-Pläne: `wissen/`.
- **Ab 14.11.: sauberer Foto-Look (freigegeben) – `wissen/kit/sauber_vorlage.html`, Muster `videos/demo-groesse/`, Regeln in `wissen/REGELN.md`.**

## Regeln vom Nutzer
- Alles auf Deutsch, Antworten sehr kurz und iPad-tauglich, ohne Fachwörter
- Higgsfield nur für Kanal 2 (siehe oben), sonst nicht (kostet Credits)

## vidIQ (alle Kanäle teilen sich die Punkte)
- Nur lesend nutzen. `vidiq_balance` kostet 0 Punkte. Jede Suche kostet 5 Punkte.
- Pro Monat gibt es 150 Punkte für alle Kanäle (neu am 3. jedes Monats). Darum nur ca. 1 Suche pro Woche.
- Für Novaro: `vidiq_instagram_tiktok_outlier_search` liefert virale TikToks als Ideen.
- Fehlen die Werkzeuge in einer Sitzung, braucht es eine neue Sitzung.
- Virale Videos ansehen: `python3 scripts/video_ansehen.py "<link>" analyse/<name>` (TikTok/Instagram), dann `analyse/<name>/raster.jpg` ansehen. Nutzung in `.claude/skills/video-ansehen/SKILL.md`. `analyse/` nicht committen.
