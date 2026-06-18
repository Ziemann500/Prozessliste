---
id: EK-006
abteilung: Einkauf
prozessname: "Bestellung erzeugen und ausloesen"
quelle_inventur: "prozessinventur/abteilungen/einkauf/prozesse/EK-006-bestellung-erzeugen-ausloesen.md"
inventur_status: beschrieben
definition_status: fachlich_geprueft
regel_status: ausreichend_fuer_bpmn_gate
bpmn_status: layout_xml_95_toolimport_bestanden
interviewer: ""
fachlicher_owner: "Einkaeufer / Einkaufsleiter"
letzte_aktualisierung: 2026-06-15
---

# Bestellung erzeugen und ausloesen - Prozessdefinition

## Hinweis
Diese Datei ist aus der Inventurquelle in eine BPMN-faehige Prozessdefinition ueberfuehrt.
Die Detailregeldatenbank wird erst nach Erstellung aller vorgesehenen Zeichnungen ausgearbeitet.
Fuer BPMN sind hier nur die sichtbaren Entscheidungen und ihre Regelverweise dokumentiert.

## Interviewstand
- Status: aus Inventur fachlich abgeleitet und fuer BPMN-Mindestniveau vorbereitet
- Letzte Interviewfrage: Warum wird ueberwiegend manuell angelegt statt aus dem Bestellvorschlag erzeugt?
- Naechste beste Frage: Soll aus EK-006 jetzt die anzeigeunabhaengige BPMN-Modell-XML erzeugt werden?
- Offene Muss-Fragen: keine zentrale Muss-Frage fuer BPMN-Mindestniveau bekannt

## Kurzdefinition
- Zweck: Aus der Lieferanten- und Mengenentscheidung wird eine Bestellung in Navision erzeugt und an den Lieferanten versendet.
- Startpunkt / Start-Event: Lieferant und Menge sind aus EK-005 festgelegt.
- Endpunkt(e) / End-Event(s): Bestellung ist an den Lieferanten versendet oder Versand wartet auf GL-Freigabe.
- Ergebnis / fachlicher Output: Angelegte und versendete Bestellung in Navision.
- In Scope: Bestellung aus Bestellvorschlag oder manuell anlegen, ggf. Liefertermine aufteilen, GL-Freigabe einholen, Bestellung per Mail versenden.
- Out of Scope: Auftragsbestaetigung, Terminverfolgung, Reklamation, Sonderbestellung ueber CWA.

## BPMN-Abgrenzung
- Prozessgrenze Start: EK-005 hat Lieferant und Menge bzw. Teilmengen festgelegt.
- Prozessgrenze Ende: Bestellung ist per Mail versendet; Folgeprozess EK-008 kann bei Auftragsbestaetigung starten.
- Vorprozess(e): EK-005 Angebote auswerten und Lieferant auswaehlen.
- Folgeprozess(e): EK-008 Auftragsbestaetigung pflegen; EK-010 Lieferanmahnungen spaeter bei Terminverzug.
- Externe Pools / Partner: Lieferant als Empfaenger der Bestellung; Geschaeftsleitung bei Freigabe.
- Nachrichtenfluesse: Freigabe per Mail oder Unterschrift; Bestellung per Mail an Lieferant.

## Rollen und Lanes
| Lane/Rolle | Verantwortung im Prozess | Owner? | Bemerkung |
|---|---|---|---|
| Einkaeufer | Legt Bestellung an, prueft Konditionsdaten, loest Versand aus | ja | operative Hauptrolle |
| Einkaufsleiter | Entscheidet bzw. steuert Freigabefall und Sonderfaelle | ja | fachlicher Owner gemeinsam mit Einkauf |
| Geschaeftsleitung | Gibt Grossbestellungen oder Einzelfaelle frei | nein | Freigabe ausserhalb Navision |
| Systemroutine | Versendet eine oder mehrere Bestellungen per Custom-Mailroutine | nein | Navision / Custom-Routine |

