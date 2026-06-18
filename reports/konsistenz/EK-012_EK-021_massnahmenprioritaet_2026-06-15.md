# Konsistenzpruefung EK-012 / EK-021 - Massnahmenprioritaet bei Nicht-Machbarkeit

Datum: 2026-06-15

## Anlass
Nach der Klaerung in EK-021, dass bei nicht moeglicher Terminvorziehung kein neuer Termin entsteht, musste die Massnahmenprioritaet im Fehlteilemanagement EK-012 dokumentiert werden.

## Gepruefte Dateien
- `prozessinventur/prozessdefinitionen/einkauf/EK-012-fehlteileliste-erstellen-und-fehlteile-meeting-durchfuehren.md`
- `prozessinventur/regeln/prozessregeln/einkauf/EK-012-regeln.md`
- `prozessinventur/abteilungen/einkauf/prozesse/EK-012-fehlteileliste-fehlteile-meeting.md`
- `prozessinventur/prozessdefinitionen/einkauf/EK-021-liefertermin-vorziehen.md`
- `prozessinventur/regeln/prozessregeln/einkauf/EK-021-regeln.md`
- `prozessinventur/abteilungen/einkauf/prozesse/EK-021-liefertermin-vorziehen.md`

## Ergebnis
Die Massnahmenprioritaet ist geklaert:
- Material beschaffen, wo immer moeglich.
- Erst wenn Materialbeschaffung nicht moeglich ist, werden Termine verschoben.
- Bei Fertigung wird zuerst Produktion bzw. der Fertigungsauftrag verschoben; daraus folgen Vertrieb oder Projektierung.
- Bei Handelsware wird direkt der Verkaufsauftrag verschoben.

## Geaendert
- REG-EK-012-003 um die Massnahmenprioritaet ergaenzt.
- EK-012-Prozessdefinition und Inventurquelle entsprechend aktualisiert.
- EK-021-Rueckverweis auf EK-012 aktualisiert.
- Regelindex fuer EK-012 und EK-021 synchronisiert.

## Nicht geaendert
- Keine neue BPMN-Zeichnung erzeugt. Das sichtbare EK-012-Gateway `Welche Massnahme ist erforderlich?` bleibt fachlich passend; die Prioritaet ist als Entscheidungsregel hinter dem Gateway dokumentiert.

## Offene Detailfrage
- Nach welchen Detailkriterien gilt Materialbeschaffung als nicht moeglich?

## Bewertung
Die Prioritaet ist fuer Prozessverstaendnis und BPMN-Gateway ausreichend dokumentiert. Detailkriterien gehoeren spaeter in die Regeldatenbank.
