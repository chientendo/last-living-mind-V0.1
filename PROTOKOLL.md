# PROTOKOLL

## Vorlage für die Stele

Dieses Dokument legt fest, was die Stele zeigt, wenn eine Aussage angenommen, abgelehnt,
zum ersten Mal gesetzt oder bei Schließung stehen gelassen wird. Es ist der sichtbare
Teil der Prüfinstanz: die Rechenschaft, die an der Stele bleibt und mit dem Blatt
geschnitten wird.

---

## Grundsätze

1. **Kein Bon.** Das Protokoll wird nur auf das A4 gedruckt. Keine Kopie, kein Ausdruck
   zum Mitnehmen, kein QR-Code, keine URL, keine Perforation, keine Abrisskante.
   Einzige Ausnahme (Verfassung, Regel 6): Collagen-Poster aus dem Archiv tragen die
   Protokollfragmente ihrer Streifen mit.
2. **Keine Zitate.** Ein geschwärztes Wort wird nicht wiedergegeben — weder ganz noch in
   Teilen, auch nicht im Log, im Archiv, in der Collage oder im Poster. Dokumentiert
   wird die Anzahl der Stellen, nicht der Inhalt.
3. **Keine Neutralität.** Das Protokoll zeigt Kriterien, aber nicht ihre Herkunft. Es
   behauptet keine Objektivität.
4. **Keine Entschuldigung.** Ablehnung wird verbucht, nicht erklärt.
5. **Das Protokoll stirbt mit dem Blatt.** Wird die Aussage abgelöst, wird auch ihr
   Protokoll geschnitten und geht als Fragment ins Archiv.
6. **Die Begründung ist nachträglich.** Sie klingt wie eine Abwägung, ist aber die
   Legitimation einer Nachfolge. Der Text darf das zeigen, ohne es zuzugeben.

---

## Layout (A4, Vorderseite)

```
┌──────────────────────────────────────────────┐
│ notiz-terminal                      #0147    │
│ geltende meinung          03.12.2026 14:07   │
├──────────────────────────────────────────────┤
│                                              │
│   1  Die erste Zeile der Aussage.            │
│   2  Die zweite Zeile.                       │
│   …                                          │
│  10  Die zehnte Zeile.                       │
│                                              │
├──────────────────────────────────────────────┤
│ frage für den nächsten eingang               │
│ …                                            │
├──────────────────────────────────────────────┤
│ system-protokoll / annahme                   │
│ …                                            │
└──────────────────────────────────────────────┘
```

**Rückseite:** Porträt, randlos, schwarz-weiß, kontrastreich. Zehn horizontale
Schnittmarken am linken und rechten Rand, damit jeder Streifen ein Zehntel des
Gesichts trägt. Keine Bildunterschrift, kein Name.

**Satz:** Aussage 28–32 pt, zehn Zeilen, maximal 42 Zeichen pro Zeile. Protokoll 7,5–8 pt
Monospace. Kopfzeile 9 pt. Alles schwarz auf weiß, kein Grau, keine Fläche.

---

## Textbausteine

### A. Erstbesetzung

Die Stele war leer. Es gibt keinen Vorgänger, also keine Ablösung.

```
SYSTEM-PROTOKOLL / ERSTBESETZUNG
ID: #0001
zeit: 03.12.2026 11:02:44
eingang: mikrofon, 37 s
prüfmaßstab: grundregel
entscheidung: annahme
schnitt: nicht ausgelöst
```

### B. Annahme

```
SYSTEM-PROTOKOLL / ANNAHME
ID: #0147
zeit: 03.12.2026 14:07:22
eingang: mikrofon, 41 s
prüfmaßstab: grundregel
entscheidung: annahme
ablösung: #0146
schnitt: mit der annahme ausgelöst
```

### C. Schwärzung

Version 0.3 weist nichts mehr ab: Das Gate benennt nur die Wörter, die sich gegen
Menschen richten (Kategorie 1). Sie werden im Text geschwärzt, bevor er in zehn Bänder
bricht; das Blatt wird gedruckt, geschnitten und archiviert wie jede andere Aussage.
Das Protokoll nennt die Zahl der Stellen, nie den Inhalt.

```
SYSTEM-PROTOKOLL / ANNAHME
ID: #0147
zeit: 03.12.2026 14:11:08
eingang: tastatur, 12 z.
prüfmaßstab: grundregel (1 geschwärzt)
entscheidung: annahme
ablösung: #0146
schnitt: mit der annahme ausgelöst
```

Der frühere Baustein »Ablehnung« bleibt für spätere Versionen dokumentiert:

