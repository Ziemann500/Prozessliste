---
id: EK-015
abteilung: Einkauf
prozessname: "Angebotspreise erfassen"
quelle_inventur: "prozessinventur/abteilungen/einkauf/prozesse/EK-015-preise-erfassen.md"
inventur_status: beschrieben
definition_status: ausreichend_fuer_bpmn_gate
regel_status: ausreichend_fuer_bpmn_gate
bpmn_status: layout_xml_95_bestanden
interviewer: ""
fachlicher_owner: ""
letzte_aktualisierung: 2026-06-16
---

# Angebotspreise erfassen - Prozessdefinition

## Hinweis
Diese Datei ist aus der Inventurquelle in eine BPMN-faehige Prozessdefinition ueberfuehrt.

## Interviewstand
- Status: in Bearbeitung
- Letzte Interviewfrage: Welche Kriterien machen Zusatzbedingungen ungewoehnlich und fuehren zur Weiterleitung an den verantwortlichen Einkaeufer?
- Bestaetigte Erkenntnis: Alle Angebote kommen per Mail herein, ausser bei telefonischen Anfragen. Angebote koennen als Excel-Datei, als PDF-Angebot oder als Mail ohne Excel kommen. Nur Excel-Ruecklaeufe koennen importiert werden; PDF-Angebote und Mails ohne Excel werden manuell erfasst. Bei telefonischen Anfragen wird der Preis in die Preisdatenbank eingetragen. Beim Import wird die Anfrage geschlossen. Bei Importfehlern versucht zuerst der Einkauf bzw. die Angebotsbearbeitung das Problem zu loesen; wenn das nicht klappt, uebernimmt der ERP-Verantwortliche. Ob eine Zusatzbedingung weitergeleitet wird, ist nicht festgelegt und obliegt der Person, die Angebote eintraegt. Sobald die Anfrage geschlossen ist, ist die Erfassung abgeschlossen. Alte Anfragen werden regelmaessig geschlossen.
- Naechste beste Frage: EK-015 gegen BPMN- und Regel-Gate pruefen.
- Offene Muss-Fragen: keine zentrale Muss-Frage fuer BPMN-Mindestniveau bekannt

## Kurzdefinition
- Zweck: Angebotene Preise, Staffeln, VPE, MOQ und Lieferzeiten werden in Navision uebernommen, damit die Angebote fuer Auswertung und Beschaffung nutzbar sind.
- Startpunkt / Start-Event: Angebotsantwort des Lieferanten geht ein; im Regelfall per Mail, bei telefonischen Anfragen telefonisch.
- Endpunkt(e) / End-Event(s): Anfrage ist geschlossen.
- Ergebnis / fachlicher Output: Preisdatenbank ist gepflegt; ungewoehnliche Zusatzbedingungen sind weitergegeben; Anfrage ist geschlossen.
- In Scope: Ruecklauf per Mail, Excel-Angebotsdateien, PDF-Angebote, Mails ohne Excel, manuelle Angebotserfassung, telefonische Angebotsinformation, Import in Preisdatenbank, Schliessen der Anfrage.
- Out of Scope: Anfrageerstellung (EK-004), Angebotsauswertung und Lieferantenauswahl (EK-005), Nachverhandlung (EK-005).

## BPMN-Abgrenzung
- Prozessgrenze Start: Angebotsantwort liegt im Einkauf vor.
- Prozessgrenze Ende: Anfrage ist geschlossen.
- Vorprozess(e): EK-004 Anfragen erstellen und versenden; EK-011 Angebots-Anmahnungen versenden.
- Folgeprozess(e): EK-005 Angebote auswerten und Lieferant auswaehlen.
- Externe Pools / Partner: Lieferant als Absender der Angebotsinformation.
- Nachrichtenfluesse: Angebots-Mail, PDF-Angebot, Mail ohne Excel, weitergeleitete Angebots-Mail, telefonische Angebotsinformation.