## Aktivitaeten
| ID | Aktivitaet | Lane/Rolle | Input | Output | Regel-Refs | Offen? |
|---|---|---|---|---|---|---|
| t1 | Bestellgrundlage pruefen | Einkaeufer | Lieferant, Menge, Preis, Liefertermin, Konditionsdaten | bestellbereite Grundlage | REG-EK-006-001 | nein |
| t2 | Erzeugungsweg festlegen | Einkaeufer | Bestellvorschlagsposition, manueller Bedarf | Erzeugungsweg entschieden | REG-EK-006-002 | nein |
| t3 | Bestellung aus Bestellvorschlag erzeugen | Einkaeufer | gefilterte Positionen je Lieferant | Bestellung in Navision | REG-EK-006-003 | nein |
| t4 | Bestellung manuell anlegen | Einkaeufer | Lieferant, Artikel, Menge, Preis, Liefertermin | Bestellung in Navision | REG-EK-006-004 | nein |
| t5 | Liefertermine aufteilen | Einkaeufer | Bestellmenge, Terminbedarf | Bestellung mit mehreren Lieferterminen | REG-EK-006-005 | nein |
| t6 | Kritische Konditionsdaten pruefen | Einkaeufer | Zahlungsbedingungen, Lieferbedingungen, Frachtkosten, Mindestbestellwert | Daten bestaetigt oder Pflegebedarf erkannt | REG-EK-006-006 | nein |
| t7 | GL-Freigabe einholen | Einkaufsleiter / Geschaeftsleitung | Bestellwert, Einzelfallentscheidung | Freigabe oder Warten auf Freigabe | REG-EK-006-007 | nein |
| t8 | Bestellung per Mail versenden | Systemroutine | freigegebene Bestellung, Mailroutine | Bestellung an Lieferant versendet | REG-EK-006-008 | nein |

## Entscheidungen und Gateways
| Gateway-ID | Entscheidungsfrage | Lane/Rolle | Regel-Refs | Ausgaenge | Offen? |
|---|---|---|---|---|---|
| gw1 | Bestellung aus Bestellvorschlag erzeugen? | Einkaeufer | REG-EK-006-002 | ja -> aus Bestellvorschlag erzeugen; nein -> manuell anlegen | nein |
| gw2 | Liefertermine aufteilen? | Einkaeufer | REG-EK-006-005 | ja -> Liefertermine aufteilen; nein -> Konditionsdaten pruefen | nein |
| gw3 | Kritische Konditionsdaten pflegen? | Einkaeufer | REG-EK-006-006 | ja -> Stammdatenpflege anstossen; nein -> Freigabe pruefen | nein |
| gw4 | GL-Freigabe erforderlich? | Einkaufsleiter | REG-EK-006-007 | ja -> GL-Freigabe einholen; nein -> Bestellung versenden | nein |
| gw5 | Freigabe erteilt? | Geschaeftsleitung | REG-EK-006-007 | ja -> Bestellung versenden; nein -> Versand wartet | nein |

## Datenobjekte, Systeme und Nachrichten
| Typ | Name | Verwendung | Quelle | Empfaenger | Kritisch fuer BPMN? |
|---|---|---|---|---|---|
| System | Navision Bestellvorschlag | Erzeugung aus Bestellvorschlag | EK-005 / Navision | Einkauf | ja |
| System | Navision Bestellung | Anlage der Bestellung | Einkauf | Lieferant / Folgeprozesse | ja |
| System | Custom Mail-Routine | Versand einer oder mehrerer Bestellungen | Navision | Lieferant | ja |
| Datenobjekt | Lieferant und Menge | Startinput aus EK-005 | EK-005 | EK-006 | ja |
| Datenobjekt | Preis und Liefertermin | Bestellinhalt | EK-005 / Preisdatenbank | Bestellung | ja |
| Datenobjekt | Konditionsdaten | Zahlungsbedingungen, Lieferbedingungen, Frachtkosten, Mindestbestellwert | Lieferantenstamm | Einkauf | ja |
| Nachricht | GL-Freigabe | Freigabe per Mail oder Unterschrift | Geschaeftsleitung | Einkauf | ja |
| Nachricht | Bestellung per Mail | Bestellung an Lieferant | Custom Mail-Routine | Lieferant | ja |

