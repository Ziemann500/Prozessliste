---
id: EK-007
abteilung: Einkauf
prozessname: "Sonderbestellung durchfuehren"
quelle_inventur: "prozessinventur/abteilungen/einkauf/prozesse/EK-007-sonderbestellung-durchfuehren.md"
inventur_status: beschrieben
definition_status: fachlich_geprueft
regel_status: ausreichend_fuer_bpmn_gate
bpmn_status: layout_xml_95_toolimport_bestanden
interviewer: ""
fachlicher_owner: "Einkaeuferin (Kollegin 3)"
letzte_aktualisierung: 2026-06-15
---

# Sonderbestellung durchfuehren - Prozessdefinition

## Hinweis
Diese Datei ist aus der Inventurquelle in eine BPMN-faehige Prozessdefinition ueberfuehrt.
Die Detailregeldatenbank wird erst nach Erstellung aller vorgesehenen Zeichnungen ausgearbeitet.
Fuer BPMN sind hier nur die sichtbaren Entscheidungen und ihre Regelverweise dokumentiert.

## Interviewstand
- Status: aus Inventur fachlich abgeleitet und fuer BPMN-Mindestniveau vorbereitet
- Letzte Interviewfrage: Welches Werkzeug nutzt der Einkauf konkret fuer den Versand der Sonderbestellung nach Anlage in Navision?
- Naechste beste Frage: Konkreten Referenzfall einer Sonderbestellung aufnehmen.
- Offene Muss-Fragen: keine zentrale Muss-Frage fuer BPMN-Mindestniveau bekannt

## Kurzdefinition
- Zweck: Teile ohne Navision-Artikelnummer werden auf Basis einer genehmigten CWA-Bedarfsmeldung als Sonderbestellung beschafft.
- Startpunkt / Start-Event: Vollstaendig genehmigte CWA-Bedarfsmeldung erreicht Kollegin 3 im Einkauf.
- Endpunkt(e) / End-Event(s): Sonderbestellung ist an den Lieferanten gesendet oder nicht bestellfaehiger CWA-Vorgang ist abgebrochen und beendet; Artikel muss neu beantragt werden.
- Ergebnis / fachlicher Output: Navision-Sonderbestellung mit Nummernserie "Sonderxxxx" ist angelegt, versendet und der CWA-Workflow ist beendet.
- In Scope: Genehmigte CWA-Bedarfsmeldung pruefen, nicht bestellfaehigen Vorgang abbrechen und beenden, Daten manuell nach Navision uebertragen, Sonderbestellung anlegen, Bestellung senden, CWA-Beendigungsstatus pflegen bzw. kontrollieren.
- Out of Scope: CWA-Antrag und vorgelagerte Genehmigung, Wareneingang, Auftragsbestaetigung, Lieferanmahnung, Detailregeldatenbank.

## BPMN-Abgrenzung
- Prozessgrenze Start: CWA hat die Bedarfsmeldung vollstaendig genehmigt und an den Einkauf uebergeben.
- Prozessgrenze Ende: Sonderbestellung ist versendet und CWA-Workflow beendet; oder nicht bestellfaehiger CWA-Vorgang ist abgebrochen und beendet.
- Vorprozess(e): Bedarf fuer Teil ohne Artikelnummer entsteht; Bedarfsmeldung wird in CWA beantragt und genehmigt.
- Folgeprozess(e): EK-008 Auftragsbestaetigung pflegen; EK-010 Lieferanmahnungen versenden, falls Termin ausbleibt oder kritisch wird.
- Externe Pools / Partner: Lieferant als Empfaenger der Bestellung; Antragsteller und Freigabestellen bleiben vorgelagerter CWA-Kontext.
- Nachrichtenfluesse: Genehmigte CWA-Bedarfsmeldung an Einkauf; Abbruch-/Beendigungsinformation bei nicht bestellfaehiger Bedarfsmeldung; Bestellung an Lieferant.

