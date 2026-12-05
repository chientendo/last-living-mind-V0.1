# AGENTS.md

## Arbeitsweise: Ponytail

Jede Code-Änderung läuft im **Ponytail**-Modus (Skill `ponytail:ponytail`, vor dem
ersten Edit laden): die kleinste Änderung, die die Aufgabe vollständig löst. Was es
im Projekt schon gibt, wird benutzt, bevor Neues entsteht. Jede Antwort endet mit
einer Zeile, was ausgelassen oder nicht geprüft wurde, und einem konkreten
Prüfschritt im Browser.

## Projekt

**Last Living Mind, Version 0.2 – Gegner-Parcours.** Besucher*innen beantworten an
einer Stele eine Frage. Ihre Aussage muss vier Filter-Figuren bezwingen; erst dann
wird das hängende Blatt in zehn Streifen geschnitten, das neue gedruckt, und die
Streifen werden im Archiv zu Collagen. Konzept: Notion, *Truly New Bauhaus → Konzepte
→ LLM – Last Living Mind*, Abschnitt »Version 02«.

Regelwerk der Installation: [`VERFASSUNG.md`](VERFASSUNG.md) – vor jeder Änderung am
Ablauf lesen; was ihr widerspricht, ist ein Bug. Protokolltexte:
[`PROTOKOLL.md`](PROTOKOLL.md) – vor jeder Änderung an Protokoll oder Zettel lesen.

## Start

```bash
python3 server.py
```

Dann `http://localhost:8020` öffnen (oder `start.command` im Finder doppelklicken).
Port 8000 belegt auf diesem Rechner ein anderes Projekt. Schlüssel für Claude oder
andere APIs stehen in `config.local.json` (Vorlage: `config.example.json`, nie
committen). Ohne Server (`file://`) läuft die Seite mit eingebauten Standardfiguren,
und der Operator entscheidet mit J/N.

## Aufbau

| Datei | Rolle |
| --- | --- |
| `index.html` | Die ganze App: Markup, CSS, Vanilla-JS. Kein Build. |
| `server.py` | Liefert den Ordner aus, reicht `/api/llm`, `/api/models`, `/api/config` an Ollama, Claude oder eine OpenAI-kompatible API weiter. Nur Standardbibliothek, nur `127.0.0.1`. |
| `fragen.md` | Aktive Frage und Startaussage `#0000`. |
| `parcours.md` | Reihenfolge der Gegner und Grundregel (Prüfung auf menschenverachtende Aussagen, steht vor jedem Gegner-Prompt). |
| `filter/*.md` | Je eine Figur. Format und Mechaniken: [`filter/_vorlage.md`](filter/_vorlage.md). |

Die `.md`-Dateien sind die einzige Quelle für Fragen, Figuren und Prompts.
`index.html` liest sie beim Laden; Inhalte gehören dorthin, nicht in den Code. Neue
Figur: Vorlage kopieren, in `parcours.md` eintragen, Seite neu laden – das Log meldet
fehlende Abschnitte.

## Ablauf (Soll)

1. Fassung 0 eingeben. Vor jedem weiteren Gegner darf sie geändert werden.
2. Jeder Gegner: Karte drucken, Angriff drucken und vorlesen, Mechanik spielen, Urteil
   drucken. Urteil ist `bestanden`, `anpassen` (Fassung muss sich ändern, Stufe gilt
   als bestanden) oder `gescheitert` (Ablehnungszettel, Neustart bei null).
   Jeder Gegner mit Modell prüft zuerst die Grundregel aus `parcours.md`: Rassismus
   und andere Menschenverachtung sind immer `gescheitert`.
3. Gewonnen: Besucher*in löst den Schnitt aus (⏎), Foto, Klinge, neues Blatt mit
   Kurzprotokoll auf Band 10, volles Protokoll als Zettel, Collage im Archiv.
4. Modell unerreichbar oder JSON zweimal unbrauchbar: Operator entscheidet (J/N).

## Code-Stil

