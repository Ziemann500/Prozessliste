---
id: EK-012
abteilung: Einkauf
prozessname: "Fehlteileliste erstellen und Fehlteile-Meeting durchfuehren"
quelle_inventur: "prozessinventur/abteilungen/einkauf/prozesse/EK-012-fehlteileliste-fehlteile-meeting.md"
inventur_status: beschrieben
definition_status: ausreichend_fuer_bpmn_gate
regel_status: ausreichend_fuer_bpmn_gate
bpmn_status: layout_xml_95_bestanden
interviewer: ""
fachlicher_owner: ""
letzte_aktualisierung: 2026-06-15
---

# Fehlteileliste erstellen und Fehlteile-Meeting durchfuehren - Prozessdefinition

## Hinweis
Diese Datei ist ein fachlich ausreichend geschaerfter Arbeitsstand fuer die BPMN-Erzeugung.
Detailregeln werden spaeter in der Regeldatenbank ergaenzt; fuer die sichtbaren BPMN-Entscheidungen sind die notwendigen Regelverweise vorhanden.
Die Inventurquelle ist `prozessinventur/abteilungen/einkauf/prozesse/EK-012-fehlteileliste-fehlteile-meeting.md`.

## Interviewstand
- Status: ausreichend fuer BPMN-Gate
- Letzte Interviewfrage: Reicht fuer die Zeichnung die abstrakte Systemmeldung `Reservierungsposten vorhanden`?
- Ergebnis: ja; keine Masken- oder Wortlautdokumentation der Meldung erforderlich
- Offene Muss-Fragen fuer BPMN: keine
- Geklaerte Massnahmenprioritaet: Material beschaffen, wo immer moeglich. Erst wenn Materialbeschaffung nicht moeglich ist, werden Termine verschoben: bei Fertigung zuerst Produktion und in der Folge Vertrieb oder Projektierung; bei Handelsware direkt der Verkaufsauftrag.
- Geklaerte Rollenabgrenzung: Fehlteileliste erzeugen und Termine vorziehen werden operativ von der Einkaeuferin durchgefuehrt. Das Fehlteilemeeting wird vom Einkaufsleiter zusammen mit Fertigungsleiter, Leiter Projektierung und Geschaeftsfuehrer durchgefuehrt.
- Geklaerte Zusatzbestellungsrolle: Zusaetzliche Materialbestellungen bzw. Zusatzbestellungen werden vom Einkaufsleiter durchgefuehrt.
- Offene Detailfragen fuer spaetere Regeldatenbank: genaue Datenbasis des Reservierungslaufs, konkrete Pflegeform des EK-010-Massnahmenstands und Detailkriterien, wann Materialbeschaffung als nicht moeglich gilt

## Kurzdefinition
- Zweck: Woechentliches Fehlteilemanagement bewertet kritische Fehlteile und entscheidet bzw. verfolgt Massnahmen. Massnahmen aus EK-010 haben unmittelbaren Einfluss auf die woechentliche Bewertung der Versorgungslage, Prioritaet, Terminlage oder Reservierungslage. Grundprioritaet ist Materialbeschaffung vor Terminverschiebung.
- Startpunkt / Start-Event: woechentlicher Fehlteilemanagement-Zyklus startet und die Fehlteileliste wird erstellt oder aktualisiert
- Endpunkt(e) / End-Event(s): Fehlteilelage und Massnahmenstand sind aktualisiert; je nach Massnahme sind Reservierungen geloescht, Wiederreservierung ermoeglicht oder Verschiebung nach Storno des Reservierungspostens fortsetzbar
- Ergebnis / fachlicher Output: aktualisierte Fehlteilebewertung mit Massnahmenentscheidung bzw. Massnahmenstand einschliesslich Reservierungswirkung
- In Scope: woechentliche Fehlteileliste, Meeting, Beruecksichtigung der EK-010-Massnahmen, Entscheidung und Nachverfolgung der Versorgungslage sowie Reservierungswirkung
- Out of Scope: operative Lieferanmahnung selbst (EK-010)

