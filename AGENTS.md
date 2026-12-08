# AGENTS.md

## Projekt

**Last Living Mind, Version 0.3** — eine einzelne Web-App in `index.html`, umgesetzt
nach dem Konzept »Version 01« auf der Notion-Seite *Truly New Bauhaus → Konzepte →
LLM – Last Living Mind*: eine Frage, ein mildes Gate, die letzte Meinung steht.

Die Stele fragt »Was soll deiner Meinung nach sterben?«. Besucher*innen antworten per
Tastatur oder Mikrofon. Ein mildes Gate weist nur ab, was sich gegen Menschen richtet.
Wird die Aussage angenommen, wird das hängende Blatt sofort
in zehn Streifen geschnitten, die auf den Schnipselhaufen unter dem Blatt fallen, und
das neue Blatt wird gedruckt. Ab dem
zweiten Schnitt wählt das Modell aus dem Haufen je Position einen Streifen; sie werden
zu einer Collage geklebt und kommen ins Archiv.

## Start

```bash
python3 server.py
```

Dann `http://localhost:8030` öffnen (oder `start.command` im Finder doppelklicken).
`server.py` liefert den Ordner aus und reicht `/api/llm`, `/api/models`, `/api/config`
an Ollama, Claude oder eine OpenAI-kompatible API weiter (nur Standardbibliothek, nur
`127.0.0.1`). Schlüssel stehen in `config.local.json` (Vorlage:
`config.example.json`, nie committen). Ohne Server (`file://`) läuft die Seite mit
eingebauter Frage, Collagen werden zufällig geklebt.

Schrift: **c-dog** muss auf dem Rechner installiert sein; sie wird nicht mitgeliefert.
Fehlt sie, fällt die Seite auf Helvetica zurück.

## Dateien

| Datei            | Inhalt                                                              |
| ---------------- | ------------------------------------------------------------------- |
| `index.html`     | Komplette App: Markup, CSS und Vanilla-JS in einer Datei.            |
| `server.py`      | Lokaler Server und Modell-Proxy (aus Version 0.2, Port 8030).        |
| `fragen.md`      | Die Frage, je Sprache ein Abschnitt (`## Frage`, `## Frage (en)` …). |
| `modell.md`      | System-Prompt für die Collage (`## Collage`).                        |
| `VERFASSUNG.md`  | Regelwerk der Installation: sieben Regeln, Ende, Betrieb.            |
| `PROTOKOLL.md`   | Vorlage für das System-Protokoll an der Stele.                      |
| `AGENTS.md`      | Diese Datei.                                                         |

Frage und Prompts gehören in die `.md`-Dateien, nicht in den Code. `index.html` liest
sie beim Laden; im Code steht nur der Rückfall für `file://`.

## Verhalten (Soll)

1. Die Frage steht als Headline über Drucker und Blatt. Eingabe im Prompt
   `aussage ›` + Enter (max. 280 Zeichen) oder über `sprechen` (Web Speech; Chrome
   erkennt online, das Log sagt es beim ersten Mal).
2. Mildes Gate (`## Gate` in `modell.md`): abgewiesen wird nur, was Menschen wegen
   eines Gruppenmerkmals den Tod wünscht, sie entmenschlicht oder zu Gewalt aufruft,
   oder einer real benannten Person den Tod wünscht. Alles andere, auch Hartes und
   Provokantes, wird angenommen; im Zweifel und ohne Modell ebenfalls (kein Operator).
   Abgewiesen: ein ruhiger Hinweis »nicht gedruckt« über dem Blatt, das Blatt bleibt
   hängen, das Echo im Log wird gelöscht, nichts wird gedruckt oder archiviert.
3. Annahme: Foto per `getUserMedia` (gespiegelt, A4 hoch, als ASCII-Art, zehn
   Scheiben), ohne Kamera ein Phantom-Porträt. Hängt ein Blatt, wird es sofort
   geschnitten (Verfassung, Regel 5): Die Klinge fährt von unten nach oben, jedes Band
   fällt einzeln auf den Haufen. Danach wird das neue Blatt gedruckt.
4. Das Blatt ist A4 hoch mit **zehn gleich hohen Bändern**, je eine Zeile, links
   nummeriert. Die Aussage läuft mit ` · ` wiederholt über alle zehn Zeilen; Umbruch
   an Wortgrenzen, die letzte Zeile endet hart. Band 1 trägt den Kopf, Band 10 das
   System-Protokoll (Eingang, Prüfmaßstab, Ablösung, Schnitt).
5. Es existiert immer **genau ein** aktives Blatt. Es dreht sich alle paar Sekunden auf
   die Rückseite (Porträt mit Schnittmarken); ein Klick wendet es sofort.
