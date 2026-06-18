---
id: EK-001
abteilung: Einkauf / Materialwirtschaft
prozessname: "Bestellvorschlag aus Planungslauf-Output erzeugen"
quelle_inventur: "prozessinventur/abteilungen/einkauf/prozesse/EK-001-bestellvorschlag-generieren.md"
inventur_status: beschrieben
definition_status: vorlaeufig_definiert
regel_status: vorlaeufig_angelegt
bpmn_status: layout_xml_95_toolimport_bestanden
interviewer: ""
fachlicher_owner: "Einkauf / Materialwirtschaft"
letzte_aktualisierung: 2026-06-14
---

# Bestellvorschlag aus Planungslauf-Output erzeugen - Prozessdefinition

## Hinweis
Diese Datei ist ein vorlaeufiger BPMN-faehiger Arbeitsstand aus der Inventurquelle.
Sie dient dazu, EK-001 als anzeigeunabhaengige BPMN-Modell-XML und als separate Lesedarstellung zu erzeugen.
Die fachliche Validierung am konkreten Beispiel steht noch aus.

## Interviewstand
- Status: vorlaeufig aus Inventur abgeleitet
- Letzte Interviewfrage: Was passiert, wenn ein Bedarf faelschlich in einem anderen Bestellvorschlag liegt oder dort geloescht wurde?
- Naechste beste Frage: Wie wird erkannt und korrigiert, wenn ein Bedarf wegen eines anderen Bestellvorschlags nicht mehr sichtbar ist?
- Offene Muss-Fragen: Fehlerfall mehrfacher Bestellvorschlaege, konkreter Referenzfall, fachliche Pruefung der BPMN-Zeichnung

## Kurzdefinition
- Zweck: In Navision wird ein bearbeitbarer Bestellvorschlag erzeugt, der neue noch nicht zugeordnete Bedarfe aus dem Planungslauf sichtbar macht.
- Startpunkt / Start-Event: Bestellvorschlag wird in Navision geoeffnet bzw. erzeugt.
- Endpunkt(e) / End-Event(s): Bedarf ist im aktuellen Bestellvorschlag sichtbar oder wird nicht erneut angezeigt, weil er bereits in einem anderen Bestellvorschlag enthalten ist.
- Ergebnis / fachlicher Output: Bestellvorschlag mit noch nicht anderweitig enthaltenen Bedarfen und Bedarfsspalten 0M bis 6M sowie Allzeitbedarf.
- In Scope: Uebernahme des Outputs aus MW-001, Anzeige der Bedarfe im Bestellvorschlag, Abgrenzung gegen andere bereits vorhandene Bestellvorschlaege.
- Out of Scope: Nachtlicher Planungslauf, Bewertung der Bedarfe, Mengenentscheidung, Anfrage, Bestellungsausloesung.

## BPMN-Abgrenzung
- Prozessgrenze Start: Bestellvorschlag wird in Navision geoeffnet bzw. erzeugt.
- Prozessgrenze Ende: Bestellvorschlag ist mit anzeigbaren Bedarfen bereit oder ein Bedarf wird wegen vorhandener Zuordnung nicht erneut angezeigt.
- Vorprozess(e): MW-001 Planungslauf durchfuehren.
- Folgeprozess(e): EK-002 Bedarfe verteilen, EK-003 Einkaufsmenge festlegen.
- Externe Pools / Partner: keine.
- Nachrichtenfluesse: keine externen Nachrichtenfluesse.

## Rollen und Lanes
| Lane/Rolle | Verantwortung im Prozess | Owner? | Bemerkung |
|---|---|---|---|
| Einkauf / Materialwirtschaft | Fachliche Verantwortung fuer das Oeffnen/Erzeugen des Bestellvorschlags und die Weiterarbeit mit den angezeigten Bedarfen | ja | Navision fuehrt Filter- und Anzeigelogik technisch aus |

## Aktivitaeten
| ID | Aktivitaet | Lane/Rolle | Input | Output | Regel-Refs | Offen? |
|---|---|---|---|---|---|---|
| t1 | Bestellvorschlag oeffnen oder erzeugen | Einkauf / Materialwirtschaft | Bedarfsergebnis aus MW-001 | Bestellvorschlag ist gestartet |  | nein |
| t2 | Bedarfsergebnis aus Planungslauf uebernehmen | Einkauf / Materialwirtschaft | Bedarfsergebnis mit 0M bis 6M und Allzeitbedarf | zu pruefende Bedarfe |  | nein |
| t3 | Vorhandene Bestellvorschlaege pruefen | Einkauf / Materialwirtschaft | zu pruefende Bedarfe, vorhandene Bestellvorschlaege | Ergebnis Nummernabgleich | REG-EK-001-001 | nein |
| t4 | Bedarf im aktuellen Bestellvorschlag anzeigen | Einkauf / Materialwirtschaft | Bedarf ist noch in keinem anderen Bestellvorschlag enthalten | sichtbarer Bedarf im aktuellen Bestellvorschlag | REG-EK-001-001 | nein |
| t5 | Bedarfsspalten bereitstellen | Einkauf / Materialwirtschaft | sichtbarer Bedarf | Spalten 0M bis 6M und Allzeitbedarf im Bestellvorschlag | REG-EK-001-002 | nein |

