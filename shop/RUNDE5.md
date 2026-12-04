# Runde 5 – 10 Videos (je 15–17 s)

Neu: Einstiege mit Problem/Fehler (Tipps 4.12.) im Wechsel mit vidIQ-Einstiegen. Text im Bild ≠ Stimme.
Erst die 2 ChatGPT-Bilder (unten), dann baue ich die Videos.
Fertige Bilder an Claude → `python3 scripts/posen_schneiden.py <bild> name1 … name6` → `brand/aussie/`.
**Fett** = neues Bild von ChatGPT.

## 1 – Pflegeset
- Stimme: Darum liegen bei dir überall Hundehaare! · Beim normalen Bürsten fliegen sie durch die ganze Wohnung. · Dieses Set saugt die Haare direkt beim Bürsten, Scheren und Krallen kürzen ab. · Vier Komma acht Sterne, über siebentausend Mal verkauft. · Den Preis siehst du unten links.
- Text im Bild (Einstieg): Fehler Nr. 1 beim *Bürsten*
- Bilder: **haare-sofa** · gebuerstet · **pflege-sauger** · pflegeset/behaelter-haare
- Beschreibung: Wohin verschwinden eigentlich die ganzen Haare beim Bürsten?

## 2 – LED-Geschirr
- Stimme: Darum sieht dich nachts kein Autofahrer mit deinem Hund! · Um fünf ist es dunkel, und dunkles Fell verschwindet komplett. · Dieses Geschirr leuchtet rot, grün oder blau. · Eine Stunde laden, bis zu zwanzig Stunden Licht. · Den Preis siehst du unten links.
- Text im Bild: Fehler Nr. 1 beim *Gassi*
- Bilder: **auto-nacht** · **led-dunkel** · **led-nacht** · geschirr/knopf-usb
- Beschreibung: Würdest du deinen Hund nachts auf der Straße sehen?

## 3 – Mini-Staubsauger
- Stimme: Zeig das bloß keinem Hundehalter! · Hundehaare im Auto? Einmal drüber, und weg. · Klein, ohne Kabel, passt sogar in den Getränkehalter. · Über einundzwanzigtausend Mal verkauft. · Den Preis siehst du unten links.
- Text im Bild: Das *Auto* nach dem Gassi
- Bilder: staubsauger/seite-licht · **auto-haare** · staubsauger/zubehoer · stolz
- Beschreibung: Wie sieht dein Rücksitz nach dem Gassi aus?

## 4 – Schnüffelball
- Stimme: Darum ist dein Hund nach dem Spaziergang immer noch aufgedreht! · Ihm fehlt Arbeit für die Nase. · Leckerli in die Stoffrollen, und er sucht alles heraus. · Über einundzwanzigtausend Mal verkauft. · Den Preis siehst du unten links.
- Text im Bild: Laufen allein *reicht nicht*
- Bilder: springend · schnueffelnd · **schnueffelball-sucht** · erschoepft
- Beschreibung: Warum dein Hund nach dem Gassi nicht müde ist.

## 5 – Schnüffelteppich
- Stimme: Jeder Hundehalter braucht das an Regentagen! · Wenn keiner raus will, staut sich die Energie. · Leckerli verstecken, und er findet alles mit der Nase. · Vier Komma sieben Sterne bei den Käufern. · Den Preis siehst du unten links.
- Text im Bild: Regen = *Chaos* zu Hause?
- Bilder: **regen-fenster** · schuh · schnueffelteppich-frisst · stolz
- Beschreibung: Was tun, wenn es draußen nur regnet?

## 6 – Leckschale
- Stimme: An Silvester machen viele Hundehalter diesen Fehler! · Sie lassen ihren Hund mit dem Knallen allein. · Lecken hilft beim Runterkommen. · Joghurt oder Nassfutter in diese Schale, die Noppen machen es langsam. · Den Preis siehst du unten links.
- Text im Bild: Silvester: *Fehler Nr. 1*
- Bilder: **silvester-angst** · aengstlich · **leckschale-leckt** · leckschale/blau-schraeg
- Beschreibung: Silvester kommt – ist dein Hund vorbereitet?

## 7 – Snack-Ball
- Stimme: Darum ist der Napf bei deinem Hund in zehn Sekunden leer! · Er schlingt, statt zu fressen. · In diesem Ball fällt das Futter Stück für Stück heraus. · Für kleine Hunde, und das unter zwanzig Euro. · Schau unten links.
- Text im Bild: *10 Sekunden* – Napf leer
- Bilder: wartet-napf · schlingt · **snackball-rollt** · welpe-sitzt
- Beschreibung: Wie schnell ist der Napf bei deinem Hund leer?

