# E2E-Uebersicht Prozessinventur

Stand: 2026-06-16

## Zweck
Diese Datei sammelt End-to-End-Sichten, die aus der bisherigen Prozessinventur
bereits sichtbar sind. Eine E2E-Sicht ist hier kein eigener L3-Prozess, sondern
ein abteilungsuebergreifender Zusammenhang vom ausloesenden Bedarf bis zum
wirksamen Ergebnis.

Die Uebersicht trennt:
- belastbar aufschreibbare E2E-Sichten,
- E2E-Kandidaten mit noch offenen Uebergaben,
- aktuell blockierte E2E-Sichten, weil Nachbarbereiche noch nicht inventarisiert
  sind.

Fehlende Informationen werden nicht ergaenzt oder geraten, sondern als offene
Fragen dokumentiert.

## Aktueller Gesamtstand
- Einkauf: 82 %
- Lager: 0 %
- Gesamt: 41 %
- Einschraenkung: Lager ist noch nicht gestartet. Daher sind E2E-Ketten mit
  Wareneingang, Einlagerung, Reservierung, Entnahme, Kommissionierung,
  Bestandskorrektur oder Versand nur teilweise belastbar.

## Belastbar aufschreibbare E2E-Sichten

| E2E-ID | E2E-Sicht | Start / Trigger | Ende / Ergebnis | Beteiligte Bereiche / Partner | Bekannte Kernprozesse | Reife | Wichtige offene Punkte |
|---|---|---|---|---|---|---|---|
| E2E-001 | Bedarf bis Bestellung | Planungslauf / Bestellvorschlag zeigt Bedarf | Bestellung ist erzeugt und ausgeloest | Materialwirtschaft, Einkauf, Lieferant | MW-001, EK-001, EK-002, EK-003, EK-004, EK-005, EK-006 | hoch | Lagerfolge ab Wareneingang offen |
| E2E-002 | Anfrage bis Bestellung | Anfragebedarf entsteht aus Einkaufsmenge / Bestellvorschlag | Lieferant ist gewaehlt oder Bestellung erzeugt | Einkauf, Lieferant | EK-004, EK-005, EK-006, EK-011, EK-015 | hoch | Detailregel `dauerhaft nicht anbietend` bei EK-011 offen |
| E2E-003 | Bestellung bis Auftragsbestaetigung | Bestellung wurde an Lieferant gesendet | AB gepflegt oder Abweichung zur Klaerung / Massnahme uebergeben | Einkauf, Lieferant, ggf. Produktion, Projektleitung, Vertrieb | EK-006, EK-008, EK-009 | hoch | ERP-/Reservierungswirkung von AB-Abweichungen spaeter vertiefen |
| E2E-004 | Bestellung bis Lieferung / Fehlteilreaktion | Bestellung ist offen und Liefertermin wird relevant | Liefertermin bestaetigt, Lieferung angemahnt oder Fehlteileprozess/Massnahme angestossen | Einkauf, Lieferant, Produktion, Projektleitung, Vertrieb, Fehlteilemeeting | EK-008, EK-009, EK-010, EK-012, EK-021, EK-023, EK-024, EK-025 | hoch | Lager-Wareneingang und physische Materialbereitstellung offen |
| E2E-005 | Fehlteil bis Massnahme | Fehlteil ist ueberfaellig bzw. materialkritisch | Massnahme entschieden und Einkauf setzt sie um | Einkauf, Einkaufsleiter, Fertigungsleiter, Leitung Projektierung, Geschaeftsfuehrer, Produktion, Projektleitung | EK-012, EK-021, EK-023, EK-024, EK-025 | hoch | Detailkriterien fuer `Material beschaffen wo immer moeglich` spaeter Regeln |
| E2E-006 | Sonderbedarf bis Sonderbestellung | Bedarfsmeldung fuer Sonderbestellung | Bestellung wird durch Einkauf initiiert / versendet | Bedarfstraeger, Genehmiger, Einkauf, Lieferant, CWA/Navision | EK-007, EK-006 | hoch | Lager-/Wareneingangsfolge offen |
| E2E-007 | EOL/LTB bis Artikelsperre | EOL-/LTB-Information wird erkannt | LTB-Entscheidung, LTB-Bestellung oder Artikelsperre umgesetzt | Einkauf, Entwicklung, ggf. Geschaeftsleitung, Lieferant | EK-019, EK-026, EK-027 | mittel bis hoch | Installed-Base-/Service-Auswirkung spaeter vertiefen |
| E2E-008 | Brokerbeschaffung bis Entwicklungspruefung | Beschaffungsproblem / hohe Lieferzeit bei Elektronikbauteil | Brokerware geht vor Einlagerung zur Entwicklungspruefung | Einkauf, Broker, Entwicklung, Lager | EK-033, spaeter Lager-Wareneingang | mittel | Lagerprozess fuer Wareneingang / Sperre / Einlagerung noch offen |
| E2E-009 | Bevorratung bis Wiederbeschaffung | Unterdeckung der Bevorratung wird erkannt | Wiederbeschaffungsmenge wird angefragt und beschafft | Materialwirtschaft, Einkauf, Vertrieb/Verkaufsauftrag 2050, Reservierung | EK-034, MW-001, MW-003, MW-004, EK-004 bis EK-006 | mittel bis hoch | Zusammenspiel mit Lagerbestand und Entnahme spaeter Lager |
| E2E-010 | Lieferant anlegen bis nutzbar oder gesperrt | Neuer Lieferant wird benoetigt oder Lieferant ist problematisch | Lieferant ist angelegt, gepflegt, nutzbar oder gesperrt | Einkauf, FIBU, Lieferant | EK-022, EK-011, EK-020 | mittel | Jaehrliche Lieferantenbewertung EK-020 bleibt offen |
| E2E-011 | Reklamation bis Klaerung | Mangel, Falschlieferung oder Qualitaetsproblem | Ersatz, Gutschrift, Ruecksendung oder Klaerung | Einkauf, Lieferant, Lager/Wareneingang, Qualitaet, ggf. FIBU | EK-016 | mittel | Lager- und Qualitaetsanteile noch nicht inventarisiert |
| E2E-012 | Rechnungsabweichung bis Klaerung | Preis- oder Mengenabweichung in Eingangsrechnung | Rechnung wird geklaert, freigegeben oder bleibt gesperrt | Einkauf, FIBU, Lieferant | EK-031 | mittel | FIBU-Prozess nicht eigenstaendig inventarisiert |

