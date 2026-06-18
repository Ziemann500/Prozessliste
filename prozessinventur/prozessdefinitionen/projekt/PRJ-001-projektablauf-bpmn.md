---
id: PRJ-001
abteilung: Projekt
prozessname: "Projektablauf Prozessinventur bis BPMN-Zeichnung"
inventur_status: beschrieben
definition_status: fachlich_geprueft
regel_status: ausreichend_fuer_bpmn_gate
bpmn_status: layout_xml_95_toolimport_bestanden
letzte_aktualisierung: 2026-06-14
---

# Projektablauf Prozessinventur bis BPMN-Zeichnung

## Kurzdefinition
- Zweck: Sichtbar machen, wie dieses Projekt von der Prozessinventur bis zur geprueften BPMN-Zeichnung arbeitet.
- Startpunkt / Start-Event: Ein Prozess oder Projektablauf soll dokumentiert werden.
- Endpunkt(e) / End-Event(s): Gepruefte BPMN-Artefakte liegen vor; externer Toolimport oder XSD-Pruefung ist als Restpunkt dokumentiert.
- Ergebnis / fachlicher Output: Prozessdefinition, Regelstand, Modell-XML, Layout-XML, Optikbericht, PDF/SVG und dokumentierter Restpunkt.
- In Scope: Inventur, Prozessdefinition, Regelklaerung, Prozess- und Regel-Gate, BPMN-Modell-XML, Layout-XML, Optikpruefung und PDF-Erzeugung.
- Out of Scope: ERP-Auswahl, fachliche Sollprozessentscheidung und offizielle Toolzertifizierung.

## BPMN-Abgrenzung
- Prozessgrenze Start: Dokumentations- oder Modellierungsbedarf ist vorhanden.
- Prozessgrenze Ende: BPMN-Artefakte sind erzeugt, validiert und die Restpruefung ist dokumentiert.
- Vorprozess(e): Prozessinventur oder fachlicher Klaerungsbedarf.
- Folgeprozess(e): Externer BPMN-Werkzeugimport, XSD-Pruefung oder fachliche Nutzung im Workshop.
- Externe Pools / Partner: keine.
- Nachrichtenfluesse: keine.

## Rollen und Lanes
| Lane/Rolle | Verantwortung im Prozess | Owner? | Bemerkung |
|---|---|---|---|
| Thomas / Fachbereich | Liefert Prozesswissen, bestaetigt fachliche Klaerungen | ja | Fachlicher Owner |
| Codex / Projektlogik | Dokumentiert, strukturiert, erzeugt und validiert BPMN-Artefakte | nein | Arbeits- und Modellierungsrolle |
| BPMN-Optikpruefung | Prueft Layout und Lesbarkeit nach `$bpmn-optik-pruefer` | nein | Qualitaetsgate 9,5 |

## Aktivitaeten
| ID | Aktivitaet | Lane/Rolle | Input | Output | Regel-Refs | Offen? |
|---|---|---|---|---|---|---|
| t1 | Prozesswissen aufnehmen | Thomas / Fachbereich | Fachliche Antworten, Beispiele, Regeln | bestaetigte Erkenntnisse |  | nein |
| t2 | Prozessinventur speichern | Codex / Projektlogik | bestaetigte Erkenntnisse | Prozessdatei, Status, Fortschritt |  | nein |
| t3 | Prozessdefinition und Regeln klaeren | Codex / Projektlogik | Prozessdatei, offene Fragen | Prozessdefinition und Regeldatei |  | nein |
| t4 | Prozess- und Regel-Gate pruefen | Codex / Projektlogik | Prozessdefinition, Regeldatei | Gate-Ergebnis |  | nein |
| t5 | Offene Muss-Fragen klaeren | Thomas / Fachbereich | Gate-Luecken | ergaenzte fachliche Klaerung |  | nein |
| t6 | BPMN-Modell-XML erzeugen | Codex / Projektlogik | BPMN-MD-Notation | anzeigeunabhaengige Modell-XML |  | nein |
| t7 | Modell-XML technisch validieren | Codex / Projektlogik | Modell-XML | Validierungsergebnis |  | nein |
| t8 | Layout-XML erzeugen | Codex / Projektlogik | Modell-XML / BPMN-MD-Notation | BPMN-DI Layout-XML |  | nein |
| t9 | Optik mit Skill pruefen | BPMN-Optikpruefung | Layout-XML | Optikscore und Befunde |  | nein |
| t10 | Layout verbessern | BPMN-Optikpruefung | Optikbefunde | verbesserte Layout-XML |  | nein |
| t9b | Optik erneut pruefen | BPMN-Optikpruefung | verbesserte Layout-XML | bestaetigter Optikscore |  | nein |
| t11 | PDF und Berichte erzeugen | Codex / Projektlogik | Layout-XML, Optikbericht | PDF, SVG, Abschlussbericht |  | nein |
| t12 | Toolimport oder XSD als Restpunkt dokumentieren | Codex / Projektlogik | validierte Artefakte | dokumentierter Restpunkt |  | nein |

