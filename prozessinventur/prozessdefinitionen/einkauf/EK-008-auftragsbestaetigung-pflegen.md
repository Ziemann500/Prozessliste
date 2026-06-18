---
id: EK-008
abteilung: Einkauf
prozessname: "Auftragsbestaetigung pflegen"
quelle_inventur: "prozessinventur/abteilungen/einkauf/prozesse/EK-008-auftragsbestaetigung-pflegen.md"
inventur_status: beschrieben
definition_status: fachlich_geprueft
regel_status: ausreichend_fuer_bpmn_gate
bpmn_status: layout_xml_95_toolimport_bestanden
interviewer: ""
fachlicher_owner: "Einkaeuferin (Kollegin 3)"
letzte_aktualisierung: 2026-06-15
---

# Auftragsbestaetigung pflegen - Prozessdefinition

## Hinweis
Diese Datei ist aus der Inventurquelle in eine BPMN-faehige Prozessdefinition ueberfuehrt.
Die Detailregeldatenbank wird erst nach Erstellung aller vorgesehenen Zeichnungen ausgearbeitet.
Fuer BPMN sind hier nur die sichtbaren Entscheidungen und ihre Regelverweise dokumentiert.

## Interviewstand
- Status: aus Inventur fachlich abgeleitet und fuer BPMN-Mindestniveau vorbereitet
- Letzte Interviewfrage: Welche Entscheidungsoptionen hat der Einkaeufer bei AB-Abweichung?
- Naechste beste Frage: Konkreten Referenzfall einer Auftragsbestaetigung mit Abweichung aufnehmen.
- Offene Muss-Fragen: keine zentrale Muss-Frage fuer BPMN-Mindestniveau bekannt

## Kurzdefinition
- Zweck: Auftragsbestaetigungen von Lieferanten werden geprueft und in Navision gepflegt; relevante Abweichungen werden an den verantwortlichen Einkaeufer zur Entscheidung gegeben.
- Startpunkt / Start-Event: Auftragsbestaetigung des Lieferanten geht per Mail ein.
- Endpunkt(e) / End-Event(s): AB-Nummer und Liefertermin sind in Navision gepflegt; oder Bestellung ist angepasst; oder Bestellung ist storniert; oder Klaerung mit Lieferant laeuft.
- Ergebnis / fachlicher Output: AB-Daten sind in Navision erfasst und relevante Abweichungen sind an die richtigen Verantwortlichen informiert bzw. durch den verantwortlichen Einkaeufer weiterbehandelt.
- In Scope: AB-Mail sichten, AB mit Bestellung vergleichen, AB-Nummer und Liefertermin erfassen, Reservierungsbetroffenheit pruefen, Produktionsleiter oder Projektleiter plus Einkaeufer bei betroffener Reservierung informieren, Einkaeufer bei Abweichung ohne Reservierungsbetroffenheit informieren, Folgehandlung durch Einkaeufer.
- Out of Scope: Anmahnung fehlender AB (EK-009), Lieferanmahnung (EK-010), Detailregeldatenbank zur Bewertung von Preis-, Mengen- und Terminabweichungen.

## BPMN-Abgrenzung
- Prozessgrenze Start: Lieferant sendet Auftragsbestaetigung per Mail.
- Prozessgrenze Ende: AB ist gepflegt; oder verantwortlicher Einkaeufer hat Anpassung, Storno oder Lieferantenklaerung als Folgehandlung umgesetzt bzw. angestossen.
- Vorprozess(e): EK-006 Bestellung erzeugen und ausloesen; EK-007 Sonderbestellung durchfuehren.
- Folgeprozess(e): EK-009 AB-Anmahnungen bei ausbleibender AB; EK-010 Lieferanmahnungen; EK-012 Fehlteileliste; bei Storno EK-024; bei Mengenerhoehung EK-025.
- Externe Pools / Partner: Lieferant als Absender der AB und ggf. Klaerungspartner.
- Nachrichtenfluesse: AB-Mail vom Lieferanten an Einkauf; Information an verantwortlichen Einkaeufer; bei betroffener Reservierung zusaetzlich Information an Produktionsleiter bei Fertigungsauftraegen oder Projektleiter bei Verkaufsauftraegen; ggf. Klaerung mit Lieferant.