## Rollen und Lanes
| Lane/Rolle | Verantwortung im Prozess | Owner? | Bemerkung |
|---|---|---|---|
| Einkaeuferin Sonderbestellungen | Prueft CWA-Bedarfsmeldung, legt Sonderbestellung in Navision an und initiiert den Versand an den Lieferanten | ja | Kollegin 3 im Einkauf |
| Antragsteller / Fachbereich | Liefert fehlende oder unklare Angaben nach | nein | als Empfaenger der Rueckfrage sichtbar; keine eigene BPMN-Lane im kompakten Arbeitsstand |

## Aktivitaeten
| ID | Aktivitaet | Lane/Rolle | Input | Output | Regel-Refs | Offen? |
|---|---|---|---|---|---|---|
| t1 | Genehmigte CWA-Bedarfsmeldung sichten | Einkaeuferin Sonderbestellungen | genehmigte Bedarfsmeldung, Beschreibung, Menge, Lieferant, Kostenstelle, Antragsteller | Bedarfsmeldung fachlich gesichtet | REG-EK-007-001 | nein |
| t2 | Bestellfaehigkeit pruefen | Einkaeuferin Sonderbestellungen | CWA-Angaben, Lieferant, Beschaffungsdaten | Entscheidung bestellfaehig oder Abbruch | REG-EK-007-002 | nein |
| t3 | CWA-Vorgang abbrechen und beenden | Einkaeuferin Sonderbestellungen | unvollstaendige oder nicht bestellfaehige Bedarfsmeldung | CWA-Vorgang beendet; Artikel muss neu beantragt werden | REG-EK-007-003 | nein |
| t4 | Lieferantenverwendbarkeit pruefen | Einkaeuferin Sonderbestellungen | Lieferant aus Bedarfsmeldung oder Beschaffungsvorschlag | verwendbarer Lieferant oder Lieferantenklaerung | REG-EK-007-004 | nein |
| t5 | Lieferant anlegen | Einkaeuferin Sonderbestellungen | unbekannter oder nicht verwendbarer Lieferant | Lieferant ist in Navision angelegt und verwendbar | REG-EK-007-004 | nein |
| t6 | Sonderbestellung in Navision anlegen | Einkaeuferin Sonderbestellungen | bestellfaehige CWA-Daten, verwendbarer Lieferant | Sonderbestellung mit Nummernserie "Sonderxxxx" | REG-EK-007-005 | nein |
| t7 | CWA-Daten manuell uebertragen | Einkaeuferin Sonderbestellungen | Beschreibung, Menge, Kostenstelle, Antragsteller, Lieferant | Bestelldaten in Navision uebertragen | REG-EK-007-006 | nein |
| t8 | Sonderbestellung an Lieferant senden | Einkaeuferin Sonderbestellungen | angelegte Sonderbestellung | Bestellung an Lieferant gesendet | REG-EK-007-007 | nein |
| t9 | CWA-Workflow beenden | Einkaeuferin Sonderbestellungen | versendete Sonderbestellung, CWA-Vorgang | CWA-Beendigungsstatus gesetzt oder kontrolliert | REG-EK-007-008 | nein |

## Entscheidungen und Gateways
| Gateway-ID | Entscheidungsfrage | Lane/Rolle | Regel-Refs | Ausgaenge | Offen? |
|---|---|---|---|---|---|
| gw1 | Bedarfsmeldung bestellfaehig? | Einkaeuferin Sonderbestellungen | REG-EK-007-002, REG-EK-007-003 | ja -> Lieferant pruefen; nein -> Vorgang abbrechen und beenden | nein |
| gw2 | Lieferant verwendbar? | Einkaeuferin Sonderbestellungen | REG-EK-007-004 | ja -> Sonderbestellung anlegen; nein -> Lieferant anlegen | nein |

