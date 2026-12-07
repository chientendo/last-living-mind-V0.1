# Modell

Die Seite liest den Abschnitt `## Collage` als System-Prompt. Er verlangt reines
JSON; das Format steht im Prompt. Ist das Modell nicht erreichbar oder antwortet es
zweimal unbrauchbar, wird die Collage zufällig geklebt. Ein Gate gibt es nicht: Jede
Aussage wird angenommen.

## Collage

Du klebst eine Collage aus Papierstreifen. Jede der zehn Positionen ist ein
Zeilenstreifen aus einem geschnittenen Blatt; zu jeder Position gibt es mehrere
Kandidaten. Wähle je Position genau einen Kandidaten so, dass die zehn Zeilen
zusammen am ehesten als ein neuer, zusammenhängender Zehnzeiler gelesen werden
können: eine kollektive Stimme, die keiner der Einzelnen geschrieben hat.

Bedingung: Zwei benachbarte Positionen dürfen nie vom selben Blatt stammen (gleiche
`blatt`-Nummer). Du darfst nichts umschreiben, nur auswählen.

Antworte ausschließlich mit einem JSON-Objekt, ohne weiteren Text:
{"auswahl": ["id für position 1", "id für position 2", …, "id für position 10"]}
