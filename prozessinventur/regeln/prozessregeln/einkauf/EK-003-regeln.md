---
regeldatei_fuer_prozess: EK-003
abteilung: Einkauf
prozessdefinition: "prozessinventur/prozessdefinitionen/einkauf/EK-003-einkaufsmenge-festlegen.md"
regel_status: vorlaeufig_angelegt
letzte_aktualisierung: 2026-06-14
---

# Prozessregeln EK-003 - Einkaufsmenge festlegen

## Hinweis
Diese Datei ist ein vorlaeufiger Regelarbeitsstand.
Die Detailregeln werden spaeter in der Regelphase fachlich validiert.
Fuer die Prozessdefinition reicht aktuell, Entscheidungsstellen, Regelkandidaten und offene Regelfragen sichtbar zu halten.

## Interviewstand
- Status: vorlaeufig aus Inventur abgeleitet
- Naechste beste Frage: Gibt es eine explizite Regel, wann Mengen auf mehrere Liefertermine aufgeteilt werden?
- Offene Muss-Fragen: genaue Terminaufteilungsregel, Umgang mit fehlender Preiszeile, Umgang mit fehlender oder falscher VPE/MOQ, Eskalationskriterien zum Einkaufsleiter

## Regeln
| Regel-ID | BPMN-Bezug | Bedingung / Ausloeser | Entscheidung / Logik | Datenbasis | Owner | Ergebnis im Prozess | Ausnahme / Fehlerfall | Beispiel | Status |
|---|---|---|---|---|---|---|---|---|---|
| REG-EK-003-001 | t2, gw1, t4 | Preiszeile enthaelt VPE | Einkaufsmenge muss zur Verpackungseinheit passen oder bewusst abweichen | Preiszeile je Beschaffungsalternative | Einkaeufer | VPE wird bei Mengenfestlegung beruecksichtigt | VPE fehlt oder ist falsch | offen | vorlaeufig |
| REG-EK-003-002 | t2, gw1, t4 | Preiszeile enthaelt MOQ | Mindestbestellmenge wird bei der Einkaufsmenge beruecksichtigt | Preiszeile je Beschaffungsalternative | Einkaeufer | MOQ-bedingte Uebermenge wird sichtbar | MOQ fehlt oder ist falsch | offen | vorlaeufig |
| REG-EK-003-003 | t3, gw1, t4 | Verbrauchshistorik ist fuer Position relevant | Historik und Erfahrungswissen koennen zu hoeherer oder niedrigerer Menge fuehren | Verbrauchshistorik, Erfahrungswissen | Einkaeufer | manuell begruendete Mengenentscheidung | Entscheidung ist nicht separat dokumentiert | offen | vorlaeufig |
| REG-EK-003-004 | gw1, t5 | vorgeschlagene Menge passt fachlich nicht | Einkaeufer passt Menge manuell an | Bestellvorschlag, Preiszeilen, Historik | Einkaeufer | angepasste Einkaufsmenge | Abweichung vom Vorschlag nicht separat dokumentiert | offen | vorlaeufig |
| REG-EK-003-005 | gw2, t6 | Menge soll auf mehrere Liefertermine verteilt werden | Aufteilung wird vorbereitet; genaue Regel noch offen | Bedarf, Lieferterminlogik, Erfahrungswissen | Einkaeufer | Menge ist fuer mehrere Liefertermine vorbereitet | Kriterium fuer Aufteilung noch unklar | offen | offen |
| REG-EK-003-006 | gw3, t7 | Einkaeufer ist unsicher oder erkennt Abweichung | Rueckfrage an Einkaufsleiter moeglich | Position, Stammdaten, Erfahrung | Einkaeufer / Einkaufsleiter | Entscheidung kann fortgesetzt werden | Eskalationskriterium noch offen | offen | offen |
| REG-EK-003-007 | ex1 | Preiszeile oder Mengenparameter fehlen | konkreter Klaerungsweg noch offen | Preiszeile, Lieferantenzeile | Einkaeufer | Mengenentscheidung bleibt offen oder wird mit Erfahrungswert getroffen | fehlende Daten koennen falsche Menge erzeugen | offen | offen |