## Entscheidungen und Gateways
| Gateway-ID | Entscheidungsfrage | Lane/Rolle | Regel-Refs | Ausgaenge | Offen? |
|---|---|---|---|---|---|
| gw1 | Bedarf bereits in anderem Bestellvorschlag enthalten? | Einkauf / Materialwirtschaft | REG-EK-001-001 | ja -> Bedarf nicht erneut anzeigen; nein -> Bedarf im aktuellen Bestellvorschlag anzeigen | nein |

## Datenobjekte, Systeme und Nachrichten
| Typ | Name | Verwendung | Quelle | Empfaenger | Kritisch fuer BPMN? |
|---|---|---|---|---|---|
| System | Navision Bestellvorschlag custom | Oeffnen, Erzeugen und Anzeigen des Bestellvorschlags | Navision | Einkauf / Materialwirtschaft | ja |
| Datenobjekt | Bedarfsergebnis aus MW-001 | Input fuer den Bestellvorschlag | MW-001 | EK-001 | ja |
| Datenobjekt | Bedarfsnummer / Positionsnummer | Eindeutiger Abgleich gegen andere Bestellvorschlaege | Navision | EK-001 | ja |
| Datenobjekt | vorhandene Bestellvorschlaege | Ausschluss bereits enthaltener Bedarfe | Navision | EK-001 | ja |
| Datenobjekt | Bedarfsspalten 0M bis 6M und Allzeitbedarf | zeitliche Bedarfssicht im Bestellvorschlag | MW-001 | EK-002 / EK-003 | ja |

## Varianten, Ausnahmen und Eskalationen
| ID | Fall | Trigger | Ablaufpfad | Endzustand | Regel-Refs | Offen? |
|---|---|---|---|---|---|---|
| var1 | Mehrere Bestellvorschlaege existieren parallel | mehrere Bestellvorschlaege sind in Navision vorhanden | Nummernabgleich verhindert doppelte Anzeige | Bedarf erscheint nur in einem Bestellvorschlag | REG-EK-001-001 | nein |
| ex1 | Bedarf faelschlich in anderem Bestellvorschlag oder dort geloescht | Bedarf ist im aktuellen Bestellvorschlag nicht sichtbar, obwohl er bearbeitet werden muesste | offen | offen | REG-EK-001-001 | ja |

## Prozessregeln
- Prozessregeldatei: `prozessinventur/regeln/prozessregeln/einkauf/EK-001-regeln.md`
- Regel-IDs: REG-EK-001-001, REG-EK-001-002

## Uebergreifende Regeln
- Regel-IDs: offen

## BPMN-Notation

### BPMN-Elemente
| id | typ | name | lane | regel_refs | beschreibung |
|---|---|---|---|---|---|
| start | startEvent | Bestellvorschlag wird geoeffnet oder erzeugt | Einkauf / Materialwirtschaft |  | Start in Navision |
| t1 | userTask | Bestellvorschlag oeffnen oder erzeugen | Einkauf / Materialwirtschaft |  | Benutzer startet die Sicht in Navision |
| t2 | serviceTask | Bedarfsergebnis aus Planungslauf uebernehmen | Einkauf / Materialwirtschaft |  | System uebernimmt Output aus MW-001 |
| t3 | businessRuleTask | Vorhandene Bestellvorschlaege pruefen | Einkauf / Materialwirtschaft | REG-EK-001-001 | Nummernabgleich gegen vorhandene Bestellvorschlaege |
| gw1 | exclusiveGateway | Bedarf bereits in anderem Bestellvorschlag enthalten? | Einkauf / Materialwirtschaft | REG-EK-001-001 | Filterentscheidung |
| t4 | serviceTask | Bedarf im aktuellen Bestellvorschlag anzeigen | Einkauf / Materialwirtschaft | REG-EK-001-001 | nur noch nicht anderweitig enthaltene Bedarfe |
| t5 | serviceTask | Bedarfsspalten bereitstellen | Einkauf / Materialwirtschaft | REG-EK-001-002 | 0M bis 6M und Allzeitbedarf |
| end_ok | endEvent | Bedarf ist im Bestellvorschlag sichtbar | Einkauf / Materialwirtschaft |  | Folgeprozesse EK-002/EK-003 koennen starten |
| end_skip | endEvent | Bedarf wird nicht erneut angezeigt | Einkauf / Materialwirtschaft |  | Bedarf ist bereits in anderem Bestellvorschlag enthalten |

