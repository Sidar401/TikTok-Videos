# FORMAT-VIRAL – Blaupause des einzigen viralen Instagram-Videos (Nutzer 06.12.)

Quelle: `videos/anthropic-boersengang/` (Render `renders/anthropic-boersengang.mp4`, 74,7 s, 16 Sätze). Nutzer: „Das ist das einzige Video, das auf Instagram viral gegangen ist … genauso 1:1 machen, jedes Video.“
Der Nutzer hat das Video als Handy-Aufnahme geschickt (IMG_6647, 5 Teile). Bild-für-Bild-Auswertung + Originalbau (`build.py`, `timings.json`) abgeglichen.

## Warum es anders ist als unsere neuen Videos
- Viral: **ANALYSE-LOOK** (`scripts/analyse_kit.py`, Skill-Abschnitt „Analyse-Look“): in JEDEM Satz eine EIGENE, selbst gezeichnete/animierte Grafik (Zähler, Raster, Balken, Donut, Linienchart, Logo-Netz, Fluss-Diagramm, Schieberegler), dazu Handschrift-Notizen, Kringel/Pfeile die sich selbst zeichnen, Stempel, Klebezettel. Kein Satz nur mit Text.
- Unsere neuen (seit 26.11. „News-Look“, `news_look.py`): Titel + Pillen + Karten mit 2–3 Zeilen = viel zu statisch, kaum Bewegung, immer gleiche Optik, keine echten Diagramme. → wenig Verweildauer/Likes.

## Aufbau (Zeit, Satz → Bild)
1. 0–4 s **Hook** (Satz 1 in 3 Untertitel-Zeilen): riesige Wörter „SLAM“ (Der größte / [BÖRSENGANG im Kasten] / aller Zeiten), Funken-Burst, Logo-Karte (Anthropic) von unten, Ticker-Leiste (ANT ▲ IPO · NASDAQ · 70–78 $ · KI · 825 Mio.).
2. Satz 2: Logo-Kette Firma → Produkt (Claude) → Pfeil → Börse (Nasdaq), Handschrift „die Firma hinter …“.
3. **Satz 3 = „Kurzer Hinweis: Das ist keine Anlageberatung, nur eine Erklärung“** (früh!) als gelber **Klebezettel** mit **INFO-Stempel**.
4. Eine Zahl pro Satz, immer eigene Grafik: Preisspanne = Schieberegler „70–78 $“; „825 Mio. Aktien“ = Punkte-Raster + Zähler (hochzählend) + grünes Kürzel-Schild „ANT ▲“; „Google, Nvidia, Microsoft, AMD, Broadcom, Micron, TSMC“ = Logo-Netz um die Firma, Pfeile, grünes Summen-Schild „zusammen 26 Mrd. $“; „1,4 Billionen“ = riesige grüne Zahl + gelber Kringel + Handschrift „bis zu (alle Aktien gezählt)“.
5. ~31 s **Teilen-Aufruf mitten im Video** (Satz 8: „Schick das jemandem, der gerade KI-Aktien kauft.“) mit großem Teilen-Pfeil-Symbol – KEIN „folge uns“-Block.
6. **Offene Schleife**: „Jetzt wird es spannend:“ (Satz 9) → dann Umsatz-Balken (2,5 Mrd. → 33,2 Mrd., Kringel + Handschrift „13x!“), Karte Umsatz/Kosten/Ergebnis (roter Unterstrich „−104 Mrd. $“), Donut „104 Mrd. $ Verlust“ mit roter Scheibe + Notiz „94 Mrd. = nur Papier“ + orangem Etikett „Verlust auf dem Papier“, Fluss „Anleihe → (später) Aktie“ + grüne Kurve „Firmenwert ↑“ + Stempel „ANLEIHE MEHR WERT“, Balken „Papier vs. echtes Geschäft (1,3 Mrd.)“, Zähler „900 Mrd. $ zugesagt“.
7. Schluss (Satz 16): Teaser auf Longform („zeigen wir dir in einem ganzen Video bei uns“) + Endkarte (Cover vom Longform).

## Takt / Look
- 16 Sätze in 74 s = **~4,7 s pro Satz, 3–6 Untertitel-Zeilen pro Satz, alle ~1,5–2,5 s ein neuer Bildreiz.** Satz 1 knallt (slam + flash).
- Oben nur kleiner Beagle-Kreis + „HundeFinanzTv“ (KEINE NEWS-Pille, KEIN Datum), dunkler Hintergrund mit orangem Glow, oranger Rahmen.
- Untertitel unten in der Bildmitte-unten, fett, weiß, **Schlüsselwörter orange** („Firma hinter“, „Billionen“, „Verlust“), Wort-für-Wort mitlaufend; Grafiken liegen darüber, ragen nie in die Untertitel.
- Farben: weiß, ORANGE (Marke), grün (Plus/gut), rot (Verlust), gelb (Handschrift/Kringel). Echte Logo-Karten (weiße Kachel) für jede Firma.
- Jede Zahl wird **hochgezählt / gezeichnet** (nicht einfach eingeblendet).

