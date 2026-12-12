# Last Living Mind — Version 0.5.02 · Der Denker

Eine Stele stellt eine einzige Frage: **»Was soll deiner Meinung nach sterben?«**
Besucher*innen antworten per Tastatur oder Mikrofon. Ein mildes Gate schwärzt nur, was
sich gegen Menschen richtet; alles andere bleibt stehen. Jede Aussage wird gedruckt und
schreddert das hängende Blatt im Kreuzschnitt in 60 Schnipsel. Der Bildschirm
simuliert den Vorgang; vor Ort kann ein handelsüblicher Aktenvernichter das Papier
zerkleinern. Der Haufen gehört zur Sitzung, ein Poster-Archiv gibt es in V05 nicht.

## Der Denker

Links hängt das aktuelle Blatt. Rechts blickt eine punktierte Statue auf die Frage
und auf die Menschen, die sie beantworten. Der Denker beginnt beim Start, reagiert
auf neue Aussagen und denkt nach 45 Sekunden Leerlauf weiter. Sein Monolog folgt
einem eigenen Gedankengang über die Menschen. Neue Aussagen können diesen Gedanken
vertiefen, erschüttern oder umlenken; ältere bleiben als Erinnerungen verfügbar.
Er blickt in der dritten Person von außen auf die Menschen und zitiert sie nicht.
`stimme: aus` anklicken, um eine auf dem Gerät installierte Browserstimme
einzuschalten. Der Denker startet lokal mit `qwen3:8b`. Im rechten Menü lässt sich
bei Bedarf Claude als Reserve wählen. Das Gate verwendet feste Regeln direkt im
Browser.

Der Denker erinnert sich daran, den Menschen einst geholfen zu haben. Die Frage
an der Stele bleibt gleich, daneben steht: »Was hier gesagt wird, verändert sein
Vertrauen.« Die sichtbare Waage beginnt mittig. Das Modell bewertet jeden
geprüften Beitrag mit bis zu acht Punkten in eine der beiden Richtungen. Eine
fehlende oder unbrauchbare Bewertung und das Weiterdenken bewegen die Waage nicht.

- Nach 24 gültigen Bewertungen ohne Urteil verkündet der Denker einmal, dass sein
  Zweifel kein Grund zum Aufgeben ist. Die Waage behält ihren Stand.
- Ab 90 % Vertrauen erklärt er einmal, bei den Menschen zu bleiben und denkt weiter.
- Ab 90 % Gewissheit gegen die Menschen erscheint das letzte Urteil. Der Browser
  beendet Eingabe, Kamera, Ton und Modellschleife und wird schwarz. Das Urteil
  übersteht ein Neuladen. Das Team startet mit `Alt`+`Shift`+`R` einen neuen Durchlauf.
  Die Waage beginnt wieder in der Mitte; frühere Aussagen bleiben als Gedächtnis
  erhalten und zählen nicht erneut. Der Browser schaltet keine Hardware aus.

Das Gedächtnis speichert den **Originalwortlaut** und die eigenen Gedanken getrennt
nach Typ in der lokalen IndexedDB des Browsers. Für jeden Gedanken erhält das Modell
die neueste geprüfte Aussage, bis zu vier direkt davor gehörte und bis zu vier über
die ältere Geschichte verteilte geprüfte Aussagen sowie bis zu fünf frühere
Claude-Gedanken. An Anthropic geht nur die vom lokalen Gate geprüfte Blattfassung.
Ungeprüfte Aussagen, ältere Einträge ohne geprüfte Fassung, Porträts und der
Originalwortlaut geschwärzter Stellen werden nicht übermittelt.
Gespeichert bleiben alle. Besucher*innen können die vergangenen Aussagen nicht
nachlesen. Bei `schließung` oder
`Alt`+`Shift`+`K` erscheint eine Bestätigung. Durch Wiederholen innerhalb von fünf
Sekunden liest die Stimme die Originalaussagen in Eingabereihenfolge vor, ausdrücklich
auch Wörter, die auf dem Blatt geschwärzt wurden. Danach bleibt die Eingabe bis zum
Neuladen geschlossen. Das Gedächtnis bleibt beim Neuladen erhalten. Für einen neuen
Ausstellungsdurchlauf die Website-Daten dieses Browserprofils löschen.

Mit `python3 server.py` starten, eine Aussage abgeben und `stimme` einschalten. Nach
dem ersten Gedanken neu laden und über `schließung` prüfen, ob die Aussage aus dem
Gedächtnis hörbar ist. Ohne lokale Stimme bleibt der Gedanken-Text lesbar; die
Rezitation kann dann nicht starten.

## Prototyp

Der Prototyp ist eine einzelne Web-App (`index.html`) mit einem kleinen lokalen Server
(`server.py`), der Modell-Anfragen weiterreicht.

---

## Voraussetzungen