## Entscheidungen und Gateways
| Gateway-ID | Entscheidungsfrage | Lane/Rolle | Regel-Refs | Ausgaenge | Offen? |
|---|---|---|---|---|---|
| gw1 | Prozess und Regeln vollstaendig? | Codex / Projektlogik |  | ja -> BPMN-Modell-XML erzeugen; nein -> offene Muss-Fragen klaeren | nein |
| gw2 | Optikscore mindestens 9,5? | BPMN-Optikpruefung |  | ja -> PDF und Berichte erzeugen; nein -> Layout verbessern | nein |

## Varianten, Ausnahmen und Eskalationen
| ID | Fall | Trigger | Ablaufpfad | Endzustand | Regel-Refs | Offen? |
|---|---|---|---|---|---|---|
| ex1 | Prozess nicht vollstaendig | Gate findet zentrale Muss-Frage | Fachbereich klaert nach; Dokumentation wird aktualisiert | erneute Gate-Pruefung |  | nein |
| ex2 | Optik unter 9,5 | Skill-Pruefung nicht bestanden | Layout wird verbessert und erneut geprueft | Score mindestens 9,5 oder Blocker dokumentiert |  | nein |
| ex3 | Externer Import offen | Projektvalidierung bestanden, Toolimport/XSD fehlt | Restpunkt wird dokumentiert | Artefakte nutzbar mit dokumentiertem Restpunkt |  | nein |

## Prozessregeln
- Prozessregeldatei: nicht separat erforderlich; die Zeichnung beschreibt das Projektvorgehen selbst.
- Regel-IDs: keine.

## BPMN-Notation

### BPMN-Elemente
| id | typ | name | lane | regel_refs | beschreibung |
|---|---|---|---|---|---|
| start | startEvent | Dokumentationsbedarf | Thomas / Fachbereich |  | Start des Projektablaufs |
| t1 | userTask | Prozesswissen aufnehmen | Thomas / Fachbereich |  | Fachwissen und Beispiele werden geliefert |
| t2 | task | Prozessinventur speichern | Codex / Projektlogik |  | Dateien und Status werden aktualisiert |
| t3 | task | Definition und Regeln klaeren | Codex / Projektlogik |  | Prozess- und Regelbasis fuer BPMN |
| t4 | businessRuleTask | Gate pruefen | Codex / Projektlogik |  | Prozess- und Regel-Gate |
| gw1 | exclusiveGateway | Prozess und Regeln vollstaendig? | Codex / Projektlogik |  | Gate fuer BPMN-Erzeugung |
| t5 | userTask | Muss-Fragen klaeren | Thomas / Fachbereich |  | Nachklaerung bei Luecken |
| t6 | serviceTask | Modell-XML erzeugen | Codex / Projektlogik |  | Anzeigeunabhaengige XML |
| t7 | serviceTask | Modell-XML validieren | Codex / Projektlogik |  | Projekt-BPMN-Basispruefung |
| t8 | serviceTask | Layout-XML erzeugen | Codex / Projektlogik |  | Separate BPMN-DI-Datei |
| t9 | businessRuleTask | Optik pruefen | BPMN-Optikpruefung |  | Skill-Pruefung auf 9,5 |
| gw2 | exclusiveGateway | Optikscore mindestens 9,5? | BPMN-Optikpruefung |  | Optikgate |
| t10 | task | Layout verbessern | BPMN-Optikpruefung |  | DI-Layout korrigieren |
| t9b | businessRuleTask | Optik erneut pruefen | BPMN-Optikpruefung |  | erneute Skill-Pruefung |
| t11 | serviceTask | PDF und Berichte erzeugen | Codex / Projektlogik |  | PDF, SVG und Berichte |
| t12 | task | Toolimport oder XSD dokumentieren | Codex / Projektlogik |  | Restpunkt fuer finale Konformitaet |
| end_ok | endEvent | Gepruefte Artefakte liegen vor | Codex / Projektlogik |  | Ende des Projektablaufs |

### BPMN-Flows
| id | von | nach | label | bedingung |
|---|---|---|---|---|
| f1 | start | t1 |  |  |
| f2 | t1 | t2 |  |  |
| f3 | t2 | t3 |  |  |
| f4 | t3 | t4 |  |  |
| f5 | t4 | gw1 |  |  |
| f6 | gw1 | t6 | ja | Prozess und Regeln vollstaendig |
| f7 | gw1 | t5 | nein | zentrale Muss-Frage offen |
| f8 | t5 | t6 |  | Nachklaerung eingearbeitet |
| f9 | t6 | t7 |  |  |
| f10 | t7 | t8 |  |  |
| f11 | t8 | t9 |  |  |
| f12 | t9 | gw2 |  |  |
| f13 | gw2 | t11 | ja | Score mindestens 9,5 |
| f14 | gw2 | t10 | nein | Score unter 9,5 |
| f15 | t10 | t9b |  | erneut pruefen |
| f15b | t9b | t11 |  | Gate erreicht |
| f16 | t11 | t12 |  |  |
| f17 | t12 | end_ok |  |  |