## Für jedes neue Video
Skript: Hook (Zahl/Akteur) → Worum geht’s → **Hinweis-Satz früh (Satz 3, Klebezettel)** → Daten Satz für Satz, je EINE Grafik → **„Schick das jemandem, der …“ ab ca. 40 %** → „Jetzt wird es spannend:“ → Wendung/Zahl → Schluss mit Frage/Teaser. Bau mit `analyse_kit` + `glow_short` (Vorbild `videos/anthropic-boersengang/build.py`).

## ENTSCHEIDUNGEN des Nutzers (06.12.)
- **Logo-Intro NUR bei Longform-Videos**, bei Shorts im Viral-Format NICHT.
- **KEIN „Folge uns“-Block** mehr am Ende (kein Beagle + „+ Folgen“-Endbild).
- **„Kurzer Hinweis: Das ist keine Anlageberatung, nur eine Erklärung.“ GANZ AM ENDE** (letzter Satz, Klebezettel + INFO-Stempel) – nicht mehr früh (das ersetzt Satz 3 oben).
- Teilen-Aufruf („Schick das jemandem, der …“) bleibt mitten im Video.
- Das digitale-Euro-Video wird vorerst nicht neu gebaut; erst Demo-Videos (2 × ca. 30 s mit ElevenLabs-Stimme) zur Freigabe: `videos/demo-viral-steuerzinsen`, `videos/demo-viral-nvidia`.

## TAKT v2 (Nutzer 06.12.: „4,5 s pro Satz ist immer noch zu viel“)
- **Sätze KURZ: ca. 2–3,5 s pro Satz (6–10 Wörter), 10–12 Sätze auf ~35 s.** Lange Sätze in zwei teilen (z. B. „Heute sind es nur 1,8 Prozent. Ab Januar 2027 doppelt so viel.“).
- **Pro Satz 2 Bild-Beats** (Element beim Satzanfang + Notiz/Kringel/Stempel bei der 2. Untertitelzeile). Zusammengehörige Sätze teilen sich eine Szene (Karte bleibt stehen, Balken kommen dazu): `videos/demo-viral-steuerzinsen-v2/build.py`, `videos/demo-viral-nvidia-v2/build.py` sind die Vorlage v2 (Kalenderblatt, Stempel, Balken, Zähler, Kringel, Handschrift, Kasten).
- `sync.py … --tempo 1.25 --pause 0.2` (seit 10.12.: gleiches Tempo wie das virale Anthropic-Video, ~3 Wörter/s).

## HOOK-BETONUNG + LOGOS (Nutzer 06.12.)
- Erster Satz klingt lauter/höher (Betonung kommt aus der Sprachausgabe, KEIN Effekt): Satz 1 einzeln erzeugen mit `ERSTER_EINZELN=1 python3 scripts/stimme.py videos/<name>` (ohne Folgetext), Hook als zwei kurze Ausrufe („Achtung! Die Fed erhöht wohl die Zinsen!“ / „VW verliert fast sieben Prozent! In nur einer Woche!“). Messung (Tonhöhe Satz 1 vs. Rest): Ziel ≥ +35 %; Beste Variante bei Fed: „Achtung! …“ (190 vs. 137 Hz). Bei schwacher Betonung 2–3 Varianten testen und die höchste nehmen.
- Original-Logos für JEDE genannte Firma (Logo-Karte weiß, bei PNG `.replace(".svg", ".png")`, bei kleinen SVG-Icons `object-fit:contain` auf 100 %). Neu in `brand/logos/`: goldman.svg, mercedes.svg, zalando.svg.
- Vorlagen v3: `videos/demo-viral-woche/build.py` (Balken + Logos), `videos/demo-viral-fed/build.py` (Regler, Kalender, Logos).

## KORREKTUREN (Nutzer 06.12. abends, Wochenvorschau-Video)
1. **Hook NICHT zu laut/schrill:** „Achtung!“ als erstes Wort wurde als „total ekelhaft“ empfunden (zu laut). Ab sofort: KEINE Ausrufe-Interjektionen („Achtung!“, „Vorsicht!“, „Alarm!“) am Satzanfang. Hook = packender Satz mit Akteur + Zahl/Folge (z. B. „Die Fed erhöht wohl die Zinsen. Schon am Mittwoch.“). Betonung nur MODERAT: Tonhöhe Satz 1 etwa +15 bis +30 % gegenüber dem Rest (nicht +45 %), Lautstärke (RMS) von Satz 1 höchstens +10 % über dem Rest. Nach dem Erzeugen messen (librosa pyin + RMS, wie bei den Demos) und die leiseste/natürlichste von 2–3 Varianten nehmen; im Zweifel dem Nutzer nicht zu viel zumuten.
2. **Börsen-Laufband (Ticker) über die GANZE Videolänge** bei jedem Short im Viral-Format (nicht nur die ersten Sekunden): als eigene Szene `laufband_szene([...Kurswerte/Fakten...], DAUER, top=1190, farbe=…)` aus `scripts/analyse_kit.py` über 0 → DAUER, NICHT im Hook-Szenen-HTML (dort läuft es nur, solange die Szene steht). Einträge = die geprüften Werte/Termine des Videos. Position y≈1190 (über den Untertiteln, unter den Grafiken). Gilt für ALLE Shorts (auch ohne Kurswerte: dann Schlagzeilen-Stichworte/Termine).
