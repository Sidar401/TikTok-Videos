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

## Regeln vom Nutzer
- **Arbeitsweise (Nutzer 22.11., Limit-Ärger):** Nutzer nie dasselbe zweimal sagen lassen. Erst Regeln in CLAUDE.md/Skill lesen und anwenden. Bei unklarem Wunsch EINE kurze Frage stellen, statt etwas Falsches zu bauen. Nicht entschuldigen, sondern fixen und Regel speichern. Nichts bauen, was nicht gewünscht ist.
- **Referenz-Link vom Nutzer (22.11.):** Video laden, Text/Aufbau auswerten, das GLEICHE Thema im eigenen Look mit eigenen Worten und geprüften Zahlen bauen (nicht anderes Thema vorschlagen). Länge darf 2–3 Min. sein, wenn der Nutzer es sagt.
- **Erster Satz (Nutzer 24.11., Vorbild Novaro „Stern frisst Stern“):** spannender, packender Hook (ein Lebewesen/Akteur TUT etwas: fressen, verlieren, sparen, angreifen; „zum Ersten Mal“ nur wenn wahr) UND mit mehr BETONUNG gesprochen (Nutzer 24.11. klargestellt: NICHT lauter machen, NICHT höher/schneller per Effekt – das klingt nach Computer; Stimme bleibt gleich, die Betonung kommt aus der Sprachausgabe selbst, z. B. Satz 1 einzeln erzeugen mit Betonungs-Schreibweise; Lautstärke wie der Rest). `scripts/lauter_start.py` NICHT mehr benutzen. **Hook-Stil ABWECHSELN (Nutzer 24.11., Hörprobe: Variante 3 und 1 „sehr gut“; NICHT bei jedem Video dieselbe nehmen):** A) normal gesprochen, ohne Änderung; B) „Kurzsatz“: Hook in ZWEI kurze Ausrufe-Sätze teilen, z. B. „Dein Börsenverlust! Könnte Amerika Milliarden sparen!“ (im sprechtext; Stimme hebt sich von selbst, messbar höher, kein Effekt). B nur bei etwa jedem 2.–3. Video, wenn der Hook zwei klare Teile hat. Keine Lautstärke-/Pitch-/Tempo-Effekte.
- **Immer drin (Nutzer 22.11.):** Logo-Intro, Kommentar-Overlay (Button, KEIN gesprochener Kommentar-Satz), bei Serien „Teil X“ am Anfang + Teaser auf nächsten Teil, Cover 9:16, Folgen-CTA als letzter Satz.
- Setup-Skript enthält yt-dlp/ffmpeg/whisper; TikTok-Hosts sind freigegeben; Sprache→Text per ElevenLabs (Whisper-Modell gesperrt).
- **CTA-Position (Nutzer 25.11., bestätigt „Ja“):** Teilen-/Folgen-Aufruf steht als ZWEITER Satz direkt nach dem Hook (z. B. „Teile das Video mit deinen Freunden und folge uns, wir bringen jeden Tag neue Geld-Tipps!“), im Bild Beagle + „+ Folgen“ + „Video teilen“. Am Ende KEIN Folgen-Satz mehr; letzter Satz = Hinweis. (ersetzt die Regel vom 23.11.)
- **(überholt) Satz-Reihenfolge am Ende (Nutzer 23.11.):** vorletzter Satz = Folgen-CTA („Folge HundeFinanzTv …“), LETZTER Satz = „Kurzer Hinweis: Das ist keine Anlageberatung, nur eine Erklärung.“ (ersetzt die alte Regel „Folgen-CTA zuletzt“)
- Ab 19.11. ALLE Videos (auch Longform) nur 61–75 s, bis der Nutzer etwas anderes sagt (2–3 Min. liefen schlecht). Logo-Intro wie beim Short nach ca. 15 s
- **Covers (Nutzer 24.11.: „sehen schrecklich aus“):** Ursache war fehlende Schrift (Fallback Arial). `cover_hell.py` bindet jetzt Montserrat aus `brand/fonts/` ein. Neuer Stil: RIESIGE Überschrift (≈150 px, 2 Zeilen, Großbuchstaben), 2 große Kontrast-Karten (rot/grün) mit EINER fetten Zahl, dynamisches Element (Kurve/Pfeil), orange Pille unten, ganze Fläche nutzen (kein leeres Drittel). Vorbild: `videos/crash-usa-schulden/cover.py`.
- **Cover-Hintergrund SCHWARZ (Nutzer 24.11., „hochwertiger“):** Stil = Mischung aus „Dark Glow“ (leuchtende Kurve, Neon-Zahl) und „Gold-Münze“ (goldene Dollar-Münze, rote/grüne Schilder). Geteilter Bildschirm rot/grün und weiße Karten = abgelehnt. Baukasten: `scripts/cover_dark.py` (coin, zahnrad, kurve, schild, neon, kopf, pille); Vorbilder: `videos/crash-usa-schulden/covers_neu.py` (Variante D = gewählt) und `covers_serie.py`. Immer 3 Varianten anbieten.
- **Lieferung pro Video (Nutzer 24.11.), immer alles zusammen:** (1) MP4, (2) **3 verschiedene Cover** im schwarzen Stil (`scripts/cover_dark.py`, Dateien `<name>-A/B/C.jpg`, Favorit als `<name>-tiktok.jpg`), (3) **Beschreibung zum Kopieren** im Stil von @professorfinanzen: Hook-Zeile mit Emojis (🇺🇸📉), kurze Absätze mit den geprüften Zahlen, Gegenargument, Frage an die Community (💬 „Was glaubst du …?“), **📚 Quellen:** NUR die wirklich genutzten (Name + Link im Chat), Hashtags, dazu 10 Tags. Bei Referenz-Videos zusätzlich: Faktencheck der Original-Zahlen nennen.
- **Cover-SICHERE ZONE (Nutzer 24.11.):** Instagram/TikTok zeigen im Profil-Raster nur den mittleren 3:4-Ausschnitt (oben/unten je ≈ 240 px abgeschnitten). ALLES Wichtige (Überschrift, Zahl, Pille) nur zwischen y = 250 und y = 1670, Schrift groß (Schilder ≥ 50 px), keine Kleinsttexte. Vorlage: `videos/crash-usa-schulden/covers_safe.py`. Vor Abgabe 3:4-Ausschnitt prüfen (`crop=1080:1440:0:240`).
- Oranger Rahmen immer bei Video und Thumbnail
- Kein Thema/keine Firma innerhalb von 30 Tagen wiederholen (auch nicht mit „neuem Blickwinkel“); Bereiche abwechseln, Börse/KI selten
- Abend-Börsenrückblick startet immer mit „Alles, was heute an der Börse passiert ist – in 60 Sekunden.“
- Alles auf Deutsch, Antworten sehr kurz und iPad-tauglich, ohne Fachwörter
- Higgsfield nur für Kanal 2 (siehe oben), sonst nicht (kostet Credits)