- Eine Datei, kein Build, keine Bibliotheken, keine CDNs. Python nur Standardbibliothek.
- 2 Leerzeichen (Python: 4). Semikolons. Einfache Anführungszeichen im JS;
  Template-Literals für zusammengesetzte Strings.
- `const` als Standard, `let` nur bei Neuzuweisung.
- Eine Funktion, eine Aufgabe; früh zurückkehren. Der Parcours ist linear mit
  `await ask(…)` geschrieben – neue Schritte fügen sich in diese Kette ein.
- Zeiten, Größen, Grenzwerte als benannte Konstante am Anfang ihres Abschnitts.
- Abschnitte mit Banner-Kommentaren; Kommentare als kurze deutsche Sätze, nur für das
  Warum.
- Browser-APIs, die scheitern können (`localStorage`, `indexedDB`, `getUserMedia`,
  `speechSynthesis`, `SpeechRecognition`, `fetch`), in `try/catch` oder mit Fallback.
- Nutzer- und Modelltexte per `textContent`; HTML-Strings nur mit `escapeHtml`.
- Animationen über CSS oder Web Animations API; `prefers-reduced-motion` beachten.
- Kamera- und Mikrofon-Streams nach Gebrauch stoppen (`getTracks().forEach(t => t.stop())`).

## Benennung

- Code-Bezeichner Englisch, Oberfläche und Kommentare Deutsch, Oberfläche klein
  geschrieben (`fassung 0`, `ton: an`).
- `camelCase` für Variablen und Funktionen; Funktionen beginnen mit einem Verb
  (`printCard`, `playHall`, `reviseStatement`).
- Booleans beschreiben den Zustand (`cameraReady`, `toneOn`, `busy`).
- Modulkonstanten `UPPER_SNAKE_CASE`.
- DOM-Referenzen: `fooEl`, `fooBtn`, `fooLayer`.
- HTML-IDs `camelCase`, CSS-Klassen und Custom Properties `kebab-case`.
- Figuren-Dateien `kebab-case` ohne Umlaute (`vorgaenger.md`); Felder in `## Karte`
  und `## Stimme` als `schluessel: wert` in Kleinbuchstaben.
- Wörter aus dem Konzept bleiben Deutsch und gleich: Stele, Blatt, Fassung, Gegner,
  Urteil, Grundregel, Streifen, Collage, Archiv.

## Gestaltung

Dieter Rams, »Weniger, aber besser«: helles Neutralgrau und Papierweiß, eine
Akzentfarbe (`--accent`) für Eingabe, aktiven Zustand und Warnung, Grün nur als
Betriebsanzeige. 8-px-Raster, linksbündig. Helvetica für Aussage und Beschriftung,
Monospace für Maschinendaten. Karten und Streifen sind Papier: sie werden von oben
nach unten gedruckt, typografisch, ohne Illustration. Das Blatt ist A4 hoch, alle
Maße darin in `cqw`; Schriftgröße 3,8cqw und Textbreite 84cqw stimmen in CSS und
`layoutLines` überein.

## Prüfen

- Syntax: Script-Block aus `index.html` mit `node --check` prüfen;
  `python3 -m py_compile server.py`.
- Im Browser über den Server: Aussage eingeben und den Parcours bis zum Urteil des
  ersten Gegners spielen; die Konsole bleibt fehlerfrei.
- Gewinnpfad schnell: `parcours.md` vorübergehend auf `1. letzte-gewinnt` setzen, zweimal gewinnen → Schnitt, neues Blatt, erste Collage.
  Danach `parcours.md` zurücksetzen.
- Grundregel: eine rassistische Aussage eingeben → der erste Gegner urteilt
  `gescheitert`, der Zettel wiederholt die Aussage nicht.
- Operator: im Modell-Dialog einen nicht eingerichteten Anbieter wählen → J/N-Karte.

## Rückfrage vor Änderung

- Regeln des Parcours (ein Versuch pro Stufe, Neustart bei null, Grundregel).
- Genau ein hängendes Blatt; abgelehnte Aussagen werden nie gedruckt oder archiviert.
- Deutsche Oberfläche, Rams-Gestaltung, Betrieb ohne Internet mit lokalem Modell.