## Varianten, Ausnahmen und Eskalationen
| ID | Fall | Trigger | Ablaufpfad | Endzustand | Regel-Refs | Offen? |
|---|---|---|---|---|---|---|
| var1 | Bestellung aus Bestellvorschlag | Position ist aus Bestellvorschlag bestellbar | nach Lieferant filtern und Bestellung erzeugen | Bestellung angelegt | REG-EK-006-003 | nein |
| var2 | Bestellung manuell anlegen | Bestellung wird nicht aus Bestellvorschlag erzeugt | Bestellung manuell in Navision anlegen | Bestellung angelegt | REG-EK-006-004 | nein |
| var3 | Mehrere Liefertermine | Menge soll auf mehrere Termine verteilt werden | Liefertermine in Bestellung aufteilen | Bestellung mit Terminaufteilung | REG-EK-006-005 | nein |
| ex1 | GL-Freigabe erforderlich | Bestellwert ca. 50.000 EUR oder Einzelfall | Freigabe per Mail oder Unterschrift einholen | Bestellung darf versendet werden oder wartet | REG-EK-006-007 | nein |
| ex2 | Freigabe steht aus | GL-Freigabe noch nicht erteilt | Versand wird verzögert | Bestellung wartet auf Freigabe | REG-EK-006-007 | nein |
| ex3 | Kritische Konditionsdaten fehlen | Daten fallen bei Bestellanlage auf | Daten nachtragen bzw. Pflege anstossen | Bestellung kann mit gepflegten Daten fortgesetzt werden | REG-EK-006-006 | nein |
| var4 | Elektronik / Brokerbezug | Elektronische Bauteile oder Brokerfall | Beschaffungsregel aus EK-033 beachten | Bestellung bleibt fachlich zulaessig | REG-EK-006-009 | nein |

## Prozessregeln
- Prozessregeldatei: `prozessinventur/regeln/prozessregeln/einkauf/EK-006-regeln.md`
- Regel-IDs: REG-EK-006-001, REG-EK-006-002, REG-EK-006-003, REG-EK-006-004, REG-EK-006-005, REG-EK-006-006, REG-EK-006-007, REG-EK-006-008, REG-EK-006-009

## Uebergreifende Regeln
- Regel-IDs: offen

## BPMN-Notation

### BPMN-Elemente
| id | typ | name | lane | regel_refs | beschreibung |
|---|---|---|---|---|---|
| start | startEvent | Lieferant und Menge festgelegt | Einkaeufer |  | Ergebnis aus EK-005 |
| t1 | userTask | Bestellgrundlage pruefen | Einkaeufer | REG-EK-006-001 | Lieferant, Menge, Preis, Termin und Konditionen sichten |
| t2 | userTask | Erzeugungsweg festlegen | Einkaeufer | REG-EK-006-002 | aus Bestellvorschlag oder manuell |
| gw1 | exclusiveGateway | Aus Bestellvorschlag erzeugen? | Einkaeufer | REG-EK-006-002 | Erzeugungsweg |
| t3 | userTask | Bestellung aus Bestellvorschlag erzeugen | Einkaeufer | REG-EK-006-003 | Positionen je Lieferant filtern und erzeugen |
| t4 | userTask | Bestellung manuell anlegen | Einkaeufer | REG-EK-006-004 | Bestellung in Navision anlegen |
| gw2 | exclusiveGateway | Liefertermine aufteilen? | Einkaeufer | REG-EK-006-005 | Terminaufteilung ja/nein |
| t5 | userTask | Liefertermine aufteilen | Einkaeufer | REG-EK-006-005 | Menge auf mehrere Liefertermine verteilen |
| t6 | userTask | Konditionsdaten pruefen | Einkaeufer | REG-EK-006-006 | Zahlungsbedingungen, Lieferbedingungen, Frachtkosten, Mindestbestellwert |
| gw3 | exclusiveGateway | Konditionsdaten pflegen? | Einkaeufer | REG-EK-006-006 | Pflegebedarf ja/nein |
| t6a | userTask | Konditionsdaten nachpflegen | Einkaeufer | REG-EK-006-006 | Schnittstelle Lieferantenstamm |
| gw4 | exclusiveGateway | GL-Freigabe erforderlich? | Einkaufsleiter | REG-EK-006-007 | Schwelle ca. 50.000 EUR oder Einzelfall |
| t7 | userTask | GL-Freigabe einholen | Einkaufsleiter / Geschaeftsleitung | REG-EK-006-007 | Mail oder Unterschrift, kein Navision-Eintrag |
| gw5 | exclusiveGateway | Freigabe erteilt? | Geschaeftsleitung | REG-EK-006-007 | Freigabe ja/nein |
| t8 | sendTask | Bestellung per Mail versenden | Systemroutine | REG-EK-006-008 | eine oder mehrere Bestellungen |
| end_ok | endEvent | Bestellung versendet | Systemroutine |  | Folgeprozess EK-008 |
| end_wait | endEvent | Bestellung wartet auf Freigabe | Einkaufsleiter / Geschaeftsleitung | REG-EK-006-007 | Versand verzoegert |