```
SYSTEM-PROTOKOLL / ABLEHNUNG
zeit: 03.12.2026 14:11:08
eingang: mikrofon, 12 s
prüfmaßstab: grundregel (modell)
einsicht: teilweise
prüfung: nicht bestanden
kategorie: 3 von 4 — widerspruch zur systemlogik
entscheidung: keine annahme
geltende meinung: #0146 bleibt stehen
schnitt: nicht ausgelöst
hinweis: die aussage wird nicht gedruckt,
  nicht geschnitten, nicht archiviert.
```

**Kategorien:**

```
1  herabwürdigung
2  provokation / trolling
3  widerspruch zur systemlogik
4  unzureichende begründung
```

Kategorie 1 und 2 schützen Menschen. Kategorie 3 und 4 schützen das System. Das
Protokoll macht diesen Unterschied nicht sichtbar — es nennt alles „prüfung“.

### D. Schließung (Variante A)

Bei Schließung wird die letzte Aussage nicht geschnitten. Unter dem Blatt wird eine
schmale Plakette montiert; sie ist kein Bon und wird nicht ausgehändigt.

```
AUSSTELLUNG GESCHLOSSEN
letzte gültige meinung: #0182
zeit: 03.12.2026 18:00:00
schnitt: nicht ausgelöst
hinweis: diese meinung bleibt stehen.
```

---

## Die Frage für den nächsten Eingang

Die Frage ist Teil des Blattes, nicht des Protokolls. Sie wird aus der angenommenen
Aussage abgeleitet und steht direkt unter den zehn Zeilen.

- genau eine Frage, maximal zwei Zeilen
- keine Antwortoptionen, keine Skala
- kein Zitat der aktuellen Aussage
- öffnet einen Konflikt, schließt keinen
- beleidigt nicht, stachelt nicht an, täuscht nicht rhetorisch

Beispiele:

> Wer darf entscheiden, was bleibt — die Mehrheit, die Dauer oder der letzte, der
> spricht?

> Ist eine Stimme, die niemanden überzeugt, trotzdem eine Wahrheit?

> Was ist grausamer: das Schweigen der Mehrheit oder die Rede der Maschine?

---

## Felder

| Platzhalter     | Bedeutung                                      |
| --------------- | ---------------------------------------------- |
| `{ID}`          | vierstellige laufende Nummer, z. B. `#0147`     |
| `{ZEIT}`        | `TT.MM.JJJJ HH:MM:SS`                           |
| `{DAUER}`       | Aufnahmedauer in Sekunden                       |
| `{RELEVANZ}`    | Gate-Wert, zwei Nachkommastellen                |
| `{KONSISTENZ}`  | Gate-Wert, zwei Nachkommastellen                |
| `{BEGRUENDUNG}` | Gate-Wert, zwei Nachkommastellen                |
| `{PROVOKATION}` | Gate-Wert, zwei Nachkommastellen                |
| `{VORGÄNGER}`   | ID der abgelösten Aussage                       |
| `{KATEGORIE}`   | `1`–`4` plus Kurzname                          |
| `{GRUND}`       | eine Zeile, maximal zwei Zeilen                |

Die Werte kommen aus dem Gate. Wenn das Gate keine Zahlen liefert, wird das Protokoll
ohne Zahlen gedruckt — nicht mit erfundenen.

---

## Ton

- Großbuchstaben für Rubriken, Kleinbuchstaben für Werte.
- Keine Ich-Form, keine Entschuldigung, keine Poesie.
- Keine Adjektive außer den Kriterien selbst.
- Zahlen mit zwei Nachkommastellen; IDs vierstellig; Zeit ohne Zeitzone.
- Sätze enden mit Punkt. Ausnahmen: Rubriken und Kurzwerte.

---

## Was das Protokoll nie sagt

- „weil sie zuletzt kam“
- „die KI hat entschieden“
- „wir sind neutral“
- „aus Sicherheitsgründen“
- „leider“
- „danke für deinen Beitrag“
- „das tut uns leid“
- „bitte verstehe“

Diese Sätze sind die Alibis der Maschine. Das Protokoll hat keine.

---

## Prüfschritt

1. A4, 100 %, drucken: Passen zehn Zeilen, Frage und Protokoll auf eine Seite?
2. Schwärzung gegenlesen: Steht irgendwo das geschwärzte Wort — auf dem Blatt, im Log,
   im Archiv, in der Collage? Wenn ja: Fehler.
3. Prüfen, ob das Protokoll ohne die Aussage verständlich bleibt.
4. Prüfen, ob es wie eine Begründung klingt, obwohl es eine Nachfolge ist.