## Datenobjekte, Systeme und Nachrichten
| Typ | Name | Verwendung | Quelle | Empfaenger | Kritisch fuer BPMN? |
|---|---|---|---|---|---|
| System | CWA | Sonderbestellungsworkflow, Genehmigung, Beendigungsstatus | Antragsteller / Freigabe | Einkauf | ja |
| System | Navision | Manuelle Anlage und Nachverfolgung der Sonderbestellung | Einkauf | Einkauf / Lieferant | ja |
| Datenobjekt | Genehmigte Bedarfsmeldung | Startinput fuer EK-007 | CWA | Einkaeuferin Sonderbestellungen | ja |
| Datenobjekt | Bestellnummer Sonderxxxx | Kennzeichnet Sonderbestellung ohne Artikelnummer | Navision | Einkauf / Folgeprozesse | ja |
| Nachricht | Abbruchinformation | Nicht bestellfaehiger CWA-Vorgang wird beendet; Artikel muss neu beantragt werden | Einkauf / CWA | Antragsteller / Fachbereich | ja |
| Nachricht | Sonderbestellung | Einkauf initiiert Versand an Lieferant; Versand erfolgt per Navision-Mailroutine oder als Webbestellung | Einkauf / Navision / Lieferanten-Webportal | Lieferant | ja |

## Varianten, Ausnahmen und Eskalationen
| ID | Fall | Trigger | Ablaufpfad | Endzustand | Regel-Refs | Offen? |
|---|---|---|---|---|---|---|
| var1 | Normalfall | CWA-Bedarfsmeldung ist genehmigt und bestellfaehig | pruefen, in Navision anlegen, senden, CWA beenden | Sonderbestellung versendet | REG-EK-007-001, REG-EK-007-005, REG-EK-007-008 | nein |
| var2 | Versand per Navision-Mailroutine | Sonderbestellung ist in Navision angelegt und Lieferant wird per Mail bestellt | Einkauf initiiert Versand ueber Navision-Mailroutine | Lieferant erhaelt Bestellung | REG-EK-007-007 | nein |
| var3 | Versand als Webbestellung | Sonderbestellung ist in Navision angelegt und Lieferant wird ueber Webportal bestellt | Einkauf fuehrt Webbestellung aus bzw. initiiert sie anhand der Navision-Sonderbestellung | Lieferant erhaelt Bestellung | REG-EK-007-007 | nein |
| ex1 | Bedarfsmeldung unvollstaendig oder nicht bestellfaehig | Angaben fehlen oder reichen nicht fuer eine Bestellung | CWA-Vorgang abbrechen und beenden | Vorgang beendet; Artikel muss neu beantragt werden | REG-EK-007-003 | nein |
| ex2 | Lieferant unbekannt oder nicht verwendbar | Lieferant kann nicht direkt fuer Bestellung genutzt werden | Lieferant wird angelegt | Bestellung wird nach Lieferantenanlage fortgesetzt | REG-EK-007-004 | nein |
| ex3 | Freigabe fehlt | CWA-Vorgang ist nicht vollstaendig genehmigt | nicht in EK-007 uebernehmen; bleibt vorgelagerter CWA-Kontext | kein Start von EK-007 | REG-EK-007-001 | nein |

## Prozessregeln
- Prozessregeldatei: `prozessinventur/regeln/prozessregeln/einkauf/EK-007-regeln.md`
- Regel-IDs: REG-EK-007-001, REG-EK-007-002, REG-EK-007-003, REG-EK-007-004, REG-EK-007-005, REG-EK-007-006, REG-EK-007-007, REG-EK-007-008

## Uebergreifende Regeln
- Regel-IDs: offen

## BPMN-Notation