### BPMN-Flows
| id | von | nach | label | bedingung |
|---|---|---|---|---|
| f1 | start | t1 |  |  |
| f2 | t1 | t2 |  |  |
| f3 | t2 | t3 |  |  |
| f4 | t3 | gw1 |  |  |
| f5 | gw1 | end_skip | ja | Bedarf ist bereits in anderem Bestellvorschlag enthalten |
| f6 | gw1 | t4 | nein | Bedarf ist noch in keinem anderen Bestellvorschlag enthalten |
| f7 | t4 | t5 |  |  |
| f8 | t5 | end_ok |  |  |

## BPMN-XML optional
```bpmn-xml
<!-- Wird aus der BPMN-MD-Notation erzeugt. -->
```

## Zeichnungspruefung
- XML erzeugt am: 2026-06-14
- XML-Art: anzeigeunabhaengige BPMN-Modell-XML ohne verbindliche Diagramm-Koordinaten
- XML-Projektpruefung: bestanden am 2026-06-14 mit `scripts/validate_bpmn_xml.py`
- BPMN-Tool-Konformitaet Modell-XML: bestanden am 2026-06-14 durch Import mit `bpmn-moddle`, 0 Warnungen
- Optikpruefung nach `$bpmn-optik-pruefer`: PDF/PNG-Lesedarstellung wurde am 2026-06-14 nach alter 8,0-Regel verbessert, Score 8.1/10. Nach neuer Projektregel ist dies keine Freigabe; erforderlich ist eine separate BPMN-DI-Layout-XML mit mindestens 9,5/10.
- Optikbericht: `reports/bpmn-optik/optikverbesserung-bestehende-diagramme-2026-06-14.md`
- BPMN-Layout-XML erzeugt und optimiert am: 2026-06-14
- Layout-XML-Datei: `prozessinventur/bpmn/layout_xml/einkauf/EK-001-bestellvorschlag-generieren-layout.bpmn`
- Layout-XML-Projektpruefung: bestanden am 2026-06-14 mit `scripts/validate_bpmn_xml.py`
- Optikpruefung Layout-XML nach `$bpmn-optik-pruefer`: bestanden am 2026-06-14, Score 10.0/10; Pfeilanschluesse und No-Gap-Kontakt zu Ereigniskreisen geprueft
- Optikbericht 9,5: `reports/bpmn-optik/EK-001-bestellvorschlag-generieren-layout.no-gap.visual.md`
- PDF-Ansicht Layout-XML: `prozessinventur/bpmn/zeichnungen/einkauf/EK-001-bestellvorschlag-generieren-layout-95.pdf`
- SVG-Vorschau Layout-XML: `reports/bpmn-optik/EK-001-bestellvorschlag-generieren-layout.no-gap.svg`
- PDF aus XML erzeugt am: 2026-06-14
- Lesbare PDF-Datei: `prozessinventur/bpmn/zeichnungen/einkauf/EK-001-bestellvorschlag-generieren-lesbar.pdf`
- Werkzeug / Import: `scripts/render_ek001_xml_clean_pdf.py`
- Import erfolgreich: technisch gerendert, fachliche Pruefung offen
- Zeichnung fachlich geprueft durch: offen
- BPMN-Tool-Konformitaet Layout-XML: bestanden am 2026-06-15 durch Import mit `bpmn-moddle`, 0 Warnungen, 1 Prozess, 1 Diagramm.
- Toolimport-Bericht: `reports/bpmn-optik/toolimport-bpmn-moddle-2026-06-15.md`
- Offene Diagrammprobleme: Die statische DI-Pruefung meldet keine Layoutprobleme; das 9,5-Gate ist erreicht. Fachliche Pruefung der Zeichnung bleibt offen.

## Offene Fragen
- Was passiert, wenn ein Bedarf faelschlich in einem anderen Bestellvorschlag liegt oder dort geloescht wurde?
- Wie wird erkannt und korrigiert, wenn ein Bedarf wegen eines anderen Bestellvorschlags nicht mehr sichtbar ist?
- Gibt es einen konkreten Referenzfall fuer die Validierung?

## Abnahmekriterien
- [x] Definition als vorlaeufiger Arbeitsstand erstellt
- [ ] Definition fachlich vollstaendig validiert
- [ ] Regeln je Entscheidung erfasst oder bewusst als nicht relevant markiert
- [x] BPMN-MD-Notation validiert
- [x] BPMN-XML erzeugt
- [x] BPMN-XML gegen Projekt-Basisregeln geprueft
- [x] BPMN-Tool-Konformitaet geprueft
- [ ] BPMN-Zeichnung importiert und geprueft
- [x] BPMN-Layout-XML mit BPMN-DI erzeugt
- [x] BPMN-Optikpruefung 9,5/10 nach `$bpmn-optik-pruefer` bestanden
- [x] Externer BPMN-Werkzeugimport oder offizielle XSD-Pruefung der Layout-XML dokumentiert