## BPMN-Abgrenzung
- Prozessgrenze Start: woechentlicher Fehlteilemanagement-Lauf beginnt mit Erstellung oder Aktualisierung der Fehlteileliste
- Prozessgrenze Ende: Massnahmen- und Reservierungswirkung ist fuer das Fehlteilemanagement bewertet oder an den betroffenen Folgeprozess uebergeben
- Vorprozess(e): EK-010 Lieferanmahnungen versenden; Navision-Routine Fehlteileliste; MW-002/MW-003/MW-004 bei Reservierungs-/Fehlteilelage
- Folgeprozess(e): EK-006 Bestellung ausloesen als Neubestellung oder Zusatzbestellung; EK-021 Liefertermin vorziehen; EK-024 Bestellposition stornieren; Produktion/Projektleitung fuer Verschiebung von Fertigungsauftrag oder Verkaufsauftrag
- Externe Pools / Partner: keine externen Pools in dieser Zeichnung; Lieferantenkommunikation bleibt in EK-010
- Nachrichtenfluesse: interne Uebergaben an Einkauf, Materialwirtschaft, Produktion oder Projektleitung werden als Sequenzpfade dargestellt

## Rollen und Lanes
| Lane/Rolle | Verantwortung im Prozess | Owner? | Bemerkung |
|---|---|---|---|
| Einkaeuferin | Fehlteileliste erstellen oder aktualisieren, EK-010-Massnahmen vorbereitend beruecksichtigen, Termine vorziehen bzw. Lieferantenklaerung nach EK-021 durchfuehren | ja | operative Vorbereitung und Versorgungsklaerung |
| Fehlteilemeeting Leitungskreis | Fehlteile im Meeting bewerten und Massnahmenentscheidung festlegen | ja | Einkaufsleiter zusammen mit Fertigungsleiter, Leiter Projektierung und Geschaeftsfuehrer |
| Einkaeuferin / Einkauf | Storno oder Neubestellung umsetzen bzw. anstossen | ja | Einkauf bleibt fuer Versorgung verantwortlich |
| Einkaufsleiter | Zusaetzliche Materialbestellungen bzw. Zusatzbestellungen durchfuehren | ja | konkret geklaerte Rolle fuer Zusatzbestellungen |
| Materialwirtschaft / System | Reservierungslauf bzw. automatische Reservierungswirkung abbilden | nein | Kombination aus MW-002 manuell, MW-003 naechtlich und MW-004 tagsueber automatisch |
| Produktion / Projektleitung | Verschiebung von Fertigungsauftrag oder Verkaufsauftrag versuchen und Reservierungsposten stornieren | nein | dieselbe Person muss den Reservierungsposten stornieren, da sie die Aktion sonst nicht fortsetzen kann |

## Aktivitaeten
| ID | Aktivitaet | Lane/Rolle | Input | Output | Regel-Refs | Offen? |
|---|---|---|---|---|---|---|
| t1 | Fehlteileliste erstellen oder aktualisieren | Einkaeuferin | Navision-Routine, Reservierungs-/Bestelllage | Fehlteileliste fuer woechentliche Besprechung | REG-EK-012-001 | nein |
| t2 | Massnahmen aus EK-010 beruecksichtigen | Einkaeuferin | EK-010-Massnahmenstand | Versorgungslage, Prioritaet, Terminlage oder Reservierungslage fuer das Fehlteilemeeting vorbereitet | REG-EK-012-002 | nein |
| t3 | Reservierungswirkung beruecksichtigen | Einkaeuferin | EK-010-Massnahmenstand, Reservierungslage | Reservierungswirkung fuer Fehlteilbewertung sichtbar | REG-EK-012-004 | nein |
| t4 | Fehlteile im Meeting bewerten | Fehlteilemeeting Leitungskreis | Fehlteileliste, EK-010-Massnahmenstand, Reservierungslage, Artikelart Fertigung/Handelsware | Bewertete Fehlteilelage mit Massnahmenprioritaet | REG-EK-012-003 | nein |
| t5 | Storno und Neubestellung anstossen | Einkaeuferin / Einkauf | Massnahmenentscheidung Storno / Neubestellung | Bestellung storniert oder Neubestellung angestossen | REG-EK-012-005, REG-EK-012-006 | nein |
| t6 | Reservierungslauf kann neu reservieren | Materialwirtschaft / System | Neubestellung nach Storno | Reservierung auf neuer Bestell-/Versorgungslage moeglich | REG-EK-012-006 | nein |
| t7 | Zusatzbestellung durchfuehren | Einkaufsleiter | Massnahmenentscheidung Zusatzbestellung | Zusatzbestellung durch Einkaufsleiter durchgefuehrt oder angestossen | REG-EK-012-006, REG-EK-012-008 | nein |
| t8 | Reservierungslauf kann Zusatzbestellung reservieren | Materialwirtschaft / System | Zusatzbestellung | zusaetzliche Menge kann reserviert werden | REG-EK-012-006 | nein |
| t9 | Verschiebung von Auftrag versuchen | Produktion / Projektleitung | Fertigungsauftrag oder Verkaufsauftrag mit Reservierung | Meldung `Reservierungsposten vorhanden` | REG-EK-012-007 | nein |
| t10 | Reservierungsposten stornieren | Produktion / Projektleitung | Meldung `Reservierungsposten vorhanden` | Reservierungsposten storniert; Reservierung wird sofort geloescht | REG-EK-012-005, REG-EK-012-007 | nein |
| t11 | Verschiebung fortsetzen | Produktion / Projektleitung | stornierter Reservierungsposten | Fertigungsauftrag oder Verkaufsauftrag kann verschoben werden | REG-EK-012-007 | nein |

