# Konsistenzpruefung EK-021 / EK-023 / EK-012 - Liefertermin vorziehen

Datum: 2026-06-15

## Anlass
Nach der Schaerfung von EK-023 musste EK-021 `Liefertermin vorziehen` als direkte Vorstufe abgegrenzt werden: Gesamtmenge vorziehen, Teilmenge vorziehen oder Rueckmeldung an Fehlteilemanagement.

## Gepruefte Dateien
- `prozessinventur/abteilungen/einkauf/prozesse/EK-021-liefertermin-vorziehen.md`
- `prozessinventur/prozessdefinitionen/einkauf/EK-021-liefertermin-vorziehen.md`
- `prozessinventur/regeln/prozessregeln/einkauf/EK-021-regeln.md`
- `prozessinventur/prozessdefinitionen/einkauf/EK-023-teillieferung-vorab-abrufen.md`
- `prozessinventur/prozessdefinitionen/einkauf/EK-012-fehlteileliste-erstellen-und-fehlteile-meeting-durchfuehren.md`

## Ergebnis
Kein fachlicher Widerspruch gefunden.

Die notwendige Abgrenzung ist:
- EK-021 betrifft die vollstaendige Vorziehung der Gesamtmenge.
- Wenn nur eine Teilmenge frueher moeglich ist, geht der Pfad zu EK-023.
- Wenn keine Vorziehung moeglich ist, wird EK-012 Fehlteilemanagement aktualisiert.
- Wenn keine Vorziehung moeglich ist, gibt es keinen neuen Termin; EK-012 muss Massnahmen ergreifen.
- Bei muendlicher Zusage wird keine AB aktiv angefordert; andere AB-Faelle werden ggf. ueber EK-008 nachgehalten.
- Die Bestellung wird nur erneut versendet, wenn der Lieferant es verlangt.
- Der zugesagte neue Termin wird in die Bestellung eingetragen.

## Geaendert
- EK-021-Inventurquelle neu in sauberer ASCII-Kodierung geschrieben und fachlich aktualisiert.
- EK-021-Prozessdefinition aus Platzhalter auf geschaerften Inventurstand gehoben.
- EK-021-Regeldatei um REG-EK-021-001 bis REG-EK-021-006 ergaenzt.
- REG-EK-021-004 geschaerft: Der neue Termin in der Bestellung ist die Dokumentation der Terminvorziehung.
- REG-EK-021-005 geschaerft: Bei muendlicher Zusage wird keine AB aktiv angefordert; andere AB-Faelle werden ggf. ueber EK-008 nachgehalten.
- REG-EK-021-006 geschaerft: Bei Nicht-Machbarkeit gibt es keinen neuen Termin und EK-012 muss Massnahmen ergreifen.
- Regelindex fuer EK-021 auf `abgrenzung_dokumentiert` aktualisiert.

## Nicht geaendert
- Keine BPMN-Zeichnung fuer EK-021 erzeugt, weil konkrete Massnahmenpriorisierung im Fehlteilemanagement und Fallback-Endzustaende noch nicht ausreichend modelliert sind.

## Offene Punkte
- Welche Massnahme wird im Fehlteilemanagement bei Nicht-Machbarkeit priorisiert?

## Bewertung
EK-021 ist fachlich konsistent zu EK-023 und EK-012, aber noch nicht BPMN-bereit.