## Rollen und Lanes
| Lane/Rolle | Verantwortung im Prozess | Owner? | Bemerkung |
|---|---|---|---|
| Angebotsbearbeitung Einkauf | Prueft Ruecklauf, veranlasst Import oder manuelle Erfassung und schliesst die Anfrage | ja | schliesst die Anfrage und beendet damit die Erfassung fachlich |
| Verantwortlicher Einkaeufer | Erhaelt ungewoehnliche Zusatzbedingungen zur weiteren Bewertung und versucht Importfehler zuerst im Einkauf zu klaeren | nein | Entscheidung selbst gehoert ggf. in EK-005 |
| ERP-Verantwortlicher | Uebernimmt Importfehler, wenn der Einkauf sie nicht loesen kann | nein | technische Eskalation |
| Import-Routine / Navision | Uebernimmt strukturierte Angebotsdaten in die Preisdatenbank | nein | Systemfunktion, keine fachliche Entscheiderrolle |

## Aktivitaeten
| ID | Aktivitaet | Lane/Rolle | Input | Output | Regel-Refs | Offen? |
|---|---|---|---|---|---|---|
| t1 | Angebotsantwort entgegennehmen | Angebotsbearbeitung Einkauf | Mail oder telefonische Angebotsinformation | Angebotsinformation liegt vor | REG-EK-015-001 | nein |
| t2 | Ruecklaufart pruefen | Angebotsbearbeitung Einkauf | Angebotsinformation | Entscheidung Excel-Mail / PDF-Angebot oder Mail ohne Excel / Telefon | REG-EK-015-002 | nein |
| t3 | Excel-Angebotsdatei fuer Import bereitstellen | Angebotsbearbeitung Einkauf | Angebots-Mail mit Excel-Datei | Datei liegt im Importordner | REG-EK-015-003 | nein |
| t4 | Angebotsdaten importieren und Anfrage schliessen | Import-Routine / Navision | Importdatei | Preisdatenbank aktualisiert; Anfrage geschlossen | REG-EK-015-004, REG-EK-015-007 | nein |
| t5 | Angebot manuell erfassen | Angebotsbearbeitung Einkauf | Angebotsinformation aus PDF, Mail ohne Excel oder Telefonpreis | Preisdatenbank aktualisiert | REG-EK-015-005 | nein |
| t6 | Zusatzbedingungen nach Einschaetzung weitergeben | Angebotsbearbeitung Einkauf | Angebots-Mail / Angebotsinformation | verantwortlicher Einkaeufer informiert oder keine Weiterleitung noetig | REG-EK-015-006 | nein |
| t7 | Anfrage nach manueller Erfassung schliessen | Angebotsbearbeitung Einkauf | gepflegte Angebotsdaten | Anfrage geschlossen | REG-EK-015-007 | nein |
| t8 | Alte Anfragen regelmaessig schliessen | Angebotsbearbeitung Einkauf | alte offene Anfragen | alte Anfragen geschlossen | REG-EK-015-008 | nein |
| t9 | Importfehler im Einkauf klaeren | Angebotsbearbeitung Einkauf / verantwortlicher Einkaeufer | Importfehler | Import erneut moeglich oder Eskalation erforderlich | REG-EK-015-004 | nein |
| t10 | Importfehler durch ERP-Verantwortlichen klaeren | ERP-Verantwortlicher | nicht geloester Importfehler | Importproblem geloest | REG-EK-015-004 | nein |
| t4_retry | Import fortsetzen und Anfrage schliessen | Import-Routine / Navision | geklaerter Importfehler | Preisdatenbank aktualisiert; Anfrage geschlossen | REG-EK-015-004, REG-EK-015-007 | nein |

