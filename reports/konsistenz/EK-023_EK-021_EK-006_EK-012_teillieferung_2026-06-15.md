# Konsistenzpruefung EK-023 / EK-021 / EK-006 / EK-012 - Teillieferung vorab abrufen

Datum: 2026-06-15

## Anlass
Nach der Klaerung der Massnahmenlogik aus EK-010/EK-012 musste EK-023 `Teillieferung vorab abrufen` gegen Lieferterminvorziehung, separate Vorabbestellung und Rueckmeldung ins Fehlteilemanagement abgegrenzt werden.

## Gepruefte Dateien
- `prozessinventur/abteilungen/einkauf/prozesse/EK-023-teillieferung-abrufen.md`
- `prozessinventur/prozessdefinitionen/einkauf/EK-023-teillieferung-vorab-abrufen.md`
- `prozessinventur/regeln/prozessregeln/einkauf/EK-023-regeln.md`
- `prozessinventur/abteilungen/einkauf/prozesse/EK-021-liefertermin-vorziehen.md`
- `prozessinventur/prozessdefinitionen/einkauf/EK-006-bestellung-erzeugen-und-ausloesen.md`
- `prozessinventur/prozessdefinitionen/einkauf/EK-012-fehlteileliste-erstellen-und-fehlteile-meeting-durchfuehren.md`

## Ergebnis
Kein fachlicher Widerspruch gefunden.

Die notwendige Abgrenzung ist:
- Vollstaendige Terminvorziehung der Gesamtmenge gehoert zu EK-021.
- EK-023 greift, wenn nur eine Teilmenge frueher verfuegbar gemacht werden kann oder eine kleine Vorabmenge benoetigt wird.
- Wenn nur eine Teilmenge frueher lieferbar ist, wird Bestellung / Bestellzeile gesplittet bzw. ein Teiltermin gepflegt.
- Wenn eine kleine Fehlmenge separat vorab beschafft wird, ist EK-006 der Folgeprozess fuer die Bestellausloesung.
- Wenn weder Vorziehung noch Teilmenge moeglich ist, geht die Rueckmeldung an EK-012.

## Geaendert
- EK-023-Inventurquelle um Abgrenzung zu EK-021, EK-006 und EK-012 ergaenzt.
- EK-023-Prozessdefinition aus Platzhalter auf geschaerften Inventurstand gehoben.
- EK-023-Regeldatei um REG-EK-023-001 bis REG-EK-023-006 ergaenzt.
- Regelindex fuer EK-023, EK-024 und EK-025 auf `abgrenzung_dokumentiert` aktualisiert.

## Nicht geaendert
- Keine BPMN-Zeichnung fuer EK-023 erzeugt, weil Start, Ende, Kosten-/Freigabelogik, genaue AB-Pflege und Ausnahmen noch nicht ausreichend modelliert sind.
- EK-006 bleibt unveraendert, weil der Prozess bereits als Bestellausloesung fuer separate Bestellung geeignet ist.

## Offene Punkte
- Eindeutiger fachlicher Startpunkt und Endzustand von EK-023.
- Kosten-/Freigabelogik fuer Teillieferung, Split oder separate Vorabbestellung.
- Entscheidungskriterium Split versus separate Vorabbestellung.
- Nachverfolgung der geaenderten oder neuen AB.

## Bewertung
EK-023 ist fachlich konsistent zur Fehlteile- und Bestelllogik, aber noch nicht BPMN-bereit.