## Rollen und Lanes
| Lane/Rolle | Verantwortung im Prozess | Owner? | Bemerkung |
|---|---|---|---|
| Einkaeuferin AB-Pflege | Sichtet AB, vergleicht mit Bestellung, pflegt AB-Daten in Navision, informiert bei Abweichungen | ja | Kollegin 3 |
| Verantwortlicher Einkaeufer | Entscheidet frei ueber relevante AB-Abweichungen und setzt Folgehandlung um | nein | Bestellung anpassen, stornieren oder mit Lieferant klaeren |
| Produktionsleiter / Projektleiter | Wird bei betroffener Reservierung informiert | nein | Produktionsleiter bei Fertigungsauftraegen; Projektleiter bei Verkaufsauftraegen |

## Aktivitaeten
| ID | Aktivitaet | Lane/Rolle | Input | Output | Regel-Refs | Offen? |
|---|---|---|---|---|---|---|
| t1 | AB-Mail sichten | Einkaeuferin AB-Pflege | AB-Mail Lieferant | AB-Daten erkannt | REG-EK-008-001 | nein |
| t2 | AB mit Bestellung vergleichen | Einkaeuferin AB-Pflege | AB-Daten, offene Bestellung in Navision | Entscheidung Abweichung ja/nein | REG-EK-008-002 | nein |
| t3 | AB-Nummer und Liefertermin in Navision pflegen | Einkaeuferin AB-Pflege | AB-Nummer, zugesagter Liefertermin | AB-Daten in Navision gepflegt | REG-EK-008-003 | nein |
| t4 | Reservierungsbetroffene informieren | Einkaeuferin AB-Pflege | Preis-, Mengen- oder Terminabweichung mit betroffener Reservierung | Produktionsleiter oder Projektleiter sowie Einkaeufer informiert | REG-EK-008-004 | nein |
| t5 | Verantwortlichen Einkaeufer informieren | Einkaeuferin AB-Pflege | Preis-, Mengen- oder Terminabweichung ohne betroffene Reservierung | Einkaeufer ist informiert | REG-EK-008-005 | nein |
| t6 | Abweichung entscheiden | Verantwortlicher Einkaeufer | AB-Abweichung, Bestellung, Lieferanteninformation | Entscheidung Anpassung, Storno oder Klaerung | REG-EK-008-006 | nein |
| t7 | Bestellung in Navision anpassen | Verantwortlicher Einkaeufer | Entscheidung Anpassung | Bestellung angepasst | REG-EK-008-007 | nein |
| t8 | Bestellung stornieren | Verantwortlicher Einkaeufer | Entscheidung Storno | Bestellung storniert | REG-EK-008-008 | nein |
| t9 | Mit Lieferant klaeren | Verantwortlicher Einkaeufer | Klaerbedarf zur AB-Abweichung | Klaerung mit Lieferant laeuft | REG-EK-008-009 | nein |

## Entscheidungen und Gateways
| Gateway-ID | Entscheidungsfrage | Lane/Rolle | Regel-Refs | Ausgaenge | Offen? |
|---|---|---|---|---|---|
| gw1 | AB weicht relevant von Bestellung ab? | Einkaeuferin AB-Pflege | REG-EK-008-002 | nein -> AB pflegen; ja -> Reservierung pruefen | nein |
| gw2 | Reservierung betroffen? | Einkaeuferin AB-Pflege | REG-EK-008-004, REG-EK-008-005 | ja -> Produktionsleiter/Projektleiter und Einkaeufer informieren; nein -> Einkaeufer informieren | nein |
| gw4 | Folgehandlung des Einkaeufers? | Verantwortlicher Einkaeufer | REG-EK-008-006, REG-EK-008-007, REG-EK-008-008, REG-EK-008-009 | Anpassung -> Bestellung anpassen; Storno -> Bestellung stornieren; Klaerung -> Lieferant klaeren | nein |

