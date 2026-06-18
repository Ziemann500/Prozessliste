---
regeldatei_fuer_prozess: EK-005
abteilung: Einkauf
prozessdefinition: "prozessinventur/prozessdefinitionen/einkauf/EK-005-angebote-auswerten-und-lieferant-auswaehlen.md"
regel_status: ausreichend_fuer_bpmn_gate
letzte_aktualisierung: 2026-06-15
---

# Prozessregeln EK-005 - Angebote auswerten und Lieferant auswaehlen

## Hinweis
Diese Regeldatei enthaelt das Mindestniveau fuer BPMN-Entscheidungen.
Die detaillierte Regeldatenbank wird erst nach Erstellung aller vorgesehenen Zeichnungen ausgearbeitet.

## Interviewstand
- Status: nach fachlicher Klaerung "Menge in Anfrage" aktualisiert und fuer BPMN-Mindestniveau ausreichend
- Naechste beste Frage: Nach welchen Kriterien entscheidet der Einkaeufer, ob auf fehlende Angebote gewartet oder angemahnt wird?
- Offene Muss-Fragen: keine fuer BPMN-Mindestniveau; Kriterien Warten vs. Anmahnen sind fuer die spaetere Regeldatenbank offen

## Regeln
| Regel-ID | BPMN-Bezug | Bedingung / Ausloeser | Entscheidung / Logik | Datenbasis | Owner | Ergebnis im Prozess | Ausnahme / Fehlerfall | Beispiel | Status |
|---|---|---|---|---|---|---|---|---|---|
| REG-EK-005-001 | t0, t1, gw1 | Angebotsauswertung startet im Bestellvorschlag | Das Feld "Menge in Anfrage" zeigt offene Anfragemengen; per Drilldown sieht der Einkaeufer alle offenen Anfragen und erkennt, fuer welche Lieferanten Angebote fehlen | Bestellvorschlag, Feld "Menge in Anfrage", Drilldown offene Anfragen, Lieferantenbezug | Einkaeufer | Fehlende Angebote je Lieferant sind sichtbar oder es liegen ausreichend Angebote vor | Drilldown zeigt relevante fehlende Angebote | Thomas 2026-06-15: Einkaeufer schaut im Drilldown, fuer welche Lieferanten Angebote fehlen | bestaetigt |
| REG-EK-005-002 | t1b, t2 | Angebote sind auswertbar bzw. es muss nicht auf weitere Angebote gewartet werden | Systemvorschlag ist bester Preis mit rechtzeitiger Lieferzeit und dient als erste Auswahlgrundlage | Preis, Lieferzeit, VPE, MOQ, Staffelpreise, Preisdatenbank | System / Einkaeufer | Systemvorschlag wird gesichtet | Systemvorschlag kann fachlich uebersteuert werden | offen | vorlaeufig |
| REG-EK-005-003 | gw2, t3 | Angebotsvergleich zeigt auffaelligen Preis | Deutlich teure Preise koennen auffallen und ggf. Nachverhandlung ausloesen; Detailschwellen gehoeren spaeter in die Regeldatenbank | Angebotsvergleich, Erwartung, Historie, Lieferzeit | Einkaeufer | Preis wird als auffaellig oder unauffaellig bewertet | Fehlerhafte Preise zugunsten Boening oder zulasten Boening koennen unentdeckt bleiben | offen | vorlaeufig |
| REG-EK-005-004 | gw3, t4 | Preis ist auffaellig teuer oder Kondition ist unguenstig | Einkaeufer entscheidet, ob schriftlich oder muendlich nachverhandelt wird | Preis, Lieferzeit, Lieferant, Dringlichkeit | Einkaeufer | Nachverhandlung wird gefuehrt oder uebersprungen | muendliche Nachverhandlung wird nicht separat dokumentiert | offen | vorlaeufig |
| REG-EK-005-005 | t5 | Nachverhandlung fuehrt zu Ergebnis | Die Person, die nachverhandelt, traegt das Ergebnis in die Preisdatenbank ein; in der Regel der verantwortliche Einkaeufer | Nachverhandlungsergebnis, Preisdatenbank | Einkaeufer | Preisdatenbank ist aktualisiert | muendliches Ergebnis ohne separate Dokumentation | offen | vorlaeufig |
| REG-EK-005-006 | gw4, t6 | Lieferantenentscheidung wird getroffen | Einkaeufer kann Systemvorschlag akzeptieren oder manuell abweichen; Abweichungen vom Systemvorschlag werden nicht separat dokumentiert | Systemvorschlag, Angebotsdaten, Erfahrung, Lieferrisiko, Dringlichkeit | Einkaeufer | Lieferant ist festgelegt | Abweichung bleibt nur indirekt ueber Bestellung sichtbar | offen | vorlaeufig |
| REG-EK-005-007 | gw5, t7 | Menge soll nicht vollstaendig bei einem Lieferanten bestellt werden | Einkaeufer kann Menge auf mehrere Lieferanten aufteilen; bei Splittung entstehen zwei Bestellungen in EK-006 | Menge, Lieferzeit, Preis, Dringlichkeit | Einkaeufer | Teilmengen je Lieferant sind festgelegt | Splitentscheidung wird ueber separate Bestellungen umgesetzt | offen | vorlaeufig |
| REG-EK-005-008 | ex3, ex4 | Preis ist fehlerhaft | Es gibt keine systematische Plausibilisierung importierter Preise; Fehler zugunsten Lieferant koennen unentdeckt bleiben, Fehler zulasten Lieferant meldet vermutlich der Lieferant | Preisdatenbank, Angebotspreis | Einkaeufer / Lieferant | Risiko ist bekannt, aber kein eigener Prozesspfad | Preisfehler wird nicht erkannt | offen | vorlaeufig |
| REG-EK-005-009 | gw1b, ex1 | Drilldown zeigt fehlende Angebote relevanter Lieferanten | Einkaeufer entscheidet, ob auf fehlende Angebote gewartet wird oder ob EK-011 Angebots-Anmahnung erforderlich ist; Detailkriterien werden spaeter in der Regeldatenbank ausgearbeitet | Drilldown offene Anfragen, Lieferant, Dringlichkeit, erwarteter Nutzen des fehlenden Angebots | Einkaeufer | Angebot bleibt offen oder Anmahnung wird erforderlich | Kriterien noch nicht detailliert dokumentiert | Thomas 2026-06-15: Einkaeufer entscheidet, ob er warten muss oder nicht bzw. angemahnt werden muss | vorlaeufig |

## Regelinterview-Fragen fuer spaeter
- Ab welcher Abweichung gilt ein Preis als deutlich teuer?
- Welche Rolle spielen Lieferantentreue, Qualitaetserfahrung und Lieferrisiko konkret?
- Wann wird trotz teurerem Preis wegen Lieferzeit entschieden?
- Wann wird gesplittet und wann nicht?
- Wie sollen Abweichungen vom Systemvorschlag spaeter in der Regeldatenbank bewertet werden?
- Nach welchen Kriterien muss auf fehlende Angebote im Drilldown gewartet werden?
- Wann reicht der vorhandene Angebotsstand trotz fehlender Lieferantenangebote aus?
- Wann wird aus dem Drilldown heraus EK-011 Angebots-Anmahnung ausgelöst?