## E2E-Kandidaten mit noch offenen Uebergaben

| Kandidat | Warum sichtbar | Risiko | Naechste Prueffrage |
|---|---|---|---|
| Wareneingang bis Einlagerung / Reservierung | Einkauf endet nicht mit Bestellung; Material muss physisch und systemisch ins Lager | Ohne Lagerinventur fehlen Buchung, Pruefung, Sperrbestand, Einlagerung und Reservierungswirkung | Wie laeuft ein Wareneingang von Ankunft bis Buchung und Einlagerung? |
| Lagerentnahme bis Produktion / Projekt | Fehlteile und Reservierungen wirken auf Fertigungs- und Verkaufsauftraege | Reservierungen koennen geloescht, neu angelegt oder verschoben werden; Lageranteil fehlt | Wie wird Material fuer Fertigungsauftrag, Verkaufsauftrag oder Projekt entnommen und bereitgestellt? |
| Reservierung Ende-zu-Ende | MW-002 bis MW-004 sind beschrieben, aber Lager- und Bedarfsseite sind noch nicht vollstaendig | ERP-kritisch fuer IFS/BC, weil Reservierungslogik Fehlteile und Termine beeinflusst | Welche Ereignisse loesen Reservierung, Umreservierung oder Loeschung im Lager-/Produktionsalltag aus? |
| Reklamation mit Lager- und Qualitaetsanteil | EK-016 ist beschrieben, aber Wareneingang, Sperrbestand und Ruecksendung fehlen | Falschlieferung oder Mangel koennen in Lager, Qualitaet und Einkauf auseinanderlaufen | Was passiert physisch und systemisch mit reklamierter Ware im Lager? |
| Service / Aftersales / Refit bis Materialversorgung | Unternehmenskontext vorhanden, aber nicht inventarisiert | Ersatzteilbedarf, Seriennummern und Installed Base koennen andere Prioritaeten haben | Welche Materialbedarfe kommen aus Service, IBN, Repair, Return oder Refit in Einkauf und Lager? |
| NPI / neue Geraete bis Beschaffbarkeit | EK-028 Materialkosten und Entwicklungsfreigaben sind sichtbar | Herstellerartikel-Freigabe, Materialkosten, Lieferantenmatrix und Einkauf muessen zusammenpassen | Wie wird ein neues Geraet von Entwicklung / NPI in beschaffbare Artikel und Lieferanten ueberfuehrt? |

## Aktuell blockierte E2E-Sichten