## Entscheidungen und Gateways
| Gateway-ID | Entscheidungsfrage | Lane/Rolle | Regel-Refs | Ausgaenge | Offen? |
|---|---|---|---|---|---|
| gw1 | Welche Massnahme ist fuer das Fehlteil erforderlich? | Fehlteilemeeting Leitungskreis | REG-EK-012-003 | Material beschaffen -> Storno und Neubestellung oder Zusatzbestellung; wenn nicht moeglich -> FA/VA verschieben bzw. Handelsware-VA verschieben; kein weiterer Handlungsbedarf | nein |

## Datenobjekte, Systeme und Nachrichten
| Typ | Name | Verwendung | Quelle | Empfaenger | Kritisch fuer BPMN? |
|---|---|---|---|---|---|
| System | Navision Fehlteileliste | Grundlage der woechentlichen Fehlteileliste | Navision | Einkaeuferin / Fehlteilemeeting Leitungskreis | ja |
| Datei | Excel-Export Fehlteileliste | Arbeitsliste fuer Meeting | Navision-Export | Fehlteilemanagement-Kreis | ja |
| Datenobjekt | EK-010-Massnahmenstand | zeigt entschiedene oder angestossene Massnahmen aus Lieferanmahnung | EK-010 | Fehlteilemanagement-Kreis | ja |
| Datenobjekt | Reservierungslage | zeigt Reservierungen, Reservierungsbedarf oder Reservierungsaenderungen infolge der Massnahmen | MW-002/MW-003/MW-004 / Navision | Fehlteilemanagement-Kreis | ja |