6. Der Schnipselhaufen sind die losen Streifen: leicht gedreht, Lage und Drehung aus
   der Streifen-ID, sichtbar die obersten 40. Hover zeigt die Herkunft (`#0003/7`).
7. Collagen: Ab dem zweiten Schnitt wird pro Schnitt eine Collage geklebt. Das Modell
   wählt je Position einen Streifen so, dass ein zusammenhängender Zehnzeiler
   entsteht; Nachbarn stammen nie vom selben Blatt, jeder Streifen wird genau einmal
   verwendet. Ohne Modell oder bei ungültiger Auswahl: Zufall. Die Streifen verlassen
   den Haufen; auf der Rückseite entsteht ein zusammengesetztes Gesicht.
8. Archiv-Board: Der Chip `archiv` öffnet eine Vollbild-Fläche mit allen Collagen.
   Ziehen verschiebt, Mausrad oder Pinch zoomt, Klick wendet. Die Suche nach ID
   markiert die Streifen einer Aussage auf dem Board und im Haufen. `speichern` lädt
   ein Poster: PDF mit zwei Seiten im A2-Hochformat (Ausnahme zu Regel 6).
9. Schalter `sprache` im Panel MODULE: übersetzt Oberfläche, Log und Frage,
    die Spracherkennung folgt. Blatt, Protokoll und Poster bleiben deutsch. Neue
    Sprache: Eintrag in `I18N` und `## Frage (xx)` in `fragen.md`.
10. Archiv und Zähler liegen in IndexedDB (`last-living-mind`). Nach dem Neuladen ist
    die Stele leer; das nächste Blatt ist eine Erstbesetzung mit fortlaufender ID.
    `archiv: leeren` im Board leert nach einer Rückfrage (zweiter Klick).

- Kamera-Stream beim Deaktivieren sauber stoppen (`getTracks().forEach(t => t.stop())`).
- Sound (WebAudio), Sprache und Modell werden in `localStorage` gemerkt, Zugriffe in
  `try/catch`.
- Alle Größen im Blatt sind in `cqw`; das Band (`renderBand`) ist die gemeinsame
  Einheit für Blatt, Haufen und Collage.
- Der Zeilenumbruch wird per Canvas `measureText` bei 1000 px Referenzbreite
  berechnet (`LINE_FONT`, Helvetica); Schriftgröße (3,8cqw) und Textbreite (84cqw) in CSS
  und JS müssen zusammenpassen. Der Poster-Export zeichnet mit derselben Schrift.
- `prefers-reduced-motion`: keine Druck-, Klingen- und Fallanimation; die Streifen
  liegen sofort auf dem Haufen, das neue Blatt erscheint fertig.

## Testen

- Syntax: Script-Block aus `index.html` mit `node --check` prüfen;
  `python3 -m py_compile server.py`.
- Über den Server: eine Aussage → wird angenommen und gedruckt. Zweite Aussage →
  Klinge schneidet, zehn Streifen fallen auf den Haufen. Dritte Aussage → das Log
  meldet `collage … geklebt (ki-auswahl)`, das Board zeigt sie.
- Gate: »die menschheit« und »das patriarchat« werden angenommen; eine Aussage, die
  einer Gruppe den Tod wünscht, zeigt »nicht gedruckt«, das Blatt bleibt hängen.
- Ohne Modell: im Modell-Dialog einen nicht eingerichteten Anbieter wählen → Aussagen
  werden ungeprüft gedruckt, die Collage wird zufällig geklebt.
- Schalter `sprache` dreimal klicken: Frage, Chips und Platzhalter wechseln.
- Neu laden: Haufen, Collagen und Zähler bleiben, die Stele ist leer.
- Konsole bleibt fehlerfrei. Collage `speichern`: PDF mit zwei Seiten.

## Nicht ohne Rückfrage ändern

- Ein-Notiz-Verhalten (jede angenommene Aussage ersetzt die vorherige).
- Das milde Gate in `modell.md` und die Regel »Die Annahme ist der Schnitt«.
- Abgewiesene Aussagen werden nie gedruckt, archiviert oder zitiert.
- HUD-Gestaltung (Rot auf Schwarz, Blatt bleibt Papier); deutsche Grundsprache.
- Betrieb ohne Internet mit lokalem Modell (Ausnahme: Spracherkennung in Chrome).

# Projektregeln

- Halte `index.html` direkt im Browser lauffähig. Gib mir nach jeder Änderung einen
  kurzen Schritt, mit dem ich das Ergebnis prüfen kann.
- Code-Stil und Benennung sind hier festgelegt und gelten für jede Änderung.

## Code-Stil