## 8 – Badebürste
- Stimme: Jeder Hundehalter braucht das! · Shampoo oben rein, und beim Bürsten schäumt es von allein. · Weiche Borsten massieren, statt zu ziepen. · Fast dreißigtausend Mal verkauft, unter zwanzig Euro. · Schau unten links.
- Text im Bild: Baden *ohne Drama*
- Bilder: badebuerste/tuerkis · badebuerste/schaum · badewanne · stolz
- Beschreibung: Baden, ohne dass dein Hund wegläuft?

## 9 – Futter-Puzzle
- Stimme: Darum macht dein Hund Unsinn, wenn ihm langweilig ist! · Sein Kopf will beschäftigt werden. · Schieber auf, Scheibe drehen, erst dann gibt es Futter. · Und das für unter zwanzig Euro. · Schau unten links.
- Text im Bild: Langeweile = *Unsinn*
- Bilder: schuldig · nachdenken · **puzzle-pfote** · puzzle/rosa-offen
- Beschreibung: Was dein Hund wirklich braucht, wenn er Unsinn macht.

## 10 – Rollball
- Stimme: Zeig das bloß keinem Hundehalter! · Dein Hund stupst ihn an, und er rollt von allein los. · Er zwitschert wie ein Vogel und hat Seile zum Zerren. · Für kleine Hunde, unter zwanzig Euro. · Schau unten links.
- Text im Bild: Wenn du *weg* bist …
- Bilder: rollball/vorne · ball-stupsen · ball-zerren · ball-maul
- Beschreibung: Was macht dein Hund, wenn du nicht da bist?

## (ersetzt) Codes 4.12. abends (nach Kritik: keine Kreise, Mann + Frau, nichts abgeschnitten)
Bild 1 immer `renders/chatgpt/hund-und-paar.png`.

### Code 1 – Bild 2: `renders/chatgpt/code1-produkte.png`
Namen: frau-buerstet, mann-pflegeset, frau-auto-sauger, teppich-sucht, mann-staunt-napf, frau-snackball
```
Bild 1 zeigt unseren Hund, unseren Mann (rote Kapuzenjacke) und unsere Frau (grüner Pulli). Bild 2 zeigt unsere Produkte Nr. 1 bis 4.
Zeichne genau diese Figuren (gleicher Zeichenstil, gleiche Farben, gleiche Linien, gleiche Kleidung) mit genau diesen Produkten in 6 Szenen nebeneinander in 2 Reihen auf reinweißem Hintergrund. Ohne Hintergrund-Bild, ohne Kreise, ohne Schatten, ohne Text, ohne Zahlen. Alle Personen, der Hund und die Produkte immer komplett von Kopf bis Fuß zu sehen, nichts abgeschnitten, jede Szene mit viel Abstand:
1. die Frau kniet und bürstet den Hund mit einer normalen Bürste, viele Hundehaare fliegen durch die Luft, die Frau schaut genervt
2. der Mann kniet und pflegt den entspannten Hund mit dem Handstück vom Pflegeset Nr. 1, das ganze Gerät mit Schlauch steht daneben
3. die Frau saugt mit dem Mini-Staubsauger Nr. 2 Hundehaare von einem einzelnen Autositz, der Hund sitzt daneben und schaut zu
4. der Hund steckt die Nase in genau den Schnüffelteppich Nr. 3 und sucht Leckerli
5. der Mann schaut verblüfft auf seine Armbanduhr, der Hund sitzt zufrieden vor einem leeren Napf
6. die Frau füllt Trockenfutter in den Snack-Ball Nr. 4, der Hund sitzt daneben und wartet aufgeregt
```

