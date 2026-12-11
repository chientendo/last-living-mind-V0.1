# Last Living Mind — Version 0.4

Eine Stele stellt eine einzige Frage: **»Was soll deiner Meinung nach sterben?«**
Besucher*innen antworten per Tastatur oder Mikrofon. Ein mildes Gate schwärzt nur, was
sich gegen Menschen richtet; alles andere bleibt stehen. Jede Aussage wird gedruckt und
schneidet das hängende Blatt in zehn Streifen, die auf einen Schnipselhaufen fallen.
Jedes Blatt kommt ins Archiv; von dort lässt es sich als zweiseitiges A2-Poster
drucken. Zusammengelegt wird nicht mehr von der Maschine, sondern vor Ort: Poster
schneiden, Streifen in ein Becken, am Tisch zu einer Collage legen.
Das Poster beidseitig bei 100 % an der langen Kante wenden und entlang der
Bandgrenzen schneiden.

Der Prototyp ist eine einzelne Web-App (`index.html`) mit einem kleinen lokalen Server
(`server.py`), der Modell-Anfragen weiterreicht.

---

## Voraussetzungen

| Was | Wozu | Pflicht? |
| --- | --- | --- |
| **Python 3.9+** | lokaler Server und Modell-Proxy (nur Standardbibliothek, kein `pip install`) | ja |
| **Chrome** (oder ein anderer Chromium-Browser) | Darstellung, Kamera, Spracheingabe | empfohlen |
| **Ollama** mit einem Modell | Gate (welche Wörter geschwärzt werden), offline | optional |
| **Claude- oder OpenAI-Schlüssel** | statt Ollama ein Cloud-Modell | optional |
| **Schrift c-dog** | Titel, Frage und »archiv«; wird nicht mitgeliefert | optional |

Ohne Modell läuft alles trotzdem: Aussagen werden dann ungeprüft und ungeschwärzt
angenommen. Ohne c-dog fällt die Seite auf Helvetica zurück.

Python prüfen:

```bash
python3 --version
```

---

## Schnellstart

1. Im Projektordner den Server starten:

   ```bash
   python3 server.py
   ```

   Oder im Finder `start.command` doppelklicken: Das startet den Server und öffnet
   den Browser von selbst. (Beim ersten Mal ggf. Rechtsklick → *Öffnen*, weil macOS
   unbekannte Skripte blockiert.)

2. Im Browser öffnen: <http://localhost:8030>

3. Kamera- und Mikrofonzugriff erlauben, wenn der Browser fragt.

4. Eine Aussage tippen und mit Enter abschicken.

Beenden mit `ctrl + c` im Terminal.

Anderer Port, falls 8030 belegt ist:

```bash
PORT=8040 python3 server.py
```

---

## Modell einrichten

Die App braucht ein Sprachmodell für eine Sache: das Gate (welche Wörter werden
geschwärzt?). Es gibt drei Anbieter; eingerichtet wird mindestens einer.

### Variante A: lokal mit Ollama (empfohlen für die Ausstellung)

Läuft komplett ohne Internet.

1. Ollama installieren: <https://ollama.com>
2. Das voreingestellte Modell laden:

   ```bash
   ollama pull qwen3-vl:8b-instruct
   ```

3. Ollama laufen lassen (die App oder `ollama serve`). Der Server erwartet es unter
   `http://localhost:11434/v1` — das ist der Standard, es ist **keine** Konfiguration
   nötig.

Ein anderes Modell geht auch: in der App den Chip `modell` öffnen und es auswählen.

### Variante B: Claude oder eine andere OpenAI-kompatible API

1. Die Vorlage kopieren:

   ```bash
   cp config.example.json config.local.json
   ```

2. In `config.local.json` den Schlüssel eintragen:

   ```json
   {
     "lokal":  { "base": "http://localhost:11434/v1", "key": "" },
     "claude": { "key": "sk-ant-…" },
     "andere": { "base": "https://api.openai.com/v1", "key": "sk-…" }
   }
   ```

   Für Claude reicht alternativ die Umgebungsvariable `ANTHROPIC_API_KEY`.