### BPMN-Elemente
| id | typ | name | lane | regel_refs | beschreibung |
|---|---|---|---|---|---|
| start | startEvent | Genehmigte CWA-Bedarfsmeldung liegt vor | Einkaeuferin Sonderbestellungen | REG-EK-007-001 | CWA hat den Vorgang vollstaendig genehmigt und an Einkauf uebergeben |
| t1 | userTask | CWA-Bedarfsmeldung sichten | Einkaeuferin Sonderbestellungen | REG-EK-007-001 | Beschreibung, Menge, Lieferant, Kostenstelle und Antragsteller sichten |
| t2 | userTask | Bestellfaehigkeit pruefen | Einkaeuferin Sonderbestellungen | REG-EK-007-002 | Pruefen, ob aus den Angaben eine Bestellung angelegt werden kann |
| gw1 | exclusiveGateway | Bedarfsmeldung bestellfaehig? | Einkaeuferin Sonderbestellungen | REG-EK-007-002, REG-EK-007-003 | Entscheidung ueber Fortsetzung oder Abbruch |
| t3 | userTask | CWA-Vorgang abbrechen und beenden | Einkaeuferin Sonderbestellungen | REG-EK-007-003 | Nicht bestellfaehiger Vorgang wird abgebrochen und beendet |
| end_clarify | endEvent | Vorgang beendet - Artikel neu beantragen | Einkaeuferin Sonderbestellungen | REG-EK-007-003 | Artikel muss neu beantragt werden |
| t4 | userTask | Lieferant pruefen | Einkaeuferin Sonderbestellungen | REG-EK-007-004 | Lieferant muss fuer Bestellung verwendbar sein |
| gw2 | exclusiveGateway | Lieferant verwendbar? | Einkaeuferin Sonderbestellungen | REG-EK-007-004 | Entscheidung ueber direkte Anlage oder Lieferantenklaerung |
| t5 | userTask | Lieferant anlegen | Einkaeuferin Sonderbestellungen | REG-EK-007-004 | Lieferant wird angelegt und danach fuer die Sonderbestellung verwendet |
| t6 | userTask | Sonderbestellung in Navision anlegen | Einkaeuferin Sonderbestellungen | REG-EK-007-005 | eigene Nummernserie Sonderxxxx |
| t7 | userTask | CWA-Daten nach Navision uebertragen | Einkaeuferin Sonderbestellungen | REG-EK-007-006 | manuelle Uebertragung der Bestelldaten |
| t8 | sendTask | Sonderbestellung senden | Einkaeuferin Sonderbestellungen | REG-EK-007-007 | Einkauf initiiert den Versand an den Lieferanten per Navision-Mailroutine oder Webbestellung |
| t9 | userTask | CWA-Workflow beenden | Einkaeuferin Sonderbestellungen | REG-EK-007-008 | Beendigungsstatus setzen oder kontrollieren |
| end_ok | endEvent | Sonderbestellung versendet und CWA beendet | Einkaeuferin Sonderbestellungen | REG-EK-007-008 | Folgeprozess EK-008 |

### BPMN-Flows
| id | von | nach | label | bedingung |
|---|---|---|---|---|
| f1 | start | t1 |  |  |
| f2 | t1 | t2 |  |  |
| f3 | t2 | gw1 |  |  |
| f4 | gw1 | t3 | nein | Angaben fehlen oder sind nicht bestellfaehig |
| f5 | t3 | end_clarify |  |  |
| f6 | gw1 | t4 | ja | Bedarfsmeldung ist bestellfaehig |
| f7 | t4 | gw2 |  |  |
| f8 | gw2 | t5 | nein | Lieferant nicht vorhanden oder nicht verwendbar |
| f9 | t5 | t6 |  | Lieferant angelegt und verwendbar |
| f10 | gw2 | t6 | ja | Lieferant verwendbar |
| f11 | t6 | t7 |  |  |
| f12 | t7 | t8 |  |  |
| f13 | t8 | t9 |  |  |
| f14 | t9 | end_ok |  |  |

## BPMN-XML optional
```bpmn-xml
<!-- Wird aus der BPMN-MD-Notation erzeugt. -->
```

