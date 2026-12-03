# AGENTS.md

## Projekt

**notiz-terminal** — eine einzelne, offline lauffähige Web-App in `index.html`.

Der Nutzer tippt unten im Terminal eine Aussage und drückt Enter. Daraus entsteht ein
A4-Blatt mit zehn Zeilen, Protokoll und Porträt. Das vorherige Blatt wird dabei in zehn
Streifen geschnitten; die Streifen gehen ins Archiv nebenan und werden dort zu
Collagen verklebt.

## Start

- Kein Build, keine Installation, kein Server nötig.
- `index.html` direkt im Browser öffnen (Doppelklick bzw. `file://`).
- Kamera: Der Browser fragt beim ersten Druck nach Freigabe. Ohne Kamera erscheint
  ein „Phantom-Porträt“, damit die App trotzdem funktioniert.

## Dateien

| Datei            | Inhalt                                                              |
| ---------------- | ------------------------------------------------------------------- |
| `index.html`     | Komplette App: Markup, CSS und Vanilla-JS in einer Datei.            |
| `VERFASSUNG.md`  | Regelwerk der Installation: sieben Regeln, Ende, Betrieb.            |
| `PROTOKOLL.md`   | Vorlage für das System-Protokoll an der Stele.                      |
| `AGENTS.md`      | Diese Datei.                                                         |

## Verhalten (Soll)

1. Eingabe im Prompt `aussage ›` + Enter (max. 280 Zeichen).
2. Foto wird per `getUserMedia` aufgenommen: gespiegelt, im A4-Hochformat
   zugeschnitten, schwarz-weiß und kontrastreich, in zehn waagerechte Scheiben geteilt.
3. Das Blatt ist A4 hoch und besteht aus **zehn gleich hohen Bändern**, je eine Zeile,
   links nummeriert. Die Aussage läuft mit ` · ` wiederholt über alle zehn Zeilen;
   Umbruch an Wortgrenzen, die letzte Zeile endet hart. Band 1 trägt klein den Kopf,
   Band 10 unter Zeile 10 das System-Protokoll. Eine Frage gibt es im Prototyp nicht.
4. Existiert bereits ein Blatt, wird es zuerst geschnitten: Es bleibt stehen, eine
   Klinge fährt von unten nach oben und hält an jeder Fuge. Jedes Band fällt einzeln
   (Band 10 zuerst) und gleitet von der Bühne in die Galerie.
5. Danach wird das neue Blatt gedruckt: Es hängt am Schlitz und wächst von oben nach
   unten; der Druckkopf läuft mit, Zeile 1 erscheint zuerst.
6. Es existiert immer **genau ein** aktives Blatt. Es dreht sich alle paar Sekunden auf
   die Rückseite (randloses Porträt mit Schnittmarken); ein Klick wendet es sofort.
7. Das Terminal-Log protokolliert Eingaben, Kamera-, Schnitt- und Archiv-Ereignisse.
8. Das Protokoll folgt den Textbausteinen A/B in `PROTOKOLL.md`; es wird mit dem Blatt
   geschnitten und liegt danach auf Streifen 10.
9. Die Galerie rechts (auf dem Handy unter der Bühne) zeigt oben die losen Streifen,
   darunter die Collagen. Jeder Streifen trägt seine Herkunft (`#0003/7`); Hover oder
   Klick auf die Herkunft hebt alle Streifen desselben Blatts hervor.
10. Collagen: Ab dem zweiten Schnitt wird pro Schnitt eine Collage geklebt. Jede
    Position wird zufällig aus den losen Streifen derselben Position gefüllt; Nachbarn
    stammen nie vom selben Blatt; jeder Streifen wird genau einmal verwendet. Auf der
    Rückseite entsteht so ein zusammengesetztes Gesicht. Ein Klick wendet die Collage.
    `speichern` am Collagen-Kopf lädt ein Poster herunter: PDF mit zwei Seiten im
    A2-Hochformat (Seite 1 Vorderseite, Seite 2 Rückseite, Versätze gespiegelt, damit
    beidseitiger Druck deckt). Das ist die Ausnahme zu Regel 6 der Verfassung.
11. Archiv und Zähler werden in IndexedDB gespeichert. Nach dem Neuladen ist die Stele
    leer; das nächste Blatt ist eine Erstbesetzung mit fortlaufender ID.
    `archiv: leeren` leert das Archiv nach einer Rückfrage (zweiter Klick).

## Technik & Regeln

- **Keine externen Abhängigkeiten**: keine Bibliotheken, Fonts, CDNs oder
  Netzwerkaufrufe. Die Datei muss offline funktionieren.
- Alles in `index.html` halten; keine Build-Kette einführen.
- UI-Sprache: Deutsch. Die Fläche folgt der Designsprache von Dieter Rams, das Log
  bleibt eine Terminal-Ausgabe.
- Nutzertexte immer per `textContent` einsetzen, nicht ungefiltert per `innerHTML`.
- Animationen über CSS bzw. Web Animations API; `prefers-reduced-motion` beachten.
- Kamera-Stream beim Deaktivieren sauber stoppen (`getTracks().forEach(t => t.stop())`).
- Sound ist optional (WebAudio), per Button stummschaltbar. Präferenz in
  `localStorage`, Zugriffe wegen `file://` immer in `try/catch`.