## Entscheidungen und Gateways
| Gateway-ID | Entscheidungsfrage | Lane/Rolle | Regel-Refs | Ausgaenge | Offen? |
|---|---|---|---|---|---|
| gw1 | Welche Ruecklaufart liegt vor? | Angebotsbearbeitung Einkauf | REG-EK-015-002 | Excel-Mail -> Importpfad; PDF-Angebot oder Mail ohne Excel -> manuelle Erfassung; Telefon -> manuelle Erfassung | nein |
| gw2 | Weiterleitung nach Einschaetzung noetig? | Angebotsbearbeitung Einkauf | REG-EK-015-006 | ja -> Einkaeufer informieren; nein -> Anfrage schliessen | nein |
| gw3 | Kann die Datei importiert werden? | Angebotsbearbeitung Einkauf / Import-Routine | REG-EK-015-004 | ja -> Preisdatenbank gepflegt und Anfrage geschlossen; nein -> Importfehler im Einkauf klaeren | nein |
| gw4 | Kann der Einkauf den Importfehler loesen? | Angebotsbearbeitung Einkauf / verantwortlicher Einkaeufer | REG-EK-015-004 | ja -> Import fortsetzen; nein -> ERP-Verantwortlichen einschalten | nein |

## Datenobjekte, Systeme und Nachrichten
| Typ | Name | Verwendung | Quelle | Empfaenger | Kritisch fuer BPMN? |
|---|---|---|---|---|---|
| System | Navision Preisdatenbank | Speicherung von Preisen, Staffeln, VPE, MOQ und Lieferzeiten | Navision | Einkauf | ja |
| System | E-Mail | Eingang der Angebotsantworten | Lieferant | Einkauf | ja |
| System | Import-Routine | Import strukturierter Excel-Ruecklaeufe | Importordner | Navision | ja |
| Datenobjekt | Excel-Anfragedatei | strukturierter Angebotsruecklauf | Lieferant | Import-Routine / Einkauf | ja |
| Datenobjekt | PDF-Angebot | nicht importfaehige Grundlage fuer manuelle Erfassung | Lieferant | Einkauf | ja |
| Datenobjekt | Mail ohne Excel | nicht importfaehige Grundlage fuer manuelle Erfassung | Lieferant | Einkauf | ja |
| Nachricht | telefonische Preisangabe | Grundlage fuer manuelle Erfassung bei telefonischer Anfrage | Lieferant | Einkauf | ja |
| Status | geschlossene Anfrage | fachliches Prozessende | Angebotsbearbeitung Einkauf / Navision | EK-005 | ja |

## Varianten, Ausnahmen und Eskalationen
| ID | Fall | Trigger | Ablaufpfad | Endzustand | Regel-Refs | Offen? |
|---|---|---|---|---|---|---|
| var1 | Excel-Angebot per Mail | Lieferant sendet Excel-Datei | Datei bereitstellen; Import schreibt Preis in Preisdatenbank und schliesst Anfrage | Anfrage geschlossen | REG-EK-015-003, REG-EK-015-004, REG-EK-015-007 | nein |
| var2 | PDF-Angebot oder Mail ohne Excel | Lieferant sendet Angebot ohne importfaehige Excel-Datei | manuell erfassen | Anfrage geschlossen | REG-EK-015-005, REG-EK-015-007 | nein |
| var3 | Telefonische Preisangabe | telefonische Anfrage / Antwort | Preis in Preisdatenbank eintragen | Anfrage geschlossen | REG-EK-015-005, REG-EK-015-007 | nein |
| ex1 | Technischer Importfehler | Importdatei kann nicht verarbeitet werden | zuerst klaert Einkauf / Angebotsbearbeitung; wenn das nicht klappt, klaert der ERP-Verantwortliche; danach Import fortsetzen | Anfrage geschlossen oder Import offen | REG-EK-015-004 | nein |
| ex2 | Zusatzbedingungen nach Einschaetzung weitergeben | Angebot enthaelt besondere Hinweise | Person, die Angebote eintraegt, entscheidet ohne festgelegte Kriterien ueber Weiterleitung; Preisdatenbank wird trotzdem gepflegt | Anfrage geschlossen; ggf. Einkaeufer informiert | REG-EK-015-006 | nein |
| ex3 | Alte Anfrage bleibt offen | Anfrage wurde nicht im normalen Ablauf geschlossen | Angebotsbearbeitung schliesst alte Anfragen regelmaessig | alte Anfrage geschlossen | REG-EK-015-008 | nein |

## Prozessregeln
- Prozessregeldatei: `prozessinventur/regeln/prozessregeln/einkauf/EK-015-regeln.md`
- Regel-IDs: REG-EK-015-001 bis REG-EK-015-008

