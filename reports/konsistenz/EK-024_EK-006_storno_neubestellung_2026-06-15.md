# Konsistenzpruefung EK-024 / EK-006 - Storno, Neubestellung und Reservierungsposten

Datum: 2026-06-15

## Anlass
Nach der Klaerung der Massnahmenlogik aus EK-010/EK-012 musste geprueft werden, ob `Bestellposition stornieren` (EK-024) sauber von der Reservierungspostenlogik getrennt ist und wie der Folgeprozess `Bestellung erzeugen und ausloesen` (EK-006) eingebunden bleibt.

## Gepruefte Dateien
- `prozessinventur/abteilungen/einkauf/prozesse/EK-024-bestellposition-stornieren.md`
- `prozessinventur/prozessdefinitionen/einkauf/EK-024-bestellposition-stornieren.md`
- `prozessinventur/regeln/prozessregeln/einkauf/EK-024-regeln.md`
- `prozessinventur/prozessdefinitionen/einkauf/EK-006-bestellung-erzeugen-und-ausloesen.md`

## Ergebnis
Kein fachlicher Widerspruch zwischen EK-024 und EK-006.

Die notwendige Abgrenzung ist:
- EK-024 storniert eine Bestellposition in Navision.
- EK-024 storniert keinen Reservierungsposten.
- Wenn eine FA-/VA-Verschiebung wegen vorhandener Reservierungsposten blockiert wird, gehoert der Storno des Reservierungspostens zu EK-012/MW-002/MW-004.
- Wenn nach Storno einer Bestellposition weiterhin Bedarf besteht, kann EK-006 als Folgeprozess fuer Neubestellung bei anderem Lieferanten starten.

## Geaendert
- EK-024-Inventurquelle um die Abgrenzung `Bestellposition` versus `Reservierungsposten` ergaenzt.
- EK-024-Regeldatei von Platzhalter auf dokumentierte Abgrenzungsregeln REG-EK-024-001 bis REG-EK-024-005 gehoben.
- EK-024-Prozessdefinition bleibt bewusst nicht BPMN-bereit, weil Start, Ende, Detailentscheidungen und Ausnahmen noch vertieft werden muessen.

## Nicht geaendert
- EK-006 bleibt unveraendert. Der Prozess ist als Folgeprozess fuer Neubestellung ausreichend beschrieben.
- Keine neue BPMN-Zeichnung fuer EK-024 erzeugt, weil das BPMN-Gate nicht bestanden ist.

## Offene Punkte
- Stornobedingungen und Stornokosten mit Lieferanten klaeren.
- Reaktion bei nicht akzeptiertem Storno vertiefen.
- Eindeutigen fachlichen Startpunkt und Endzustand fuer EK-024 festlegen.

## Bewertung
EK-024 ist fuer die Inventur schaerfer und konsistenter, aber noch kein zeichnungsreifer BPMN-Prozess.