3. In der App auf `modell` klicken, den Anbieter wählen und `übernehmen`.

`config.local.json` steht in `.gitignore`, wird vom Server nie ausgeliefert und darf
**nie** committet werden. Änderungen gelten ohne Neustart.

### Prüfen, ob das Modell erreichbar ist

Der Chip `modell` im Titelband ist markiert, wenn der Server läuft. Im Dialog zeigt
die Notiz, wie viele Modelle gefunden wurden — oder warum keine. Nicht eingerichtete
Anbieter sind ausgegraut.

---

## Bedienung

| Element | Funktion |
| --- | --- |
| `aussage ›` + Enter | Aussage abgeben (max. 280 Zeichen) |
| `sprechen` | Spracheingabe (Chrome erkennt online) |
| Klick aufs Blatt | Blatt wenden: Vorderseite Text, Rückseite Porträt |
| Hover über einen Streifen im Haufen | Herkunft, z. B. `#0003/7` |
| `archiv` | Vollbild-Board mit allen Blättern: ziehen, zoomen, Suche nach ID, `speichern` als A2-PDF zum Ausschneiden |
| `de / en / fr` | Sprache der Oberfläche und der Frage |
| `kamera`, `ton`, `invertieren` | Kamera, Sound und Farbumkehr der Oberfläche an/aus |

Archiv und Zähler bleiben nach dem Neuladen erhalten (IndexedDB im Browser). Die Stele
selbst startet leer. Zum Zurücksetzen im Archiv `archiv: leeren` zweimal klicken.

---

## Ablauf ausprobieren

1. Erste Aussage, z. B. »das patriarchat« → wird gedruckt.
2. Zweite Aussage → die Klinge schneidet das erste Blatt, zehn Streifen fallen auf
   den Haufen, das neue Blatt wird gedruckt.
3. `archiv` öffnen → jede Aussage steht dort als Blatt, Vorderseite die zehn Bänder,
   Rückseite das Porträt. `speichern` lädt das Poster als PDF.

Ohne Modell steht im Log `ohne modell — ungeprüft angenommen`, das Blatt wird
ungeschwärzt gedruckt.

---

## Ohne Server (`file://`)

`index.html` lässt sich auch direkt per Doppelklick öffnen. Dann gilt:

- die eingebaute Frage statt `fragen.md`,
- kein Modell: kein Gate, nichts geschwärzt,
- Kamera und Speicher können je nach Browser eingeschränkt sein.

Für die echte Installation immer über den Server starten.

---

## Inhalte anpassen

Texte stehen nicht im Code, sondern in Markdown-Dateien. Der Server liefert sie ohne
Cache aus; Neuladen im Browser genügt.

| Datei | Inhalt |
| --- | --- |
| `fragen.md` | Die Frage, je Sprache ein Abschnitt (`## Frage`, `## Frage (en)` …) |
| `modell.md` | System-Prompt für das Gate (`## Gate`); `## Collage` gilt nur in 0.3 |
| `VERFASSUNG.md` | Regelwerk der Installation |
| `PROTOKOLL.md` | Vorlage für das System-Protokoll an der Stele |
| `AGENTS.md` | Ausführliche Spezifikation, Code-Stil und Testliste |

---

## Fehlerbehebung

| Problem | Lösung |
| --- | --- |
| `Address already in use` | Port belegt: anderen Port wählen (`PORT=8040 python3 server.py`) |
| Dialog: »server nicht erreichbar« | Seite wurde per `file://` geöffnet — über `http://localhost:8030` öffnen |
| Dialog: »modelle nicht abrufbar« | Ollama läuft nicht, oder Schlüssel/Adresse in `config.local.json` falsch |
| Alle Aussagen werden ungeprüft gedruckt | Kein Anbieter eingerichtet oder Modell nicht geladen (`ollama list`) |
| Phantom-Porträt statt Foto | Kamerazugriff verweigert oder keine Kamera; Chip `kamera` prüfen |
| `sprechen` fehlt oder tut nichts | Browser ohne Web Speech (Safari, Firefox) oder offline — Chrome nutzen |
| Titel in Helvetica statt c-dog | Schrift c-dog auf dem Rechner installieren |