## Uebergreifende Regeln
- Regel-IDs: keine uebergreifenden Regeln fuer diesen Zwischenstand dokumentiert

## BPMN-Notation

### BPMN-Elemente
| id | typ | name | lane | regel_refs | beschreibung |
|---|---|---|---|---|---|
| start | startEvent | Angebotsantwort liegt vor | Angebotsbearbeitung Einkauf | REG-EK-015-001 | Mail oder telefonische Angebotsinformation liegt vor |
| t1 | userTask | Angebotsantwort entgegennehmen | Angebotsbearbeitung Einkauf | REG-EK-015-001 | Angebot kommt per Mail oder als telefonische Preisangabe herein |
| gw1 | exclusiveGateway | Ruecklaufart? | Angebotsbearbeitung Einkauf | REG-EK-015-002 | Entscheidung zwischen Excel-Mail, PDF-Angebot oder Mail ohne Excel und Telefonpreis |
| t3 | userTask | Excel-Datei fuer Import bereitstellen | Angebotsbearbeitung Einkauf | REG-EK-015-003 | Excel-Datei wird fuer die Import-Routine bereitgestellt |
| t4 | serviceTask | Angebotsdaten importieren und Anfrage schliessen | Import-Routine / Navision | REG-EK-015-004, REG-EK-015-007 | Import schreibt Angebotsdaten in die Preisdatenbank und schliesst die Anfrage |
| gw3 | exclusiveGateway | Import erfolgreich? | Angebotsbearbeitung Einkauf | REG-EK-015-004 | Entscheidung, ob der Import funktioniert oder ein Importfehler geklaert werden muss |
| t9 | userTask | Importfehler im Einkauf klaeren | Angebotsbearbeitung Einkauf | REG-EK-015-004 | Einkauf bzw. Angebotsbearbeitung versucht den Importfehler zu loesen |
| gw4 | exclusiveGateway | Fehler im Einkauf geloest? | Angebotsbearbeitung Einkauf | REG-EK-015-004 | Entscheidung, ob der Import fortgesetzt werden kann oder der ERP-Verantwortliche uebernimmt |
| t10 | userTask | Importfehler durch ERP-Verantwortlichen klaeren | ERP-Verantwortlicher | REG-EK-015-004 | ERP-Verantwortlicher klaert den nicht geloesten Importfehler |
| t4_retry | serviceTask | Import fortsetzen und Anfrage schliessen | Import-Routine / Navision | REG-EK-015-004, REG-EK-015-007 | Nach geklaertem Fehler wird der Import fortgesetzt und die Anfrage geschlossen |
| t5 | userTask | Angebot manuell erfassen | Angebotsbearbeitung Einkauf | REG-EK-015-005 | PDF-Angebot, Mail ohne Excel oder telefonischer Preis wird in die Preisdatenbank eingetragen |
| gw2 | exclusiveGateway | Weiterleitung noetig? | Angebotsbearbeitung Einkauf | REG-EK-015-006 | Person, die Angebote eintraegt, entscheidet nach Einschaetzung ueber Weiterleitung |
| t6 | userTask | Zusatzbedingungen weitergeben | Angebotsbearbeitung Einkauf | REG-EK-015-006 | Bei Bedarf wird der verantwortliche Einkaeufer informiert |
| t7 | userTask | Anfrage nach manueller Erfassung schliessen | Angebotsbearbeitung Einkauf | REG-EK-015-007 | Bei manueller Erfassung schliesst die Angebotsbearbeitung die Anfrage |
| end_import | endEvent | Anfrage nach Import geschlossen | Angebotsbearbeitung Einkauf | REG-EK-015-007 | Angebotserfassung ist nach erfolgreichem Erstimport fachlich abgeschlossen |
| end_retry | endEvent | Anfrage nach fortgesetztem Import geschlossen | Angebotsbearbeitung Einkauf | REG-EK-015-007 | Angebotserfassung ist nach geklaertem Importfehler fachlich abgeschlossen |
| end_manual | endEvent | Anfrage nach manueller Erfassung geschlossen | Angebotsbearbeitung Einkauf | REG-EK-015-007 | Angebotserfassung ist nach manueller Erfassung fachlich abgeschlossen |
| start_alt | startEvent | Alte Anfrage offen | Angebotsbearbeitung Einkauf | REG-EK-015-008 | Regelmaessige Kontrolle alter offener Anfragen |
| t8 | userTask | Alte Anfragen regelmaessig schliessen | Angebotsbearbeitung Einkauf | REG-EK-015-008 | Alte Anfragen werden regelmaessig geschlossen |
| end_old | endEvent | Alte Anfrage geschlossen | Angebotsbearbeitung Einkauf | REG-EK-015-008 | Kontrollpfad ist abgeschlossen |