## Varianten, Ausnahmen und Eskalationen
| ID | Fall | Trigger | Ablaufpfad | Endzustand | Regel-Refs | Offen? |
|---|---|---|---|---|---|---|
| ex1 | EK-010-Massnahme veraendert Fehlteile- oder Reservierungslage | Massnahme wurde in EK-010 entschieden oder angestossen | Fehlteilemanagement bewertet Versorgungslage, Prioritaet, Terminlage oder Reservierungslage neu | Fehlteilelage und Reservierungswirkung aktualisiert | REG-EK-012-002, REG-EK-012-004 | nein |
| ex2 | Storno loescht Reservierungen sofort | Bestellung wird storniert | Reservierungen werden sofort automatisch geloescht; Neubestellung ermoeglicht spaetere Reservierung durch Reservierungslauf | Reservierungen geloescht / Neubestellung kann reserviert werden | REG-EK-012-005, REG-EK-012-006 | nein |
| ex3 | Zusatzbestellung ermoeglicht Reservierung | Zusatzbestellung wird ausgeloest | Reservierungslauf kann auf Basis der Zusatzbestellung reservieren | Reservierung durch Reservierungslauf moeglich | REG-EK-012-006 | nein |
| ex4 | Verschiebung meldet Reservierungsposten und erzwingt vorher Storno | Fertigungsauftrag oder Verkaufsauftrag soll verschoben werden | Verschiebeversuch fuehrt zu Meldung, dass Reservierungsposten vorhanden sind; dieselbe Person muss den Reservierungsposten stornieren, sonst kann sie die Aktion nicht fortsetzen; der Storno loescht die Reservierung sofort automatisch | Reservierungsposten-Meldung erhalten; Reservierungsposten durch dieselbe Person storniert | REG-EK-012-005, REG-EK-012-007 | nein |
| ex5 | Materialbeschaffung nicht moeglich | Fehlteil kann nicht durch Neubestellung, Zusatzbestellung oder andere Beschaffung gedeckt werden | Terminverschiebung wird als nachrangige Massnahme entschieden: bei Fertigung zuerst Produktion, daraus folgend Vertrieb oder Projektierung; bei Handelsware direkt Verkaufsauftrag | Terminverschiebung als notwendige Massnahme angestossen | REG-EK-012-003 | nein |

## Prozessregeln
- Prozessregeldatei: `prozessinventur/regeln/prozessregeln/einkauf/EK-012-regeln.md`
- Regel-IDs: REG-EK-012-001, REG-EK-012-002, REG-EK-012-003, REG-EK-012-004, REG-EK-012-005, REG-EK-012-006, REG-EK-012-007, REG-EK-012-008

## Uebergreifende Regeln
- Regel-IDs: offen

## BPMN-Notation

### BPMN-Elemente
| id | typ | name | lane | regel_refs | beschreibung |
|---|---|---|---|---|---|
| start | startEvent | Woechentlicher Fehlteilezyklus startet | Einkaeuferin | REG-EK-012-001 | Fehlteileliste wird fuer das woechentliche Fehlteilemanagement erstellt oder aktualisiert |
| t1 | userTask | Fehlteileliste aktualisieren | Einkaeuferin | REG-EK-012-001 | Navision-Fehlteileliste und relevante Bestell-/Reservierungslage werden als Arbeitsstand bereitgestellt |
| t2 | userTask | EK-010-Massnahmen beruecksichtigen | Einkaeuferin | REG-EK-012-002 | Massnahmen aus Lieferanmahnung werden auf Versorgungslage, Prioritaet, Terminlage und Reservierungslage bezogen |
| t3 | userTask | Reservierungswirkung beruecksichtigen | Einkaeuferin | REG-EK-012-004 | Wirkung von Storno, Neubestellung, Zusatzbestellung oder Verschiebung auf Reservierungen wird fuer die Bewertung sichtbar gemacht |
| t4 | userTask | Fehlteile im Meeting bewerten | Fehlteilemeeting Leitungskreis | REG-EK-012-003 | Einkaufsleiter, Fertigungsleiter, Leiter Projektierung und Geschaeftsfuehrer bewerten Fehlteile und Massnahmenstand |
| gw1 | exclusiveGateway | Welche Massnahme ist erforderlich? | Fehlteilemeeting Leitungskreis | REG-EK-012-003 | Entscheidung ueber die naechste Massnahme fuer das Fehlteil; Materialbeschaffung hat Vorrang vor Terminverschiebung |
| t5 | userTask | Storno und Neubestellung anstossen | Einkaeuferin / Einkauf | REG-EK-012-005, REG-EK-012-006 | Einkauf setzt Storno und Neubestellung um, weil Einkauf fuer Versorgung verantwortlich ist |
| t6 | serviceTask | Reservierungslauf kann neu reservieren | Materialwirtschaft / System | REG-EK-012-006 | Nach Neubestellung kann der Reservierungslauf wieder reservieren |
| end_storno | endEvent | Reservierung neu moeglich | Materialwirtschaft / System | REG-EK-012-006 | Storno-/Neubestellpfad ist fuer das Fehlteilemanagement wirksam |
| t7 | userTask | Zusatzbestellung durchfuehren | Einkaufsleiter | REG-EK-012-006, REG-EK-012-008 | Einkaufsleiter fuehrt die zusaetzliche Materialbestellung der moeglichen Fehlmenge durch |
| t8 | serviceTask | Reservierungslauf kann Zusatzmenge reservieren | Materialwirtschaft / System | REG-EK-012-006 | Zusatzbestellung kann durch Reservierungslauf beruecksichtigt werden |
| end_zusatz | endEvent | Zusatzmenge reservierbar | Materialwirtschaft / System | REG-EK-012-006 | Zusatzbestellpfad ist fuer das Fehlteilemanagement wirksam |
| t9 | userTask | Verschiebung versuchen | Produktion / Projektleitung | REG-EK-012-007 | Produktionsleitung oder Projektleitung versucht FA oder VA zu verschieben |
| t10 | userTask | Reservierungsposten stornieren | Produktion / Projektleitung | REG-EK-012-005, REG-EK-012-007 | Bei Meldung `Reservierungsposten vorhanden` storniert dieselbe Person den Reservierungsposten |
| t11 | userTask | Verschiebung fortsetzen | Produktion / Projektleitung | REG-EK-012-007 | Nach Storno des Reservierungspostens kann die Verschiebung fortgesetzt werden |
| end_shift | endEvent | Verschiebung fortsetzbar | Produktion / Projektleitung | REG-EK-012-007 | Verschiebepfad ist fachlich beendet |
| end_ok | endEvent | Massnahmenstand aktualisiert | Fehlteilemeeting Leitungskreis | REG-EK-012-003 | Kein weiterer unmittelbarer Handlungsbedarf im aktuellen Fehlteilemanagement |