- Das Blatt liegt ohne Zufallsneigung im Raster. Alle Größen im Blatt sind in `cqw`
  angegeben (das Blatt ist ein Container), damit Blatt, Streifen und Collagen in jeder
  Breite gleich aussehen. Das Band (`renderBand`) ist die gemeinsame Einheit.
- Der Zeilenumbruch wird per Canvas `measureText` bei 1000 px Referenzbreite
  berechnet; Schriftgröße (3,8cqw) und Textbreite (84cqw) in CSS und JS müssen
  zusammenpassen.
- Das Blatt ist eine 3D-Karte (`preserve-3d`): Vorderseite zehn Bänder, Rückseite
  Porträt. Beim Schneiden wird die Karte auf die Vorderseite gedreht und nur diese
  geklont: zehn Stücke in der festen Ebene `#flyLayer` (Viewport-Koordinaten).
- Die Drehung läuft über CSS-Transition und `setTimeout`; `prefers-reduced-motion`
  schaltet sie ab, ein Klick wendet das Blatt dann manuell. Mit reduzierter Bewegung
  entfallen auch Druck-, Klingen- und Fallanimation: Die Streifen liegen sofort im
  Archiv, das neue Blatt erscheint fertig.
- Das Archiv liegt in IndexedDB (Datenbank `notiz-terminal`), Zugriffe in `try/catch`.
  Ohne IndexedDB (z. B. `data:`-Vorschau, gesperrter Speicher) gilt das Archiv nur für
  die Sitzung, und das Log meldet das.
- Der Poster-Export baut das PDF selbst (je Seite ein Canvas-JPEG, keine Bibliothek)
  und zeichnet die Bänder per Canvas nach; Maße in `u` (= 1cqw) wie im Blatt.
- Das Gate ist im Prototyp simuliert und nimmt jede Aussage an. Es liefert keine Zahlen,
  also druckt das Protokoll die Kriterien ohne Werte (`—`) und einen festen Grund —
  nicht mit erfundenen Zahlen (siehe `PROTOKOLL.md`, Felder). Die echte Prüfinstanz ist
  der Installation vorbehalten.

## Testen

- Schneller Syntaxcheck des Script-Blocks mit `node --check`.
- Im Browser: Aussage eingeben, Enter, prüfen ob das Blatt von oben nach unten
  gedruckt wird; zweite Aussage eingeben und prüfen, ob die Klinge von unten nach oben
  schneidet und zehn Streifen in der Galerie landen; dritte Aussage: erste Collage.
- Prüfen, ob das Blatt nach einigen Sekunden auf die Porträt-Seite dreht und ob eine
  Collage per Klick ihr zusammengesetztes Gesicht zeigt.
- Neu laden: Archiv und Zähler bleiben, die Stele ist leer.
- Konsole muss fehlerfrei bleiben.
- Fallback ohne Kamera (Phantom-Porträt) mitprüfen.
- Collage `speichern`: PDF öffnet mit zwei Seiten, Vorder- und Rückseite.

## Nicht ohne Rückfrage ändern

- Ein-Notiz-Verhalten (jede neue Aussage ersetzt die vorherige).
- Deutsche UI-Texte und die Rams-Gestaltung.
- Offline-Fähigkeit (eine einzige Datei ohne Abhängigkeiten).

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

Die Oberfläche folgt der Designsprache von Dieter Rams: „Weniger, aber besser“.

- Flächen: helles Neutralgrau und Papierweiß; keine Verläufe, keine Glows, keine Muster
  außer den funktionalen Rillen des Shredders.
- Farbe: eine Akzentfarbe (`--accent`) für Eingabe, aktiven Zustand und Warnungen; Grün
  nur als Betriebsanzeige.
- Raster: 8-px-Rhythmus, linksbündige Kanten. Das Blatt ist A4 hoch (1 : 1,414),
  füllt die Bühnenhöhe und ist höchstens 520 px breit.
- Porträt: schwarz-weiß, kontrastreich, randlos; keine Farbgebung.
- Schrift: Helvetica für Aussage und Beschriftung; Monospace nur für Maschinendaten
  (Zeit, Protokoll, Log).
- Beschriftung: klein, Großbuchstaben, weite Laufweite; Zustände als `kamera: an`,
  `ton: aus`.
- Keine Deko: keine Zufallsneigung, keine Emoji-Symbole in den Chips, Schatten nur als
  feine Tiefe. Collagen: Streifen bündig mit Haarlinie, nur waagerecht um höchstens
  ±6 px versetzt, nie gedreht.
- Animation: kurz und gerichtet — Drucken von oben nach unten, Klinge (`--accent`) von
  unten nach oben, Streifen fallen und gleiten ins Archiv.

## Prüfschritt nach jeder Änderung

Kurz und konkret, zum Beispiel:

1. `index.html` im Browser öffnen.
2. Eine Aussage eintippen und Enter drücken.
3. Erwartung: Das Blatt wird gedruckt; eine zweite Aussage schneidet das erste in
   zehn Streifen, die in der Galerie landen.
