# Konsistenzpruefung EK-025 / EK-006 - Zusatzbestellung und Reservierung

Datum: 2026-06-15

## Anlass
Nach der Klaerung der Massnahmenlogik aus EK-010/EK-012 musste geprueft werden, ob die Massnahme `Zusatzbestellung der eventuellen Fehlmenge` konsistent zu EK-025 `Bestellmenge erhoehen`, EK-006 `Bestellung erzeugen und ausloesen` und zur Reservierungslogik dokumentiert ist.

## Gepruefte Dateien
- `prozessinventur/abteilungen/einkauf/prozesse/EK-025-mengenerhöhung-beauftragen.md`
- `prozessinventur/prozessdefinitionen/einkauf/EK-025-bestellmenge-erhoehen.md`
- `prozessinventur/regeln/prozessregeln/einkauf/EK-025-regeln.md`
- `prozessinventur/prozessdefinitionen/einkauf/EK-006-bestellung-erzeugen-und-ausloesen.md`
- `prozessinventur/prozessdefinitionen/einkauf/EK-010-lieferanmahnungen-versenden.md`
- `prozessinventur/prozessdefinitionen/einkauf/EK-012-fehlteileliste-erstellen-und-fehlteile-meeting-durchfuehren.md`

## Ergebnis
Kein fachlicher Widerspruch zwischen EK-025, EK-006 und der EK-010/EK-012-Massnahmenlogik.

Die notwendige Abgrenzung ist:
- Bei Mehrbedarf wird in der Regel eine weitere Bestellung angelegt.
- Eine echte Erhoehung einer bestehenden Bestellung ist Ausnahme / Einzelfall.
- EK-006 bleibt der Folgeprozess fuer die Bestellausloesung.
- Zusatzbestellung oder weitere Bestellung kann durch MW-003/MW-004 wieder reserviert werden.
- Manuelle Reservierungskorrektur ist kein EK-025-Schritt, sondern MW-002.

## Geaendert
- EK-025-Inventurquelle um Zusatzbestellung und Reservierungswirkung ergaenzt.
- EK-025-Prozessdefinition aus Platzhalter auf geschaerften Inventurstand gehoben.
- EK-025-Regeldatei um REG-EK-025-001 bis REG-EK-025-005 ergaenzt.

## Nicht geaendert
- EK-006 bleibt unveraendert, weil der Folgeprozess fuer weitere Bestellung bereits ausreichend beschrieben ist.
- Keine BPMN-Zeichnung fuer EK-025 erzeugt, weil Start, Ende, Detailentscheidungen und Ausnahmen noch nicht ausreichend modelliert sind.

## Offene Punkte
- Eindeutiger fachlicher Startpunkt und Endzustand von EK-025.
- Entscheidungskriterien, wann bestehende Bestellung wirklich erhoeht wird.
- Preisstaffeln, Lieferterminwirkung und Lieferantenreaktion bei echter Mengenerhoehung.

## Bewertung
EK-025 ist konsistent zur Zusatzbestellung aus dem Fehlteilemanagement, aber noch nicht BPMN-bereit.