### Code 2 – Bild 2: `renders/chatgpt/code2-produkte.png`
Namen: mann-erschrocken, frau-gassi-dunkel, mann-led-gassi, led-sitzt, frau-troestet, frau-leckschale
```
Bild 1 zeigt unseren Hund, unseren Mann (rote Kapuzenjacke) und unsere Frau (grüner Pulli). Bild 2 zeigt Produkt Nr. 1 (leuchtendes Hundegeschirr) und Nr. 2 (blaue Leckschale).
Zeichne genau diese Figuren (gleicher Zeichenstil, gleiche Farben, gleiche Linien, gleiche Kleidung) in 6 Szenen nebeneinander in 2 Reihen auf reinweißem Hintergrund. Ohne Hintergrund-Bild, ohne Kreise, ohne Schatten, ohne Text, ohne Zahlen. Alle Personen und der Hund immer komplett von Kopf bis Fuß zu sehen, nichts abgeschnitten, jede Szene mit viel Abstand:
1. der Mann hält den Hund an der Leine und hält sich erschrocken die Hand vor die Augen, weil ihn grelles Licht blendet
2. die Frau geht mit dem Hund an der Leine spazieren, der Hund trägt kein Geschirr, beide sind nur schwach beleuchtet wie am Abend
3. der Mann geht fröhlich mit dem Hund spazieren, der Hund trägt genau das Geschirr Nr. 1 und es leuchtet hell grün
4. der Hund sitzt stolz und trägt genau das Geschirr Nr. 1, es leuchtet hell grün
5. die Frau sitzt auf dem Boden und tröstet den ängstlichen Hund, der sich an sie kuschelt
6. die Frau stellt dem Hund die Leckschale Nr. 2 mit Joghurt hin, der Hund schleckt glücklich
```

## Codes für 5.12. – Hund + Produkt (wie puzzle-pfote / ball-stupsen), ohne Menschen
Nutzer 4.12.: 28 markierte Bilder gelöscht. Schritt für Schritt aufbauen, 2 Codes pro Tag.
Bild 1 immer `renders/chatgpt/hund-stil.png`.

### Code 3 – Bild 2: `renders/chatgpt/code3-produkte.png`
Namen: led-sitzt, led-laeuft, teppich-sucht, teppich-zufrieden, bad-buerste, pflegeset-liegt
```
Bild 1 zeigt unseren Hund. Bild 2 zeigt unsere Produkte Nr. 1 bis 4.
Zeichne genau diesen Hund (Australian Shepherd, blue merle, gleicher Zeichenstil, gleiche Farben, gleiche Linien) mit genau diesen Produkten in 6 Szenen nebeneinander in 2 Reihen auf reinweißem Hintergrund. Ohne Hintergrund-Bild, ohne Kreise, ohne Menschen, ohne Text, ohne Zahlen. Hund und Produkt immer komplett zu sehen, nichts abgeschnitten, jede Szene mit viel Abstand:
1. der Hund sitzt stolz und trägt genau das Geschirr Nr. 1, es leuchtet hell grün
2. der Hund läuft fröhlich und trägt genau das Geschirr Nr. 1, es leuchtet hell grün
3. der Hund steckt die Nase in genau den Schnüffelteppich Nr. 2 und sucht Leckerli
4. der Hund liegt zufrieden auf genau dem Schnüffelteppich Nr. 2
5. der Hund sitzt glücklich in einer kleinen Wanne voller Schaum, die türkise Bürste Nr. 3 liegt am Wannenrand
6. der Hund liegt entspannt neben genau dem Pflegeset Nr. 4, der Behälter ist voller Hundehaare
```

### Code 4 – Bild 2: `renders/chatgpt/code4-produkte.png`
Namen: sauger-haare, sauger-staunt, leckschale-entspannt, snackball-wartet, schnueffelball-maul, schnueffelball-schlaeft
```
Bild 1 zeigt unseren Hund. Bild 2 zeigt unsere Produkte Nr. 1 bis 4.
Zeichne genau diesen Hund (Australian Shepherd, blue merle, gleicher Zeichenstil, gleiche Farben, gleiche Linien) mit genau diesen Produkten in 6 Szenen nebeneinander in 2 Reihen auf reinweißem Hintergrund. Ohne Hintergrund-Bild, ohne Kreise, ohne Menschen, ohne Text, ohne Zahlen. Hund und Produkt immer komplett zu sehen, nichts abgeschnitten, jede Szene mit viel Abstand:
1. der Hund sitzt schuldig neben einem Haufen Hundehaare, daneben liegt genau der Mini-Staubsauger Nr. 1
2. der Hund schaut staunend auf genau den Mini-Staubsauger Nr. 1, dessen durchsichtiger Behälter voller Hundehaare ist
3. der Hund liegt entspannt und zufrieden neben genau der Leckschale Nr. 2
4. der Hund sitzt gespannt vor genau dem Snack-Ball Nr. 3 und wartet
5. der Hund trägt genau den Schnüffelball Nr. 4 stolz im Maul
6. der Hund schläft glücklich eingerollt neben genau dem Schnüffelball Nr. 4
```