## Zeichnungspruefung
- XML erzeugt am: 2026-06-15
- XML-Art: anzeigeunabhaengige BPMN-Modell-XML ohne verbindliche Diagramm-Koordinaten
- XML-Datei: `prozessinventur/bpmn/xml/einkauf/EK-007-sonderbestellung-durchfuehren.bpmn`
- XML-Projektpruefung: bestanden am 2026-06-15 mit `scripts/validate_bpmn_xml.py`
- BPMN-Tool-Konformitaet Modell-XML: bestanden am 2026-06-15 durch Import mit `bpmn-moddle`, 0 Warnungen, 1 Prozess, 0 Diagramme
- BPMN-Layout-XML erzeugt und optimiert am: 2026-06-15
- Layout-XML-Datei: `prozessinventur/bpmn/layout_xml/einkauf/EK-007-sonderbestellung-durchfuehren-layout.bpmn`
- Layout-XML-Projektpruefung: bestanden am 2026-06-15 mit `scripts/validate_bpmn_xml.py`
- Optikpruefung nach `$bpmn-optik-pruefer`: bestanden am 2026-06-15, nach Rollen- und Lesbarkeitsnacharbeit Score 9.75/10; Qualitaets-Gate 9,5 erreicht
- Optikbericht: `reports/bpmn-optik/EK-007-sonderbestellung-durchfuehren-layout.visual.md`
- Optik-Abschlussbericht: `reports/bpmn-optik/EK-007-sonderbestellung-durchfuehren-layout.abschluss.md`
- PDF-Ansicht Layout-XML: `prozessinventur/bpmn/zeichnungen/einkauf/EK-007-sonderbestellung-durchfuehren-layout-95.pdf`
- SVG-Vorschau Layout-XML: `reports/bpmn-optik/EK-007-sonderbestellung-durchfuehren-layout.svg`
- Werkzeug / Import: `bpmn-moddle`
- Import erfolgreich: ja; Modell-XML 0 Warnungen, 1 Prozess, 0 Diagramme; Layout-XML 0 Warnungen, 1 Prozess, 1 Diagramm
- Zeichnung fachlich geprueft durch: offen
- Offene Diagrammprobleme: eine akzeptierte Warnung `backtracking_edge` fuer f10; PDF ist nach mehrzeiliger Nacharbeit ohne Systemroutine-Lane lesbar.

## Offene Fragen
- Geklaert 2026-06-15: Versandweg ist Navision-Mailroutine oder Webbestellung; Einkauf initiiert den Versand.
- Geklaert 2026-06-15: Wenn der Lieferant nicht vorhanden oder nicht verwendbar ist, wird der Lieferant angelegt; danach wird die Sonderbestellung fortgesetzt.
- Geklaert 2026-06-15: Wenn die CWA-Bedarfsmeldung unvollstaendig oder nicht bestellfaehig ist, wird der Vorgang abgebrochen und beendet; der Artikel muss neu beantragt werden.
- Konkretes Beispiel fuer Validierung noch offen.
- Detailregeln zur Bestellfaehigkeit und Lieferantenverwendbarkeit werden spaeter in der Regeldatenbank ausgearbeitet.

## Prozess- und Regel-Gate
- Geprueft am: 2026-06-15
- Ergebnis Prozess-Gate: bestanden fuer Arbeitsstand EK-007
- Ergebnis Regel-Gate: bestanden fuer entscheidungsrelevante EK-007-Regeln auf Mindestniveau
- Begruendung: Start, Ende, Rollen, Aktivitaeten, Gateways, Varianten/Ausnahmen, Folgeprozesse und sichtbare Entscheidungen sind ausreichend beschrieben.
- Einschraenkung: Detailregeldatenbank wird erst nach Erstellung aller vorgesehenen Zeichnungen ausgearbeitet.

## Abnahmekriterien
- [x] Definition als vorlaeufiger Arbeitsstand erstellt
- [x] Definition fachlich ausreichend fuer Arbeitsstand bestaetigt
- [x] Regeln je Entscheidung ausreichend erfasst oder bewusst als nicht relevant markiert
- [x] BPMN-MD-Notation validiert
- [x] BPMN-XML erzeugt
- [x] BPMN-XML gegen Projekt-Basisregeln geprueft
- [x] BPMN-Tool-Konformitaet geprueft
- [x] BPMN-Layout-XML mit BPMN-DI erzeugt
- [x] BPMN-Optikpruefung 9,5/10 nach `$bpmn-optik-pruefer` bestanden
- [x] Externer BPMN-Werkzeugimport oder offizielle XSD-Pruefung der Layout-XML dokumentiert
