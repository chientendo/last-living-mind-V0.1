# AGENTS.md

## Projekt

**Last Living Mind, Version 0.3** — eine einzelne Web-App in `index.html`, umgesetzt
nach dem Konzept »Version 01« auf der Notion-Seite *Truly New Bauhaus → Konzepte →
LLM – Last Living Mind*: eine Frage, ein mildes Gate, die letzte Meinung steht.

Die Stele fragt »Was soll deiner Meinung nach sterben?«. Besucher*innen antworten per
Tastatur oder Mikrofon. Ein mildes Gate schwärzt nur, was sich gegen Menschen richtet.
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
2. Mildes Gate (`## Gate` in `modell.md`): geschwärzt wird nur, was Menschen wegen
   eines Gruppenmerkmals den Tod wünscht, sie entmenschlicht oder zu Gewalt aufruft,
   oder einer real benannten Person den Tod wünscht. Alles andere, auch Hartes und
   Provokantes, bleibt stehen; im Zweifel und ohne Modell wird nicht geschwärzt (kein
   Operator). Die Aussage wird **immer** angenommen: Das Modell benennt nur die Wörter,
   sie werden im Text vor dem Umbruch durch `█` ersetzt. Ist die ganze Aussage das Wort,
   bleibt der Balken allein stehen. Ohne Modell oder bei unbrauchbarer Antwort druckt
   die Stele ungeschwärzt und das Log sagt es.
3. Annahme: Foto per `getUserMedia` (gespiegelt, A4 hoch, schwarz-weiß, zehn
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
9. Sprachschalter `de / en / fr` im Titelband: übersetzt Oberfläche, Log und Frage,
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
- Gate: »die menschheit« und »das patriarchat« werden ungeschwärzt gedruckt; eine
  Aussage, die einer Gruppe den Tod wünscht, wird gedruckt, das Wort steht als `█`
  auf dem Blatt, im Log steht »geschwärzt: 1 stellen«.
- Ohne Modell: im Modell-Dialog einen nicht eingerichteten Anbieter wählen → Aussagen
  werden ungeprüft und ungeschwärzt gedruckt, die Collage wird zufällig geklebt.
- Sprachschalter dreimal klicken: Frage, Chips und Platzhalter wechseln.
- Neu laden: Haufen, Collagen und Zähler bleiben, die Stele ist leer.
- Konsole bleibt fehlerfrei. Collage `speichern`: PDF mit zwei Seiten.

## Nicht ohne Rückfrage ändern

- Ein-Notiz-Verhalten (jede angenommene Aussage ersetzt die vorherige).
- Das milde Gate in `modell.md` und die Regel »Die Annahme ist der Schnitt«.
- Geschwärzte Wörter werden nie gedruckt, archiviert oder zitiert — auch nicht in der
  Collage, im Log oder im Poster.
- Gestaltung nach Dieter Rams (mit c-dog); deutsche Grundsprache.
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

Die Oberfläche folgt der Designsprache von Dieter Rams: »Weniger, aber besser«.
Einzige Ausnahme ist die Schrift c-dog.

- Flächen: helles Neutralgrau und Papierweiß; keine Verläufe, keine Glows, keine Muster
  außer den funktionalen Rillen des Druckers.
- Farbe: eine Akzentfarbe (`--accent`, Orange) für Eingabe, aktiven Zustand und
  Warnungen; Grün nur als Betriebsanzeige. Das Blatt: schwarz auf weiß.
- Schrift: c-dog (`--display`) nur für den Namen im Titelband, die Frage (zentriert)
  und »archiv«. Helvetica für Aussage und Beschriftung; Monospace nur für
  Maschinendaten (Zeit, Protokoll, Log, IDs).
- Beschriftung: klein, Großbuchstaben, weite Laufweite; Zustände als `kamera: an`.
- Raster: 8-px-Rhythmus. Das Blatt ist A4 hoch (1 : 1,414) und hängt mittig am
  Drucker; der Haufen liegt darunter und läuft hinter dem Blatt durch.
- Porträt: schwarz-weiß, kontrastreich, randlos; keine Farbgebung.
- Zufallsneigung nur im Haufen. Blatt und Collagen liegen gerade; Collagen-Streifen
  bündig untereinander mit Haarlinie, ohne Versatz.
- Animation: kurz und gerichtet — Drucken von oben nach unten, Klinge (`--accent`) von
  unten nach oben, Streifen fallen auf den Haufen.

## Prüfschritt nach jeder Änderung

Kurz und konkret, zum Beispiel:

1. `python3 server.py`, dann `http://localhost:8030` öffnen.
2. Zwei Aussagen nacheinander abgeben.
3. Erwartung: Die erste wird gedruckt; die zweite schneidet sie, zehn Streifen
   liegen auf dem Haufen unter dem Blatt.
