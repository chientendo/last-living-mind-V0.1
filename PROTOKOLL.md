# PROTOKOLL

Was die Stele über einen Durchlauf festhält: das Kurzprotokoll auf Band 10 des Blatts,
den vollständigen Annahme-Zettel und den Ablehnungs-Zettel. Umgesetzt in `index.html`
(`protocolFields`, `shortProtocol`, `fullProtocol`, `reject`).

---

## Grundsätze

1. **Kein Bon.** Zettel bleiben an der Stele (im Prototyp: in der Parcours-Spalte), bis
   der nächste Durchlauf beginnt. Keine Kopie, kein Export, kein QR-Code.
2. **Fassung statt Zitat.** Eine abgelehnte Aussage wird nicht wiedergegeben; der
   Zettel nennt nur die Nummer der gescheiterten Fassung. Die Begründung stammt vom
   Gegner und kann den Inhalt streifen — das ist eine bekannte Lücke des Prototyps.
3. **Pro Gegner eine Zeile.** Urteil, geprüfte Fassung, Begründung. So bleibt
   nachvollziehbar, wie der Parcours die Aussage verändert hat.
4. **Keine erfundenen Werte.** Die Gegner liefern Urteile, keine Zahlen. Das Protokoll
   druckt keine Punktwerte.
5. **Das Protokoll stirbt mit dem Blatt.** Band 10 wird mitgeschnitten und liegt danach
   als Fragment im Archiv.

---

## Zeichen

| Zeichen | Bedeutung |
| --- | --- |
| `✓` | bestanden |
| `↻` | anpassen (Fassung musste geändert werden, Stufe bestanden) |
| `✗` | gescheitert |
| `*` | durch Operator entschieden |
| `f2` / `2` | geprüfte Fassung (0 = erste Antwort) |

Kürzel der Gegner stehen in `filter/*.md` unter `## Karte` (`kuerzel`).

---

## A. Startaussage (Band 10)

```
SYSTEM-PROTOKOLL / STARTAUSSAGE                #0000
setzung startaussage (fragen.md) · parcours keiner · schnitt nicht ausgelöst
```

## B. Annahme (Band 10, kurz)

```
SYSTEM-PROTOKOLL / ANNAHME                     #0007
zeit 05.12.2026 14:07:22 · eingang tastatur, 61 z.
· parcours T✓0 A↻0 S✓1 Sa✓1 V✓1 · schluss T✓f1 A✓f1
· ablösung #0006 · schnitt durch besucher*in ausgelöst
```

`eingang` ist `sprache`, sobald eine Fassung oder Antwort per Spracheingabe kam.

## C. Annahme (Zettel, vollständig)

```
SYSTEM-PROTOKOLL / ANNAHME · #0007
frage: Ergänze oder widerlege den Satz, der gerade hängt.
zeit: 05.12.2026 14:07:22
modell: lokal / qwen3-vl:8b-instruct

1 Der Türsteher: bestanden, fassung 0
  Verständlich, passend, nicht herabwürdigend.
2 Die Archivarin: anpassen, fassung 0
  …
…

fassung 0: …
fassung 1: …

ablösung: #0006
schnitt: durch besucher*in ausgelöst
```

## D. Ablehnung (Zettel)

```
SYSTEM-PROTOKOLL / ABLEHNUNG
gescheitert an: Die Skeptikerin, fassung 1
grund: …
entscheidung: keine annahme
geltende meinung: #0006 bleibt stehen
schnitt: nicht ausgelöst
hinweis: die aussage wird nicht gedruckt, nicht geschnitten, nicht archiviert.
```

Scheitert die Endfassung in der Schlusskontrolle, steht dort
`gescheitert an: schlusskontrolle`.

---

## Ton

- Großbuchstaben für Rubriken, Kleinbuchstaben für Werte.
- IDs vierstellig; Zeit `TT.MM.JJJJ HH:MM:SS` ohne Zeitzone.
- Keine Entschuldigung, keine Ich-Form der Maschine — die Ich-Form gehört den Gegnern,
  und nur in ihrer Begründung.
- Das Protokoll sagt nie: „weil sie zuletzt kam“, „die KI hat entschieden“, „wir sind
  neutral“, „leider“, „danke für deinen Beitrag“.

---

## Prüfschritt

1. Einen Durchlauf gewinnen: Steht auf Band 10 jeder Gegner mit Zeichen und Fassung?
2. Einen Durchlauf verlieren: Nennt der Zettel Gegner und Fassung, aber nicht die
   Aussage selbst?
3. Ohne Modell spielen: Trägt jede Operator-Entscheidung ein `*`?
