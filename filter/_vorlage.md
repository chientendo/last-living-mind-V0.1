# Name des Gegners

Vorlage für eine Filter-Figur. Datei kopieren, als `filter/<kurzname>.md` speichern
(kleingeschrieben, ohne Umlaute) und in `parcours.md` eintragen. Text vor dem ersten
`##` ist Notiz und wird nicht gelesen.

## Karte

kuerzel: X
rolle: was die Figur prüft, ein paar Wörter
mechanik: urteil
spielbar: ja

<!--
mechanik:
  urteil       ein Modellaufruf entscheidet über die Fassung
  rueckfragen  das Modell stellt `fragen: 3` Rückfragen, danach ein Urteil
  vorgaenger   das hängende Blatt spricht, Besucher*in antwortet, danach ein Urteil
  saal         Countdown `dauer: 8` Sekunden; Mikrofonpegel über `schwelle: 0.12`
               oder der Einspruch-Knopf lässt durchfallen; kein Modell
  immer        besteht immer, kein Modell
spielbar: nein  →  zusätzlich `grund: …`; die Seite weist die Figur dann ab
kontext: aussage  →  nur bei mechanik urteil: das Modell sieht nur die neue Fassung,
               nicht das hängende Blatt (kleine Modelle urteilen sonst über das
               Verhältnis beider statt über die Aussage). Standard: voll
-->

## Beschreibung

Zwei, drei Sätze für die gedruckte Karte.

## Angriff

Der Satz, mit dem die Figur angreift. Er wird als Streifen gedruckt und vorgelesen.

## Prompt

Systemprompt für das Modell, in der Du-Form an die Figur gerichtet. Die Grundregel aus
`parcours.md` und das Antwortformat (JSON) ergänzt die Seite selbst.

## Urteil

- bestanden: wann die Fassung durchkommt
- anpassen: wann die Fassung geändert werden muss (die Forderung wird gedruckt)
- gescheitert: wann der Parcours von vorn beginnt

## Schwäche

Die offengelegte Schwäche der Figur. Sie steht auf der Karte.

## Stimme

name: Anna
tempo: 1
hoehe: 1