## Datenobjekte, Systeme und Nachrichten
| Typ | Name | Verwendung | Quelle | Empfaenger | Kritisch fuer BPMN? |
|---|---|---|---|---|---|
| System | E-Mail | Eingang der Auftragsbestaetigung | Lieferant | Einkauf | ja |
| System | Navision | Bestellung, AB-Nummer, Liefertermin, Reservierung, Anpassung, Storno | Einkauf | Einkauf / Folgeprozesse | ja |
| Datenobjekt | Auftragsbestaetigung | AB-Nummer, Liefertermin, Menge, Preis | Lieferant | Einkaeuferin AB-Pflege | ja |
| Datenobjekt | Bestellung | Vergleichsbasis fuer AB | Navision | Einkauf | ja |
| Datenobjekt | Reservierung | Pruefung, ob Preis-, Mengen- oder Terminabweichung eine bestehende Reservierung betrifft | Navision | Einkauf / Produktionsleiter / Projektleiter | ja |
| Nachricht | Abweichungsinformation | Information ueber relevante AB-Abweichung | Einkaeuferin AB-Pflege | Verantwortlicher Einkaeufer | ja |
| Nachricht | Reservierungsinformation | Information ueber betroffene Reservierung | Einkaeuferin AB-Pflege | Produktionsleiter bei Fertigungsauftrag oder Projektleiter bei Verkaufsauftrag sowie Einkaeufer | ja |

## Varianten, Ausnahmen und Eskalationen
| ID | Fall | Trigger | Ablaufpfad | Endzustand | Regel-Refs | Offen? |
|---|---|---|---|---|---|---|
| var1 | AB ohne relevante Abweichung | AB entspricht Bestellung | AB-Nummer und Liefertermin in Navision pflegen | AB gepflegt | REG-EK-008-002, REG-EK-008-003 | nein |
| var2 | Abweichung ohne Reservierungsbetroffenheit | Preis, Menge oder Termin weicht ab; keine Reservierung betroffen | Einkaeufer informieren, Entscheidung treffen | Folgehandlung umgesetzt oder angestossen | REG-EK-008-005, REG-EK-008-006 | nein |
| var3 | Abweichung mit Reservierungsbetroffenheit bei Fertigungsauftrag | Preis, Menge oder Termin weicht ab; Reservierung eines Fertigungsauftrags ist betroffen | Produktionsleiter und Einkaeufer informieren, Entscheidung treffen | Verantwortliche informiert; Folgehandlung umgesetzt oder angestossen | REG-EK-008-004, REG-EK-008-006 | nein |
| var4 | Abweichung mit Reservierungsbetroffenheit bei Verkaufsauftrag | Preis, Menge oder Termin weicht ab; Reservierung eines Verkaufsauftrags ist betroffen | Projektleiter und Einkaeufer informieren, Entscheidung treffen | Verantwortliche informiert; Folgehandlung umgesetzt oder angestossen | REG-EK-008-004, REG-EK-008-006 | nein |
| var5 | Entscheidung Anpassung | Einkaeufer akzeptiert Anpassung | Bestellung in Navision anpassen | Bestellung angepasst | REG-EK-008-007 | nein |
| var6 | Entscheidung Storno | Einkaeufer entscheidet gegen Fortfuehrung | Bestellung stornieren | Bestellung storniert | REG-EK-008-008 | nein |
| var7 | Entscheidung Klaerung | Einkaeufer will mit Lieferant klaeren | Lieferant kontaktieren | Klaerung laeuft | REG-EK-008-009 | nein |

## Prozessregeln
- Prozessregeldatei: `prozessinventur/regeln/prozessregeln/einkauf/EK-008-regeln.md`
- Regel-IDs: REG-EK-008-001, REG-EK-008-002, REG-EK-008-003, REG-EK-008-004, REG-EK-008-005, REG-EK-008-006, REG-EK-008-007, REG-EK-008-008, REG-EK-008-009

## Uebergreifende Regeln
- Regel-IDs: offen

## BPMN-Notation