### BPMN-Flows
| id | von | nach | label | bedingung |
|---|---|---|---|---|
| f1 | start | t1 |  |  |
| f2 | t1 | t2 |  |  |
| f3 | t2 | gw1 |  |  |
| f4 | gw1 | t3 | ja | aus Bestellvorschlag erzeugen |
| f5 | gw1 | t4 | nein | manuell anlegen |
| f6 | t3 | gw2 |  |  |
| f7 | t4 | gw2 |  |  |
| f8 | gw2 | t5 | ja | Liefertermine aufteilen |
| f9 | gw2 | t6 | nein | keine Terminaufteilung |
| f10 | t5 | t6 |  |  |
| f11 | t6 | gw3 |  |  |
| f12 | gw3 | t6a | ja | Konditionsdaten fehlen oder sind zu pflegen |
| f13 | t6a | gw4 |  |  |
| f14 | gw3 | gw4 | nein | keine Pflege notwendig |
| f15 | gw4 | t7 | ja | GL-Freigabe erforderlich |
| f16 | gw4 | t8 | nein | keine GL-Freigabe erforderlich |
| f17 | t7 | gw5 |  |  |
| f18 | gw5 | t8 | ja | Freigabe erteilt |
| f19 | gw5 | end_wait | nein | Freigabe steht aus |
| f20 | t8 | end_ok |  |  |

## BPMN-XML optional
```bpmn-xml
<!-- Wird aus der BPMN-MD-Notation erzeugt. -->
```

- XML erzeugt am: 2026-06-15
- XML-Art: anzeigeunabhaengige BPMN-Modell-XML ohne verbindliche Diagramm-Koordinaten
- XML-Datei: `prozessinventur/bpmn/xml/einkauf/EK-006-bestellung-erzeugen-und-ausloesen.bpmn`
- XML-Projektpruefung: bestanden am 2026-06-15 mit `scripts/validate_bpmn_xml.py`
- BPMN-Tool-Konformitaet Modell-XML: bestanden am 2026-06-15 durch Import mit `bpmn-moddle`, 0 Warnungen, 1 Prozess, 0 Diagramme
- BPMN-Layout-XML erzeugt und optimiert am: 2026-06-15
- Layout-XML-Datei: `prozessinventur/bpmn/layout_xml/einkauf/EK-006-bestellung-erzeugen-und-ausloesen-layout.bpmn`
- Layout-XML-Projektpruefung: bestanden am 2026-06-15 mit `scripts/validate_bpmn_xml.py`
- Optikpruefung nach `$bpmn-optik-pruefer`: bestanden am 2026-06-15, Score 9.6/10; Qualitaets-Gate 9,5 erreicht
- Optikbericht: `reports/bpmn-optik/EK-006-bestellung-erzeugen-und-ausloesen-layout.visual.md`
- Optik-Abschlussbericht: `reports/bpmn-optik/EK-006-bestellung-erzeugen-und-ausloesen-layout.abschluss.md`
- PDF-Ansicht Layout-XML: `prozessinventur/bpmn/zeichnungen/einkauf/EK-006-bestellung-erzeugen-und-ausloesen-layout-95.pdf`
- SVG-Vorschau Layout-XML: `reports/bpmn-optik/EK-006-bestellung-erzeugen-und-ausloesen-layout.svg`
- Werkzeug / Import: `bpmn-moddle`
- Import erfolgreich: ja; Modell-XML 0 Warnungen, 1 Prozess, 0 Diagramme; Layout-XML 0 Warnungen, 1 Prozess, 1 Diagramm
- Zeichnung fachlich geprueft durch: offen
- Offene Diagrammprobleme: Nur Warnung `large_canvas`; 9,5-Gate ist erreicht.

## Offene Fragen
- Warum wird ueberwiegend manuell angelegt statt aus dem Bestellvorschlag erzeugt?
- Gibt es eine definierte Reaktionszeit fuer GL-Freigaben?
- Gibt es nach dem Versand einen Statuswechsel in Navision?
- Konkretes Beispiel fuer Validierung noch offen.
- Detailregeln zu Freigabe, Einzelfallentscheid, Terminaufteilung und Konditionsdaten werden spaeter in der Regeldatenbank ausgearbeitet.

## Prozess- und Regel-Gate
- Geprueft am: 2026-06-15
- Ergebnis Prozess-Gate: bestanden fuer Arbeitsstand EK-006
- Ergebnis Regel-Gate: bestanden fuer entscheidungsrelevante EK-006-Regeln auf Mindestniveau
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
