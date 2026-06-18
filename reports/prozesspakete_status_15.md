# Status der 15 Prozesspakete mit Zeichnung und Beschreibung

Stand: 2026-06-16

## Zeichnungsstand

Die 15 aktuellen Zeichnungs-PDFs liegen als `layout-95.pdf` vor.
Am 2026-06-16 wurden sie neu gerendert, damit keine veralteten Hinweise wie
`vorlaeufiger BPMN-Arbeitsstand` oder `Fachliche Diagrammpruefung steht noch
aus` mehr in den Zeichnungen stehen. Die Zeichnungen enthalten jetzt nur noch
einen neutralen technischen Hinweis zur Erzeugung aus BPMN-XML/BPMN-DI.

Nach Rueckfrage am 2026-06-16 wurden Zeichnungen und Beschreibungs-PDFs
zusaetzlich um einen klaren Prozessrahmen ergaenzt. In jedem der 15
Zeichnungs-PDFs und jedem der 15 Beschreibungs-PDFs sind jetzt `Trigger`,
`Input` und `Output` explizit enthalten.

## Statuslogik

| Status | Bedeutung |
|---|---|
| entwurf | Prozess ist beschrieben, aber noch nicht ausreichend geprueft. |
| fachlich_geprueft | Fachlicher Ablauf wurde durch verantwortliche Rolle geprueft. |
| bpmn_geprueft | BPMN-/Layout-Artefakte und Beschreibungs-PDF liegen vor und wurden technisch/optisch geprueft. |
| erp_relevant_geprueft | ERP-relevante Regeln, Stammdaten, Fristen, Freigaben und Systementscheidungen sind ausreichend geprueft. |
| freigegeben | Prozesspaket ist fachlich, BPMN-seitig und ERP-relevant freigegeben. |

## Paketstatus

| Prozess | Paketstatus | Zeichnung/Beschreibung | ERP-Regelreife | Hinweis |
|---|---|---|---|---|
| MW-001 Planungslauf durchfuehren | bpmn_geprueft | vorhanden | nacharbeiten | Detailregeln zur Bedarfsberechnung und Systemstoerungen bleiben offen. |
| EK-001 Bestellvorschlag erzeugen | bpmn_geprueft | vorhanden | nacharbeiten | Fehlerfall bei falscher Zuordnung zu anderem Bestellvorschlag bleibt offen. |
| EK-002 Bedarfe verteilen | bpmn_geprueft | vorhanden | ausreichend fuer Workshop | Punkte sind ueberwiegend bewusst abgegrenzt. |
| EK-003 Einkaufsmenge festlegen | bpmn_geprueft | vorhanden | nacharbeiten | VPE/MOQ, Preiszeilen, Terminaufteilung und Einbezug Einkaufsleiter vertiefen. |
| EK-004 Anfragen erstellen und versenden | bpmn_geprueft | vorhanden | ausreichend fuer Workshop | Keine zentrale Muss-Frage dokumentiert. |
| EK-005 Angebote auswerten und Lieferant auswaehlen | bpmn_geprueft | vorhanden | nacharbeiten | Detailregeln zu Warten/Anmahnen und Bewertungskriterien gehoeren in Regeldatenbank. |
| EK-006 Bestellung erzeugen und ausloesen | bpmn_geprueft | vorhanden | nacharbeiten | Freigaben, Statuswechsel, Terminaufteilung und Konditionsdaten vertiefen. |
| EK-007 Sonderbestellung durchfuehren | bpmn_geprueft | vorhanden | nacharbeiten | Bestellfaehigkeit und Lieferantenverwendbarkeit spaeter detaillieren. |
| EK-008 Auftragsbestaetigung pflegen | bpmn_geprueft | vorhanden | nacharbeiten | Mindestangaben und Abweichungsakzeptanz weiter regeln. |
| EK-009 AB-Anmahnungen versenden | bpmn_geprueft | vorhanden | nacharbeiten | Kontrolle von Versandfehlern und Eskalationsfristen klaeren. |
| EK-010 Lieferanmahnungen versenden | bpmn_geprueft | vorhanden | nacharbeiten | Versandfehler, Telefonkontakt und Fristen klaeren; Fehlteilemanagement ist abgegrenzt. |
| EK-011 Angebots-Anmahnungen versenden | bpmn_geprueft | vorhanden | nacharbeiten | Schwellwert fuer dauerhaft nicht anbietenden Lieferanten spaeter regeln. |
| EK-012 Fehlteileliste und Fehlteilemeeting | bpmn_geprueft | vorhanden | nacharbeiten | Detailregeln zu Massnahmenpflege, Reservierungslauf und Materialbeschaffung vertiefen. |
| EK-014 Hersteller-Lieferantenmatrix pflegen | bpmn_geprueft | vorhanden | ausreichend fuer Workshop | Detailgrad der spaeteren Regeldatenbank bleibt offen, ist aber kein BPMN-Blocker. |
| EK-015 Angebotspreise erfassen | bpmn_geprueft | vorhanden | nacharbeiten | Rhythmus zum Schliessen alter Anfragen klaeren. |

## Naechste ERP-Regelvertiefung

Prioritaet fuer die naechste Regelrunde:

1. EK-003 Einkaufsmenge festlegen
2. EK-006 Bestellung erzeugen und ausloesen
3. EK-009 AB-Anmahnungen versenden
4. EK-010 Lieferanmahnungen versenden
5. EK-012 Fehlteileliste und Fehlteilemeeting

Diese Prozesse enthalten die groessten Hebel fuer ERP-Anforderungen, Fristen, Freigaben, Stammdatenpflichten, Eskalationen und Testfaelle.