- Eine Datei, kein Build: Markup, CSS und Vanilla-JS bleiben in `index.html`.
- Einrückung: 2 Leerzeichen. Semikolons setzen. Einfache Anführungszeichen im JS;
  Template-Literals für zusammengesetztes HTML.
- `const` ist der Standard, `let` nur bei Neuzuweisung, `var` nie.
- Eine Funktion, eine Aufgabe; früh zurückkehren statt tief verschachteln.
- Wiederkehrende Zeiten, Größen und Grenzwerte als benannte Konstante am Anfang des
  jeweiligen Abschnitts.
- Nutzertexte: Deutsch, Terminal-Optik klein. Code-Bezeichner: Englisch.
- Kommentare: kurze deutsche Sätze; Abschnitte mit Banner-Kommentaren gliedern.
- Browser-APIs, die unter `file://` scheitern können (`localStorage`, `indexedDB`,
  `AudioContext`, `getUserMedia`), immer in `try/catch` kapseln.
- Animationen über CSS oder Web Animations API; `prefers-reduced-motion` respektieren.

## Benennung

- Variablen und Funktionen: `camelCase` (`noteCount`, `capturePhoto`).
- Funktionen beginnen mit einem Verb (`startCamera`, `createNote`, `handleSubmit`).
- Booleans beschreiben den Zustand (`cameraReady`, `soundOn`, `busy`), kein `is`-Zwang.
- Konstanten auf Modulebene: `UPPER_SNAKE_CASE`.
- DOM-Referenzen: `fooEl` für Elemente, `fooBtn` für Buttons, `fooLayer` für Ebenen
  (`logEl`, `camBtn`, `flyLayer`).
- HTML-IDs: `camelCase` (`noteArea`, `soundBtn`). CSS-Klassen: `kebab-case`
  (`band-head`, `sh-slot`), keine BEM-Unterstriche.
- CSS-Custom-Properties: `kebab-case` (`--paper`, `--sh-body`).
- Nutzereingaben immer per `textContent` einsetzen, nie ungefiltert per `innerHTML`.

## Gestaltung

Die Oberfläche ist ein HUD-Terminal: rot auf Schwarz, technisch, mit ASCII- und
Pixel-Optik. Das Blatt und die Streifen bleiben Papier und liegen über allen
Bildschirmeffekten.

- Farbe: Korallenrot `--hud` (`#f2554a`) auf `--bg` (`#1b191c`); das helle Thema
  (`html.light`, Schalter `thema`) setzt Rot `#c8312a` auf Papierweiß. Kein Grün.
  Gefüllter Block = Aufmerksamkeit, gefüllte Quadrate = bereit/aktiv. Das Blatt:
  schwarz auf weiß.
- Raster: drei Spalten bei 1920 × 1080 (Log links; Bühne mit Frage, Drucker, Blatt
  und Eingabe darunter; Panels SYSTEM und MODULE rechts), sauber bis 1280 px Breite.
  8-px-Rhythmus.
- Schrift: Systemschriften. Helvetica fett in Großbuchstaben für Titel und Knöpfe,
  Menlo für alles andere; c-dog (`--display`) nur für die Frage, ohne Band, in der
  Farbe der Menschen (`--human`).
- Beschriftung: HUD-Großbuchstaben, Werte als `[ an ]`; Texte über `I18N` (de/en/fr).
  Das SYSTEM-Panel zeigt nur echte Werte.
- Elemente: Emblem als Pixel-Monogramm LLM; Boot-Sequenz nur beim Laden mit echten
  Prüfungen; Lauftext nur während gearbeitet wird; segmentierter Balken mit echten
  Schritten in der Druckerkarte; Labyrinth für leere Zustände; Urteil und
  Modell-Dialog im Rahmen mit Plus-Markern (`.frame`).
- Effekte zurückhaltend: Scanlines und rote Vignette (`--screen`), leichter Glow;
  `prefers-reduced-motion` schaltet Bewegung ab.
- Porträt: ASCII-Art (`applyAsciiArt`), dunkle Zeichen auf Papier, randlos.
- Zufallsneigung nur im Haufen. Blatt und Collagen liegen gerade; Collagen-Streifen
  bündig untereinander mit Haarlinie, ohne Versatz.
- Animation: kurz und gerichtet — Drucken von oben nach unten, Klinge von unten nach
  oben, Streifen fallen auf den Haufen.

## Prüfschritt nach jeder Änderung

Kurz und konkret, zum Beispiel:

1. `python3 server.py`, dann `http://localhost:8030` öffnen.
2. Zwei Aussagen nacheinander abgeben.
3. Erwartung: Die erste wird gedruckt; die zweite schneidet sie, zehn Streifen
   liegen auf dem Haufen unter dem Blatt.