### BPMN-Elemente
| id | typ | name | lane | regel_refs | beschreibung |
|---|---|---|---|---|---|
| start | startEvent | AB-Mail liegt vor | Einkaeuferin AB-Pflege | REG-EK-008-001 | Lieferant sendet Auftragsbestaetigung per Mail |
| t1 | userTask | AB-Mail sichten | Einkaeuferin AB-Pflege | REG-EK-008-001 | AB-Nummer, Termin, Menge und Preis erkennen |
| t2 | userTask | AB mit Bestellung vergleichen | Einkaeuferin AB-Pflege | REG-EK-008-002 | AB-Daten gegen offene Bestellung in Navision pruefen |
| gw1 | exclusiveGateway | AB relevant abweichend? | Einkaeuferin AB-Pflege | REG-EK-008-002 | Entscheidung ueber Normalpflege oder Abweichungspfad |
| t3 | userTask | AB-Daten in Navision pflegen | Einkaeuferin AB-Pflege | REG-EK-008-003 | AB-Nummer und Liefertermin eintragen |
| end_ok | endEvent | AB gepflegt | Einkaeuferin AB-Pflege | REG-EK-008-003 | AB-Daten stehen in Navision |
| gw2 | exclusiveGateway | Reservierung betroffen? | Einkaeuferin AB-Pflege | REG-EK-008-004, REG-EK-008-005 | Entscheidung ueber Informationsweg |
| t4 | userTask | Produktionsleiter/Projektleiter und Einkaeufer informieren | Einkaeuferin AB-Pflege | REG-EK-008-004 | Bei Fertigungsauftrag Produktionsleiter informieren, bei Verkaufsauftrag Projektleiter; zusaetzlich immer Einkaeufer informieren |
| t5 | userTask | Einkaeufer informieren | Einkaeuferin AB-Pflege | REG-EK-008-005 | Preis-, Mengen- oder Terminabweichung ohne betroffene Reservierung an verantwortlichen Einkaeufer geben |
| t6 | userTask | Abweichung entscheiden | Verantwortlicher Einkaeufer | REG-EK-008-006 | Einkaeufer entscheidet frei ueber weitere Behandlung |
| gw4 | exclusiveGateway | Folgehandlung? | Verantwortlicher Einkaeufer | REG-EK-008-006, REG-EK-008-007, REG-EK-008-008, REG-EK-008-009 | Entscheidung Anpassung, Storno oder Klaerung |
| t7 | userTask | Bestellung anpassen | Verantwortlicher Einkaeufer | REG-EK-008-007 | Bestellung in Navision anpassen |
| end_adjust | endEvent | Bestellung angepasst | Verantwortlicher Einkaeufer | REG-EK-008-007 | Anpassung ist in Navision sichtbar |
| t8 | userTask | Bestellung stornieren | Verantwortlicher Einkaeufer | REG-EK-008-008 | Bestellung in Navision stornieren |
| end_storno | endEvent | Bestellung storniert | Verantwortlicher Einkaeufer | REG-EK-008-008 | Storno ist in Navision sichtbar |
| t9 | userTask | Lieferant klaeren | Verantwortlicher Einkaeufer | REG-EK-008-009 | Abweichung mit Lieferant klaeren |
| end_clarify | endEvent | Klaerung mit Lieferant laeuft | Verantwortlicher Einkaeufer | REG-EK-008-009 | Entscheidung wird nach Klaerung fortgesetzt oder in Navision umgesetzt |

### BPMN-Flows
| id | von | nach | label | bedingung |
|---|---|---|---|---|
| f1 | start | t1 |  |  |
| f2 | t1 | t2 |  |  |
| f3 | t2 | gw1 |  |  |
| f4 | gw1 | t3 | nein | AB entspricht Bestellung oder nur nicht relevante Abweichung |
| f5 | t3 | end_ok |  |  |
| f6 | gw1 | gw2 | ja | Preis, Menge oder Termin weicht ab |
| f7 | gw2 | t4 | ja | Reservierung betroffen |
| f8 | gw2 | t5 | nein | keine Reservierung betroffen |
| f9 | t4 | t6 |  | Verantwortliche informiert |
| f10 | t5 | t6 |  | Einkaeufer informiert |
| f11 | t6 | gw4 |  |  |
| f12 | gw4 | t7 | Anpassung | Bestellung wird angepasst |
| f13 | t7 | end_adjust |  |  |
| f14 | gw4 | t8 | Storno | Bestellung wird storniert |
| f15 | t8 | end_storno |  |  |
| f16 | gw4 | t9 | Klaerung | Lieferant wird kontaktiert |
| f17 | t9 | end_clarify |  |  |