| E2E-Sicht | Blocker | Begruendung |
|---|---|---|
| Vollstaendiges Order2Delivery | Lager, Vertrieb und Projektierung noch nicht ausreichend inventarisiert | Einkaufsteile sind sichtbar, aber Lieferung, Kommissionierung, Versand und Kundenuebergabe fehlen |
| Lead2Order | Vertrieb / Projektierung nicht inventarisiert | Nur Einkaufs- und Materialwirtschaftsanteile liegen vor |
| Service/IBN | Serviceprozesse nicht inventarisiert | Material- und Ersatzteilbezug ist plausibel, aber nicht bestaetigt |
| Repair&Return | Rueckfluss, Reparatur, Lager und Service nicht inventarisiert | Keine belastbare Prozesskette dokumentiert |
| Refit | Refit-Kontext bekannt, aber keine Prozessaufnahme | Material- und Projektbezug offen |
| B-CONNECT | Kontext bekannt, aber nicht inventarisiert | Keine Prozessdaten vorhanden |

## Uebergabematrix der bereits sichtbaren Schnittstellen

| Uebergabe-ID | Von | An | Objekt / Nachricht | Folgeprozess | Status |
|---|---|---|---|---|---|
| H-001 | Materialwirtschaft | Einkauf | Planungslauf-Output / Bestellvorschlag | EK-001 | bestaetigt |
| H-002 | Einkauf | Lieferant | Anfrage | EK-004 / Lieferantenantwort | bestaetigt |
| H-003 | Lieferant | Einkauf | Angebot | EK-015 / EK-005 | bestaetigt |
| H-004 | Einkauf | Lieferant | Bestellung | EK-006 / EK-008 | bestaetigt |
| H-005 | Lieferant | Einkauf | Auftragsbestaetigung / Liefertermin | EK-008 | bestaetigt |
| H-006 | Einkauf | Lieferant | AB-Anmahnung / Lieferanmahnung / Angebots-Anmahnung | EK-009 / EK-010 / EK-011 | bestaetigt |
| H-007 | Einkauf | Fehlteilemeeting | Fehlteilliste / ueberfaellige oder kritische Positionen | EK-012 | bestaetigt |
| H-008 | Fehlteilemeeting | Einkauf | Massnahme: Storno, Zusatzbestellung, Neubestellung, Vorziehen, Terminverschiebung | EK-021 / EK-023 / EK-024 / EK-025 | bestaetigt |
| H-009 | Einkauf | Produktion / Projektleitung / Vertrieb | Information ueber betroffene Reservierung, Terminabweichung oder Massnahme | Termin-/Reservierungsfolge | teilweise bestaetigt |
| H-010 | Einkauf | Entwicklung | Brokerware zur Pruefung / Herstellerartikel- oder EOL-Klaerung | Entwicklungspruefung | teilweise bestaetigt |
| H-011 | Einkauf / FIBU | Lieferantenstamm | Kreditorenkarte, Konditionen, Sperre | EK-022 | bestaetigt |
| H-012 | Einkauf | Lager / Wareneingang | Erwartete Ware, Broker-/Pruefhinweis, Reklamationsbezug | Lagerprozess offen | offen |

## E2E-Risiken

| Risiko | Auswirkung auf BPMN / ERP | Empfehlung |
|---|---|---|
| Lageranteil fehlt | E2E-Ketten enden im Einkauf und koennen physische Versorgung nicht vollstaendig abbilden | Lagerinventur mit Wareneingang starten |
| Reservierungswirkung noch nicht durchgaengig | Storno, Zusatzbestellung, Neubestellung und Terminverschiebung wirken direkt auf Reservierungen | Reservierung als eigene E2E-Kette weiter schaerfen |
| Detailregeln bewusst noch nicht vollstaendig | BPMN zeigt nur Entscheidungspunkte, nicht alle Grenzwerte | Detailregeln spaeter in Regeldatenbank ausarbeiten |
| Externe Partner nur teilweise als Pools/Empfaenger modelliert | BPMN-Collaboration kann spaeter nachgeschaerft werden muessen | Vor finaler BPMN-Collaboration E2E-Schnittstellen pruefen |
| FIBU-, Qualitaets-, Entwicklung- und Vertriebsprozesse nicht eigenstaendig inventarisiert | Uebergaben sind sichtbar, aber Gegenprozesse fehlen | Offene Folgeprozesse als Kandidaten belassen |

## Naechste beste Fragen
1. Soll die E2E-Sicht `Bedarf bis Bestellung` als erste eigene E2E-Zeichnung bzw. Uebersicht vertieft werden?
2. Soll die Lagerinventur mit `Wareneingang von Ankunft bis Buchung` gestartet werden, damit die E2E-Ketten nicht im Einkauf abbrechen?
3. Welche E2E-Sicht ist fuer ERP-Evaluation wichtiger: Reservierung Ende-zu-Ende oder Order2Delivery?

