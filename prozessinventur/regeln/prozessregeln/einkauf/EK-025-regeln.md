---
regeldatei_fuer_prozess: EK-025
abteilung: Einkauf
prozessdefinition: "prozessinventur/prozessdefinitionen/einkauf/EK-025-bestellmenge-erhoehen.md"
regel_status: abgrenzung_dokumentiert
letzte_aktualisierung: 2026-06-15
---

# Prozessregeln EK-025 - Bestellmenge erhoehen

## Hinweis
Diese Datei ist als Startpunkt fuer das spaetere Regelinterview angelegt.
Die Abgrenzung zur Zusatzbestellung aus EK-010/EK-012 ist dokumentiert:
Standard ist eine weitere Bestellung fuer den Mehrbedarf; echte Erhoehung einer bestehenden Bestellung ist Ausnahme.
Regeldetails zu Preisstaffeln, Lieferterminwirkung und Lieferantenreaktion muessen spaeter bestaetigt werden.

## Interviewstand
- Status: Abgrenzung dokumentiert, Detailregeln offen
- Naechste beste Frage: Wann wird eine bestehende Bestellung tatsaechlich erhoeht statt eine weitere Bestellung anzulegen?
- Geklaert: Nach Neubestellung oder Zusatzbestellung kann der Reservierungslauf die zusaetzliche Versorgung wieder reservieren.
- Geklaert: Zusaetzliche Materialbestellungen bzw. Zusatzbestellungen werden vom Einkaufsleiter durchgefuehrt.
- Offene Muss-Fragen: genaue Entscheidungskriterien fuer echte Mengenerhoehung, Preisstaffeln, Lieferterminwirkung, Lieferantenreaktion, BPMN-Bezug

## Regeln
| Regel-ID | BPMN-Bezug | Bedingung / Ausloeser | Entscheidung / Logik | Datenbasis | Owner | Ergebnis im Prozess | Ausnahme / Fehlerfall | Beispiel | Status |
|---|---|---|---|---|---|---|---|---|---|
| REG-EK-025-001 | t1 Mehrbedarf oder Fehlmenge pruefen | Nachtraeglicher Mehrbedarf oder Fehlmenge wird sichtbar | Einkaufsleiter prueft, ob Zusatzbeschaffung erforderlich ist | Mehrbedarf, Fehlteilelage, bestehende Bestellung, Bedarfstraegerinfo | Einkaufsleiter | Entscheidungsvorbereitung | Mehrbedarf unklar oder Bedarf nicht mehr aktuell | Thomas 2026-06-15 | in Arbeit |
| REG-EK-025-002 | gw2 Weitere Bestellung oder bestehende Bestellung erhoehen? | Zusatzbeschaffung ist erforderlich | Standard ist weitere Bestellung; echte Erhoehung bestehender Bestellung ist Ausnahme / Einzelfall | bestehende Bestellung, Lieferant, Termin, Preisstaffel, Menge | Einkaufsleiter | Folgeweg festgelegt | Preis- oder Terminwirkung unklar | Thomas 2026-06-15 | abgrenzung dokumentiert |
| REG-EK-025-003 | t3 Weitere Bestellung ueber EK-006 anstossen | Standardweg weitere Bestellung ist entschieden | EK-006 wird als Bestellausloesung genutzt; zusaetzliche Materialbestellung wird vom Einkaufsleiter durchgefuehrt bzw. angestossen | Mehrbedarf / Fehlmenge, Lieferant, Menge, Termin | Einkaufsleiter | weitere Bestellung angestossen | Lieferant kann Zusatzmenge nicht liefern | Thomas 2026-06-15 | in Arbeit |
| REG-EK-025-004 | t4 Bestehende Bestellung ausnahmsweise erhoehen | Einzelfall Mengenerhoehung ist sinnvoll | bestehende Bestellung wird durch den Einkaufsleiter in der Menge geaendert und mit Lieferant geklaert | bestehende Bestellung, Artikel, Menge, Liefertermin, Lieferant | Einkaufsleiter | geaenderte Bestellmenge | Lieferant bestaetigt Aenderung nicht oder Preis aendert sich | Thomas 2026-06-15 | offen |
| REG-EK-025-005 | t5 Reservierungswirkung beruecksichtigen | Weitere Bestellung oder Zusatzbestellung ist angelegt | Reservierungslauf kann auf Basis der zusaetzlichen Versorgung reservieren | Bestellung, Zusatzmenge, Reservierungslauf MW-003/MW-004 | Materialwirtschaft / System | Reservierung der Zusatzmenge wird moeglich | Reservierung passt fachlich nicht: manuelle Korrektur MW-002 | offen | abgrenzung dokumentiert |