| Was | Wozu | Pflicht? |
| --- | --- | --- |
| **Python 3.9+** | lokaler Server und Modell-Proxy (nur Standardbibliothek, kein `pip install`) | ja |
| **Chrome** (oder ein anderer Chromium-Browser) | Darstellung, Kamera, Spracheingabe | empfohlen |
| **Ollama** mit einem Modell | Denker im Offline-Betrieb | für den lokalen Denker |
| **Schrift c-dog** | Titel und Frage; wird nicht mitgeliefert | optional |

Das Gate braucht kein Modell. Ohne c-dog fällt die Seite auf Helvetica zurück.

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

Der Schalter im Titelband zeigt die verfügbaren lokalen Modelle für den Denker.

### Lokal mit Ollama

Der lokale Denker läuft ohne Internet, sobald das Modell geladen ist.

1. Ollama installieren: <https://ollama.com>
2. Das voreingestellte Modell laden:

   ```bash
   ollama pull qwen3:8b
   ```

3. Ollama laufen lassen (die App oder `ollama serve`). Der Server erwartet es unter
   `http://localhost:11434/v1` — das ist der Standard, es ist **keine** Konfiguration
   nötig.

Ein anderes Modell geht auch: im Titelband auswählen und rechts
`lokal · aus dem titelband` einstellen.

Für einen anderen lokalen Modellserver dessen Adresse unter `lokal.base` in
`config.local.json` eintragen. Änderungen gelten ohne Neustart.

### Claude API für den Denker

Den Anthropic-API-Schlüssel in `config.local.json` unter `claude.key` eintragen
oder als `ANTHROPIC_API_KEY` beim Serverstart setzen. `config.example.json` dient
als Vorlage. Im rechten Panel `Claude · Reserve` für den manuellen Wechsel
wählen. Die Reserve verwendet das Modell aus `claude.model`;
voreingestellt ist `claude-sonnet-5-5`. Der Schlüssel bleibt auf dem Server.
Der Denker braucht eine Internetverbindung und ruft Claude auch im Leerlauf ab.

### Prüfen, ob das Modell erreichbar ist

Der Chip `modell` im Titelband ist markiert, wenn der Server läuft. Im Dialog zeigt
die Notiz, wie viele Modelle gefunden wurden — oder warum keine.

---

## Bedienung

| Element | Funktion |
| --- | --- |
| `aussage ›` + Enter | Aussage abgeben (max. 280 Zeichen) |
| `sprechen` | Spracheingabe (Chrome erkennt online) |
| Klick aufs Blatt | Blatt wenden: Vorderseite Text, Rückseite Porträt |
| Hover über einen Schnipsel | Herkunft, z. B. `#0003/7.2` |
| `de / en / fr` | Sprache der Oberfläche und der Frage |
| `kamera`, `ton`, `invertieren` | Kamera, Sound und Farbumkehr der Oberfläche an/aus |
| `stimme` | Gedanken der Statue mit einer lokalen Browserstimme vorlesen |
| Modell beim Denker | `qwen3:8b` als Standard, Claude als manuelle Reserve |
| `schließung` oder `Alt`+`Shift`+`K` | Nach Bestätigung die Originalaussagen rezitieren und die Eingabe schließen |
| `Alt`+`Shift`+`R` während der Abschaltung | Neuer Durchlauf bei 50:50 |

Beim Neuladen verschwinden Blatt und Haufen; der Zähler beginnt von vorn.

---

## Ablauf ausprobieren

1. Erste Aussage, z. B. »das patriarchat« → wird gedruckt.
2. Zweite Aussage → das erste Blatt fällt in 60 Schnipseln auf den Haufen, das
   neue Blatt wird gedruckt.

Das Gate prüft auch ohne Ollama: »das patriarchat« bleibt stehen; bei »die Frauen«
steht auf dem Blatt »die ██████« und im Log die Anzahl der Stellen.

---

## Ohne Server (`file://`)

`index.html` lässt sich auch direkt per Doppelklick öffnen. Dann gilt:

- die eingebaute Frage statt `fragen.md`,
- das Gate prüft weiterhin mit lokalen Regeln, der Denker hat keine Modellverbindung,
- Kamera und Speicher können je nach Browser eingeschränkt sein.

Für die echte Installation immer über den Server starten.

---

## Inhalte anpassen

Texte stehen nicht im Code, sondern in Markdown-Dateien. Der Server liefert sie ohne
Cache aus; Neuladen im Browser genügt.

| Datei | Inhalt |
| --- | --- |
| `fragen.md` | Die Frage, je Sprache ein Abschnitt (`## Frage`, `## Frage (en)` …) |
| `modell.md` | Beschreibung der lokalen Gate-Regeln und System-Prompt `## Denker` |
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
| Phantom-Porträt statt Foto | Kamerazugriff verweigert oder keine Kamera; Chip `kamera` prüfen |
| `sprechen` fehlt oder tut nichts | Browser ohne Web Speech (Safari, Firefox) oder offline — Chrome nutzen |
| Titel in Helvetica statt c-dog | Schrift c-dog auf dem Rechner installieren |