- **Cover-Anzahl (Nutzer 25.11.):** ab sofort nur noch **2 Cover** pro Video (`<name>-A.jpg`, `<name>-B.jpg`, Favorit zusätzlich als `<name>-tiktok.jpg`), nicht mehr 3. Ersetzt „3 Varianten“.

- **Börsen-Laufband beim Abend-Börsenrückblick (Nutzer 25.11.):** IMMER eine kleine Kurs-Leiste (Laufband) unten, über die ganze Länge, mit den geprüften Werten des Tages (Dax, Einzelwerte, USA). `laufband_szene` aus `scripts/analyse_kit.py`, `top≈1620`, unter den Untertiteln. Beim Mittags-Short nur bei echten Kursbewegungen.
- **Logos IMMER (Nutzer 25.11., „muss dir das jedes Mal sagen“):** Wird ein Unternehmen genannt, kommt AUTOMATISCH sein ORIGINAL-Logo ins Bild (Szene bzw. Zeile). Logos liegen in `brand/logos/` (`Kit(..., logos=[...])`), fehlt eins: von Wikimedia Commons holen (`curl -L -A "Mozilla/5.0" https://commons.wikimedia.org/wiki/Special:FilePath/<Datei>`, bei 429 kurz warten) und in `brand/logos/` ablegen. Neu: vw.svg, bmw.svg. Hat das Logo den Namen schon drin, den Namen nicht doppelt schreiben. Laufband etwas höher: `top=1560`.
- **Tagesplan ab 26.11. (Nutzer):** 1) mittags 1 Video, 2) nachmittags 1 **Bilder-Slideshow** (Karussell, Content für Instagram + TikTok, Bilder im selben hellen News-Look wie die Videos, professionell, Orange-Rahmen, Logos, Beagle-Marke), 3) abends Börsenrückblick (mit Laufband). Slideshow = TEST, Zahlen immer geprüft + Quellen, Beschreibung + Tags wie bei Videos, Ausgabe als JPGs in `renders/slides/<name>/` (Slide 1 = stärkster Hook, letzte Slide = Folgen-CTA + Hinweis).
- **DUNKLER Look ab 26.11. (Nutzer, Vorbild Bitcoin-Wochenend-Crash-Video vom 14.11.):** Hintergrund wieder DUNKEL (nicht ganz schwarz: abgedunkeltes Code-/Themenfoto mit Vignette, oranger Glow, oranger Rahmen), oben großer Beagle-Kreis + „HundeFinanzTv“, NEWS-Pille + Datum, Neon-Zahlen (rot/grün/orange), dunkle Glas-Karten, Laufband dunkel. Gilt für Slideshows UND Videos (hell/weiß = abgelehnt). Slideshow-Baukasten: `scripts/slide_dark.py`, Thumbnails passend im schwarzen Cover-Stil (`cover_dark.py`).
- **Slideshow-Thumbnail (Nutzer 26.11.):** Thumbnail = das ERSTE Bild im dunklen Look (Beagle, NEWS+Datum, große Überschrift, Kurzliste), aber OHNE „1/7“, OHNE „Stand … geprüfte Zahlen“ und OHNE „Weiter wischen“. Gefiel ihm so (Vorlage: `slides/2027-teurer/dunkel.py`, Bild 01).
- **Slideshow-Pfeil + Zählung (Nutzer 26.11.):** Statt „Weiter wischen“-Button ein ORANGER PFEIL nach rechts (`sd.pfeil`): Thumbnail mittig groß, auf den Bildern rechts unten. Thumbnail hat KEINE Kurzliste und zählt NICHT mit: erstes Inhaltsbild = „1 / n“. Letzte Folie (Folgen) ohne Pfeil.
- **Lieferung ergänzt (Nutzer 26.11.):** Zu JEDEM Beitrag (Video, Slideshow) immer auch einen **TITEL** (kurz, packend, mit Emoji) zusätzlich zu Beschreibung, Hashtags/10 Tags, Quellen. Videos ab sofort ebenfalls im DUNKLEN Look (Hintergrund wie Slideshow/Bitcoin-Video); Pfeil bei allen Slideshow-Bildern wie in `sd.pfeil` (länglich, orange, ohne Kreis).
- **Slideshow-Format 3:4 (Nutzer 26.11.):** Slideshow-Bilder ab sofort IMMER **3:4 (1080×1440)**, nicht 9:16 – Instagram schneidet 9:16 im Beitrag und im Profil-Raster oben/unten ab (Beagle, Pfeil, Quelle weg). Alles Wichtige mit ≥ 40 px Rand zu den Kanten. Die Slideshow „2027-teurer“ bleibt wie gepostet (9:16, nicht neu bauen). `scripts/slide_dark.py` dafür auf 1440 Höhe anpassen, sobald die nächste Slideshow gebaut wird. Ziel: „Alle Bilder in einem Rutsch speichern“-Seite/ZIP anbieten.
- **Abend-Routine (Nutzer 26.11.):** Jeden Börsentag (Mo–Fr) ab **19:30 Uhr** (Berlin) lege ich dem Nutzer UNAUFGEFORDERT den Börsenrückblick vor: Zahlen recherchieren (Dax-Schluss, Gewinner/Verlierer, USA, Gründe; Quellen prüfen), SKRIPT zeigen (fester erster Satz, CTA als Satz 2, Hinweis zuletzt) und alles vorbereiten (Ordner, Logos). Erst nach seinem Zeichen „Skript ok“ bauen (Video mit Laufband + 2 Cover + Titel/Beschreibung/Tags/Quellen). Scheduled Task „Börsenrückblick 19:30“ löst das aus.
- **CTA-Position NEU (Nutzer 26.11., ersetzt die Regel vom 25.11.):** Zu viel Werbung am Anfang. Der Teilen-/Folgen-Aufruf („Teile das Video mit deinen Freunden und folge uns, wir bringen jeden Tag neue Geld-Tipps!“, Bild: Beagle + „+ Folgen“ + „Video teilen“) kommt ERST GANZ ZUM SCHLUSS: vorletzter Satz, direkt VOR „Kurzer Hinweis: Das ist keine Anlageberatung, nur eine Erklärung.“ (letzter Satz). Reihenfolge: Hook → Inhalt → „Merk dir“ → CTA → Hinweis. Direkt nach dem Hook kommt sofort der Inhalt. Das CTA-Bild bleibt auch beim Hinweis-Satz stehen.
- **Kein Untertitel beim Kommentar-Bild (Nutzer 26.11.):** Solange die Szene mit dem Kommentar-Overlay (Kommentarfeld + „DEINE MEINUNG IN DIE KOMMENTARE“-Banner) zu sehen ist, werden KEINE Untertitel angezeigt (zu viel Impuls) – nur in dieser Szene, sonst bleiben Untertitel wie gewohnt. Immer so (`nl.ohne_untertitel_zwischen(HERE, von, bis)` nach dem Build).
- **Mittags-Idee-Routine (Nutzer 26.11.):** Jeden Abend ab **20:00 Uhr** (Berlin) lege ich dem Nutzer UNAUFGEFORDERT 3 Ideen für das Mittags-Video des nächsten Tages vor (je Hook-Satz + kurze Begründung, geprüfte aktuelle Zahlen, 30-Tage-Regel via THEMEN.md, Verbraucher-/Geld-Themen, Börse/KI selten). Er wählt, dann zuerst Skript zeigen, nach OK bauen. Scheduled Task „Mittags-Idee 20:00“ löst das aus (nicht erst am nächsten Morgen).
- **Ideen = TREND (Nutzer 26.11.):** Mittags-/Themen-Ideen müssen AKTUELL IM TREND sein (Nachrichten/Gesprächsthema der letzten 1–2 Tage), keine „Das ändert sich 2027“-Verbraucherlisten. ABGELEHNT, NIE WIEDER vorschlagen: Kindergeld 2027, Grundfreibetrag 2027, Erbschaftsteuer-Freibetrag, Mindestlohn 2027, Black-Friday-Tricks, Dax-Fehlkauf-Idee. VOR jedem Vorschlag IMMER erst THEMEN.md (30-Tage-Regel) per grep prüfen, nicht danach.
- **Slideshow-Lieferung (Nutzer 27.11.):** KEIN ZIP, keine „Alle speichern“-Seite (iPad/Artifact-Sandbox erlaubt kein Teilen/Download in Fotos). Bilder wie gewohnt EINZELN senden (Thumbnail zuerst, dann 01…n) mit Titel, Beschreibung, Hashtags, 10 Tags, Quellen. Ersetzt den Satz „Ziel: Alle Bilder in einem Rutsch speichern“ in der 3:4-Regel.
- **Ausnahme 29.11. (Nutzer ausdrücklich):** Commerzbank/UniCredit-Video trotz 30-Tage-Regel (Longform 13.11.), weil neue Entwicklung (letzte Genehmigung 26.11.) und „wird mega einschlagen“. Ausnahmen von der 30-Tage-Regel nur auf ausdrückliches „ja, trotz Regel“ des Nutzers.