### BPMN-Flows
| id | von | nach | label | bedingung |
|---|---|---|---|---|
| f1 | start | t1 |  | Angebotsantwort liegt vor |
| f2 | t1 | gw1 |  | Ruecklaufart wird erkannt |
| f3 | gw1 | t3 | Excel-Mail | Angebot kommt als Excel-Datei per Mail |
| f4 | t3 | t4 |  | Datei liegt fuer Import bereit |
| f5 | t4 | gw3 |  | Import wurde ausgefuehrt oder Fehler ist sichtbar |
| f6 | gw3 | end_import | ja | Import erfolgreich; Preisdatenbank gepflegt und Anfrage geschlossen |
| f7 | gw3 | t9 | nein | Importfehler liegt vor |
| f8 | t9 | gw4 |  | Fehlerklaerung im Einkauf versucht |
| f9 | gw4 | t4_retry | ja | Fehler im Einkauf geloest; Import wird fortgesetzt |
| f10 | gw4 | t10 | nein | Einkauf kann Fehler nicht loesen |
| f11 | t10 | t4_retry |  | ERP-Verantwortlicher hat Fehler geloest; Import wird fortgesetzt |
| f12 | gw1 | t5 | PDF/Mail ohne Excel | Angebot kommt als PDF-Angebot oder Mail ohne importfaehige Excel-Datei |
| f13 | gw1 | t5 | Telefonpreis | Preis kommt telefonisch |
| f14 | t5 | gw2 |  | Angebotsdaten sind manuell erfasst |
| f15 | gw2 | t6 | ja | Person, die Angebote eintraegt, haelt Weiterleitung fuer noetig |
| f16 | gw2 | t7 | nein | keine Weiterleitung noetig |
| f17 | t6 | t7 |  | verantwortlicher Einkaeufer ist informiert |
| f18 | t7 | end_manual |  | Anfrage ist geschlossen |
| f19 | start_alt | t8 |  | regelmaessige Kontrolle alter offener Anfragen |
| f20 | t8 | end_old |  | alte Anfrage ist geschlossen |
| f21 | t4_retry | end_retry |  | Import ist abgeschlossen und Anfrage ist geschlossen |

## BPMN-XML optional
```bpmn-xml
<!-- Wird erst nach validierter BPMN-MD-Notation erzeugt oder gepflegt. -->
```

## Zeichnungspruefung
- XML erzeugt am: 2026-06-16
- Werkzeug / Import: `scripts/bpmn_from_process_md.py`, `scripts/validate_bpmn_xml.py`, `scripts/render_bpmn_xml_to_pdf.py`
- Import erfolgreich: Projektvalidierung Modell-XML und Layout-XML bestanden
- Zeichnung fachlich geprueft durch: Arbeitsstand nach Thomas-Interview; fachliche Endabnahme noch offen
- Offene Diagrammprobleme: keine harten Diagrammprobleme; Optikpruefung 9,57/10 bestanden

## Offene Fragen
- In welchem Rhythmus werden alte Anfragen geschlossen?

## Abnahmekriterien
- [x] Definition fachlich vollstaendig fuer BPMN-Mindestniveau
- [x] Regeln je Entscheidung erfasst oder bewusst als nicht relevant markiert
- [x] BPMN-MD-Notation validiert
- [x] BPMN-XML erzeugt
- [x] BPMN-Zeichnung importiert und geprueft