### BPMN-Flows
| id | von | nach | label | bedingung |
|---|---|---|---|---|
| f1 | start | t1 | Start | woechentlicher Zyklus beginnt |
| f2 | t1 | t2 | Liste bereit | Fehlteileliste aktualisiert |
| f3 | t2 | t3 | Massnahmen bekannt | EK-010-Massnahmenstand liegt vor |
| f4 | t3 | t4 | Reservierungswirkung sichtbar | Reservierungslage bewertet |
| f5 | t4 | gw1 | Bewertung abgeschlossen | Fehlteilelage bewertet |
| f6 | gw1 | t5 | Storno und Neubestellung | Bestellung soll storniert und neu bestellt werden |
| f7 | t5 | t6 | Neubestellung angestossen | neue Versorgungslage entsteht |
| f8 | t6 | end_storno | Wiederreservierung moeglich | Reservierungslauf kann reservieren |
| f9 | gw1 | t7 | Zusatzbestellung | Fehlmenge soll zusaetzlich bestellt werden |
| f10 | t7 | t8 | Zusatzbestellung angestossen | zusaetzliche Versorgungslage entsteht |
| f11 | t8 | end_zusatz | Zusatzmenge reservierbar | Reservierungslauf kann Zusatzmenge reservieren |
| f12 | gw1 | t9 | FA/VA verschieben | Fertigungsauftrag oder Verkaufsauftrag soll verschoben werden |
| f13 | t9 | t10 | Reservierungsposten vorhanden | Verschiebung meldet vorhandene Reservierungsposten |
| f14 | t10 | t11 | Reservierungsposten storniert | Reservierung wurde sofort geloescht |
| f15 | t11 | end_shift | Verschiebung fortsetzbar | Auftrag kann verschoben werden |
| f16 | gw1 | end_ok | kein weiterer Handlungsbedarf | Massnahmenstand nur aktualisieren |

## BPMN-XML optional
```bpmn-xml
<!-- Wird erst nach validierter BPMN-MD-Notation erzeugt oder gepflegt. -->
```

