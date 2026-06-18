# Konsistenzbericht EK-012 / EK-021 - Rollen Fehlteileliste, Terminvorziehung und Fehlteilemeeting

Datum: 2026-06-15

## Anlass
Thomas hat die Rollenabgrenzung fuer Fehlteileliste, Terminvorziehung und Fehlteilemeeting konkretisiert.

## Geklaerte Fachlogik
- Fehlteileliste erzeugen ist ein operativer Prozessschritt der Einkaeuferin.
- Termine vorziehen ist ebenfalls ein operativer Prozess der Einkaeuferin und wird in EK-021 dokumentiert.
- Das Fehlteilemeeting wird vom Einkaufsleiter zusammen mit Fertigungsleiter, Leiter Projektierung und Geschaeftsfuehrer durchgefuehrt.
- Die Massnahmenprioritaet bleibt unveraendert: Material beschaffen, wo immer moeglich; erst wenn das nicht moeglich ist, werden Termine verschoben.

## Gepruefte und aktualisierte Dateien
- `prozessinventur/abteilungen/einkauf/prozesse/EK-012-fehlteileliste-fehlteile-meeting.md`
- `prozessinventur/prozessdefinitionen/einkauf/EK-012-fehlteileliste-erstellen-und-fehlteile-meeting-durchfuehren.md`
- `prozessinventur/regeln/prozessregeln/einkauf/EK-012-regeln.md`
- `prozessinventur/abteilungen/einkauf/prozesse/EK-021-liefertermin-vorziehen.md`
- `prozessinventur/prozessdefinitionen/einkauf/EK-021-liefertermin-vorziehen.md`
- `prozessinventur/regeln/prozessregeln/einkauf/EK-021-regeln.md`

## BPMN-Auswirkung
Die vorhandene EK-012-Zeichnung wurde vor dieser Rollenabgrenzung erstellt. Sie ist optisch historisch geprueft, aber fachlich fuer eine erneute Freigabe zu aktualisieren, weil die Lanes nicht mehr exakt passen.

Erforderliche neue EK-012-Lanes:
- `Einkaeuferin`
- `Fehlteilemeeting Leitungskreis`
- `Einkaeuferin / Einkauf`
- `Materialwirtschaft / System`
- `Produktion / Projektleitung`

## Ergebnis
Kein Widerspruch zwischen EK-012 und EK-021 nach der Aktualisierung. Die Rollenlogik ist konsistent dokumentiert. Naechster sinnvoller Schritt ist eine neue EK-012-Zeichnung mit aktualisierten Lanes und anschliessender Optikpruefung.
