---
regeldatei_fuer_prozess: EK-015
abteilung: Einkauf
prozessdefinition: "prozessinventur/prozessdefinitionen/einkauf/EK-015-angebotspreise-erfassen.md"
regel_status: ausreichend_fuer_bpmn_gate
letzte_aktualisierung: 2026-06-16
---

# Prozessregeln EK-015 - Angebotspreise erfassen

## Hinweis
Diese Datei enthaelt die fuer das BPMN-Mindestniveau notwendigen Regeln zu den sichtbaren Entscheidungen.
Detailregeln koennen spaeter in der Regeldatenbank ergaenzt werden.

## Interviewstand
- Status: ausreichend fuer BPMN-Gate
- Naechste beste Frage: EK-015 gegen BPMN- und Regel-Gate pruefen.
- Offene Muss-Fragen: keine fuer BPMN-Mindestniveau

## Regeln
| Regel-ID | BPMN-Bezug | Bedingung / Ausloeser | Entscheidung / Logik | Datenbasis | Owner | Ergebnis im Prozess | Ausnahme / Fehlerfall | Beispiel | Status |
|---|---|---|---|---|---|---|---|---|---|
| REG-EK-015-001 | start/t1 | Angebotsantwort des Lieferanten geht ein | Angebote kommen im Regelfall per Mail herein; Ausnahme sind telefonische Anfragen | E-Mail, PDF-Angebot, Mail ohne Excel, Telefonat, Anfrage | Angebotsbearbeitung Einkauf | Angebotsinformation liegt zur Erfassung vor | bei telefonischer Anfrage wird der Preis in die Preisdatenbank eingetragen | offen | bestaetigt |
| REG-EK-015-002 | t2/gw1 | Angebotsinformation liegt vor | Ruecklaufart wird unterschieden: Excel-Datei per Mail, PDF-Angebot oder Mail ohne Excel, oder telefonische Preisangabe. Nur Excel-Dateien sind importfaehig; PDF-Angebote und Mails ohne Excel gehen in die manuelle Erfassung | Angebots-Mail, PDF-Angebot, Mail ohne Excel, Anfragedaten, telefonische Preisangabe | Angebotsbearbeitung Einkauf | passender Erfassungspfad wird gewaehlt | keine separate Telefonnotiz bestaetigt | offen | bestaetigt |
| REG-EK-015-003 | t3 | Excel-Datei kommt per Mail herein | Datei wird fuer den Import bereitgestellt | E-Mail-Ordner, Excel-Datei, Importordner | Angebotsbearbeitung Einkauf | Datei liegt im Importordner | Mail kann an falsche Adresse gehen und wird weitergeleitet | offen | bestaetigt |
| REG-EK-015-004 | t4/gw3/gw4/t9/t10/t4_retry | Importdatei liegt vor | Import-Routine schreibt Angebotsdaten in die Navision-Preisdatenbank und schliesst die Anfrage; bei Importfehlern versucht zuerst der Einkauf bzw. die Angebotsbearbeitung das Problem zu loesen; wenn das nicht klappt, uebernimmt der ERP-Verantwortliche. Nach geklaertem Fehler wird der Import fortgesetzt | Excel-Datei, Importordner, Navision, Fehlermeldung | Import-Routine / Einkauf / ERP-Verantwortlicher | Preisdatenbank aktualisiert, Anfrage geschlossen oder Importfehler technisch geklaert | wenn Einkauf den Fehler nicht loesen kann, Eskalation an ERP-Verantwortlichen | offen | bestaetigt |
| REG-EK-015-005 | t5 | Angebot liegt als PDF-Angebot, Mail ohne importfaehige Excel-Datei oder telefonische Preisangabe vor | Angebotsdaten bzw. telefonischer Preis werden manuell in die Preisdatenbank eingetragen | PDF-Angebot, Mail ohne Excel, telefonische Preisangabe, Navision | Angebotsbearbeitung Einkauf | Preisdatenbank aktualisiert | Uebertragungsfehler moeglich | offen | bestaetigt |
| REG-EK-015-006 | gw2/t6 | Angebot enthaelt Zusatzbedingungen oder besondere Hinweise | Es gibt keine festgelegten Kriterien. Die Person, die Angebote eintraegt, entscheidet nach Einschaetzung, ob die Zusatzbedingung an den verantwortlichen Einkaeufer weitergeleitet wird. Die Preisdatenbank wird trotzdem gepflegt | Angebots-Mail, Angebotsinformation, fachliche Einschaetzung der Angebotsbearbeitung | Angebotsbearbeitung Einkauf | Einkaeufer ist bei Bedarf informiert; sonst keine Weiterleitung | keine feste Regel; Ermessensentscheidung | offen | bestaetigt |
| REG-EK-015-007 | t4/t4_retry/t7/end_import/end_retry/end_manual | Erfassung ist abgeschlossen | Beim Import wird die Anfrage geschlossen; bei manueller Erfassung schliesst die Angebotsbearbeitung die Anfrage. Mit geschlossener Anfrage ist die Angebotspreis-Erfassung fachlich abgeschlossen | Anfrage, Angebotsstatus, Navision | Import-Routine / Angebotsbearbeitung Einkauf | Prozess endet mit geschlossener Anfrage | keine | offen | bestaetigt |
| REG-EK-015-008 | t8/ex3 | Alte Anfrage bleibt offen | Alte Anfragen werden regelmaessig durch die Angebotsbearbeitung geschlossen | offene Anfragen, Angebotsstatus, Navision | Angebotsbearbeitung Einkauf | alte Anfrage ist geschlossen | genauer Rhythmus ist noch Detailfrage | offen | bestaetigt |