## Zeichnungspruefung
- Prozess- und Regel-Gate fuer BPMN: bestanden am 2026-06-15 auf Basis der bestaetigten Muss-Informationen
- XML erzeugt am: 2026-06-15
- Modell-XML: `prozessinventur/bpmn/xml/einkauf/EK-012-fehlteileliste-erstellen-und-fehlteile-meeting-durchfuehren.bpmn`
- Layout-XML: `prozessinventur/bpmn/layout_xml/einkauf/EK-012-fehlteileliste-erstellen-und-fehlteile-meeting-durchfuehren-layout.bpmn`
- Zeichnungs-PDF: `prozessinventur/bpmn/pdf/einkauf/EK-012-fehlteileliste-erstellen-und-fehlteile-meeting-durchfuehren.pdf`
- SVG-Vorschau: `prozessinventur/bpmn/svg/einkauf/EK-012-fehlteileliste-erstellen-und-fehlteile-meeting-durchfuehren.svg`
- Werkzeug / Import: Projektgenerator `scripts/bpmn_from_process_md.py`, Layoutkurator `scripts/optimize_bpmn_layout_xml_95.py`, PDF-Renderer `scripts/render_bpmn_xml_to_pdf.py`
- Import erfolgreich: Projektvalidierung erfolgreich; externer BPMN-2.0-Werkzeugimport noch offen
- Zeichnung fachlich geprueft durch: Codex-Arbeitspruefung; fachliche Freigabe durch Thomas noch offen
- Optikpruefung: `$bpmn-optik-pruefer` statischer Check am 2026-06-15, Score 9,64/10, Gate 9,5 bestanden
- PDF-/Bildpruefung: Zeichnungs-PDF am 2026-06-15 mit PyMuPDF als PNG gerendert und visuell geprueft; Darstellung lesbar, keine abgeschnittenen Haupttexte, Lanes fachlich passend
- Optiknachweise: `reports/bpmn-optik/EK-012-fehlteileliste-erstellen-und-fehlteile-meeting-durchfuehren-layout.visual.md`, `reports/bpmn-optik/EK-012-zeichnung-page-1.png`
- Offene Diagrammprobleme: keine harten Diagrammprobleme; der statische Pruefer meldet zwei konservative Kreuzungswarnungen fuer f7/f10, die Sichtpruefung der PDF-Ausgabe zeigt jedoch getrennte, nachvollziehbare Pfadfuehrung.

## Offene Fragen
- Keine offene fachliche Muss-Frage fuer BPMN-XML und Zeichnung; die vorhandene Zeichnung ist wegen der geklaerten Rollen/Lanes zu aktualisieren.
- Detailfrage fuer spaetere Regeldatenbank: Wie wird der EK-010-Massnahmenstand im woechentlichen Fehlteilemanagement konkret gepflegt?
- Detailfrage fuer spaetere Regeldatenbank: Welche Detaildaten nutzt der Reservierungslauf, um nach Neubestellung oder Zusatzbestellung wieder zu reservieren?
- Detailfrage fuer spaetere Regeldatenbank: Nach welchen Detailkriterien gilt Materialbeschaffung als nicht moeglich?
- Bewusst nicht weiter offen: Es wird kein Beleg storniert, sondern ein Reservierungsposten.
- Bewusst nicht weiter offen: Fuer Zeichnung und Prozessverstaendnis reicht `Meldung Reservierungsposten vorhanden`.
- Bewusst nicht weiter offen: Die Massnahmenprioritaet lautet Material beschaffen vor Terminverschiebung; bei Fertigung zuerst Produktion, danach Vertrieb/Projektierung; bei Handelsware direkt Verkaufsauftrag.
- Bewusst nicht weiter offen: Fehlteileliste erzeugen und Termine vorziehen werden von der Einkaeuferin durchgefuehrt; das Fehlteilemeeting wird durch Einkaufsleiter, Fertigungsleiter, Leiter Projektierung und Geschaeftsfuehrer durchgefuehrt.
- Bewusst nicht weiter offen: Zusaetzliche Materialbestellungen bzw. Zusatzbestellungen werden vom Einkaufsleiter durchgefuehrt.

## Abnahmekriterien
- [x] Definition fachlich vollstaendig fuer BPMN-Arbeitsstand
- [x] Regeln je Entscheidung erfasst oder bewusst als spaetere Detailregel markiert
- [x] BPMN-MD-Notation validiert
- [x] BPMN-XML historisch erzeugt
- [x] BPMN-Zeichnung nach Rollenabgrenzung aktualisiert und optisch geprueft