## BPMN-XML optional
```bpmn-xml
<!-- Wird aus der BPMN-MD-Notation erzeugt. -->
```

## Zeichnungspruefung
- XML erzeugt am: 2026-06-15
- XML-Art: anzeigeunabhaengige BPMN-Modell-XML ohne verbindliche Diagramm-Koordinaten
- XML-Datei: `prozessinventur/bpmn/xml/einkauf/EK-008-auftragsbestaetigung-pflegen.bpmn`
- XML-Projektpruefung: bestanden am 2026-06-15 mit `scripts/validate_bpmn_xml.py`
- BPMN-Tool-Konformitaet Modell-XML: bestanden am 2026-06-15 durch Import mit `bpmn-moddle`, 0 Warnungen, 1 Prozess, 0 Diagramme
- BPMN-Layout-XML erzeugt und optimiert am: 2026-06-15
- Layout-XML-Datei: `prozessinventur/bpmn/layout_xml/einkauf/EK-008-auftragsbestaetigung-pflegen-layout.bpmn`
- Layout-XML-Projektpruefung: bestanden am 2026-06-15 mit `scripts/validate_bpmn_xml.py`
- Optikpruefung nach `$bpmn-optik-pruefer`: bestanden am 2026-06-15, Score 10.0/10; Qualitaets-Gate 9,5 erreicht
- Optikbericht: `reports/bpmn-optik/EK-008-auftragsbestaetigung-pflegen-layout.visual.md`
- Optik-Abschlussbericht: `reports/bpmn-optik/EK-008-auftragsbestaetigung-pflegen-layout.abschluss.md`
- PDF-Ansicht Layout-XML: `prozessinventur/bpmn/zeichnungen/einkauf/EK-008-auftragsbestaetigung-pflegen-layout-95.pdf`
- SVG-Vorschau Layout-XML: `reports/bpmn-optik/EK-008-auftragsbestaetigung-pflegen-layout.svg`
- Werkzeug / Import: `bpmn-moddle`
- Import erfolgreich: ja; Modell-XML 0 Warnungen, 1 Prozess, 0 Diagramme; Layout-XML 0 Warnungen, 1 Prozess, 1 Diagramm
- Zeichnung fachlich geprueft durch: offen
- Offene Diagrammprobleme: keine statischen Layoutprobleme; fachliche Beispielvalidierung offen

## Offene Fragen
- Konkretes Beispiel fuer Validierung noch offen.
- Welche Mindestangaben machen eine AB fuer die Pflege in Navision ausreichend?
- Detailregeln zur Akzeptanz / Ablehnung von Preis-, Mengen- oder Terminabweichungen werden spaeter in der Regeldatenbank ausgearbeitet.

## Prozess- und Regel-Gate
- Geprueft am: 2026-06-15
- Ergebnis Prozess-Gate: bestanden fuer Arbeitsstand EK-008
- Ergebnis Regel-Gate: bestanden fuer entscheidungsrelevante EK-008-Regeln auf Mindestniveau
- Begruendung: Start, Ende, Rollen, Aktivitaeten, Gateways, Varianten/Ausnahmen, Folgeprozesse und sichtbare Entscheidungen sind ausreichend beschrieben.
- Einschraenkung: Detailregeldatenbank wird erst nach Erstellung aller vorgesehenen Zeichnungen ausgearbeitet.

## Abnahmekriterien
- [x] Definition als vorlaeufiger Arbeitsstand erstellt
- [x] Definition fachlich ausreichend fuer Arbeitsstand bestaetigt
- [x] Regeln je Entscheidung ausreichend erfasst oder bewusst als nicht relevant markiert
- [x] BPMN-MD-Notation vorbereitet
- [x] BPMN-XML erzeugt
- [x] BPMN-XML gegen Projekt-Basisregeln geprueft
- [x] BPMN-Tool-Konformitaet geprueft
- [x] BPMN-Layout-XML mit BPMN-DI erzeugt
- [x] BPMN-Optikpruefung 9,5/10 nach `$bpmn-optik-pruefer` bestanden
