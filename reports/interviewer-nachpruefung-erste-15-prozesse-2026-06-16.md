# Nachpruefung der ersten 15 Prozesse nach Interviewer-Skills

Stand: 2026-06-16

## Umfang und Annahme

Geprueft wurden die 15 bereits paketierten Prozesse mit Zeichnung und Beschreibung: MW-001, EK-001 bis EK-012, EK-014 und EK-015. Die Pruefung erfolgte nachtraeglich gegen `prozessinventur-interviewer` und `prozessaufnahme-interviewer`. Es wurden keine Prozessinhalte geaendert und keine fehlenden fachlichen Informationen erfunden.

## Ergebnis kurz

- Gepruefte Prozesse: 15
- Durchschnitt Prozessaufnahme-Reife: 8.6/10
- Vollstaendig fuer BPMN-Gate nach neuer Interviewer-Logik: 4
- Mit Nacharbeit vor 9plus-Aufnahme: 11
- Inventur fuer diese 15 Prozesspakete: belastbar als Teilmenge, aber nicht als abgeschlossene Einkaufsinventur, weil weitere Einkaufsprozesse und Lagerprozesse ausserhalb dieses Umfangs existieren.
- Wichtig: `bpmn_geprueft` bleibt fuer Zeichnung/Beschreibung moeglich; es ist nicht gleichbedeutend mit `aufnahme vollstaendig`, `erp_relevant_geprueft` oder `freigegeben`.

## Prozessinventur-Interviewer Bewertung

| Kriterium | Bewertung | Begruendung |
|---|---:|---|
| Prozesslandschaft der 15 Pakete abgegrenzt | 8,5/10 | Die 15 Prozesse bilden eine nachvollziehbare Beschaffungskette, sind aber nur ein Teil der gesamten Einkaufs-/Lagerlandschaft. |
| Prozesse haben Trigger, Ergebnis, Owner und Zweck | 9,0/10 | In den Prozessdefinitionen sind diese Kernelemente durchgehend weitgehend vorhanden; einzelne Owner-Felder sollten noch vereinheitlicht werden. |
| Schnittstellen und E2E-Bezuege grob erfasst | 8,0/10 | Vor-/Folgeprozesse sind meist vorhanden; E2E-Uebergaben zu Lager, Fertigung, Vertrieb, Projektierung und Lieferant bleiben teils vertiefungsbeduerftig. |
| ERP-/DMS-/CRM-Relevanz erfasst | 8,0/10 | Navision-/ERP-Relevanz ist sichtbar, Detail-Fit-Gap ist aber bewusst spaeter. |
| Priorisierung nachvollziehbar | 8,5/10 | Prioritaeten fuer ERP-Regelvertiefung sind dokumentiert. |
| Inventurluecken/offene Fragen transparent | 8,5/10 | Offene Punkte sind dokumentiert; im Interviewer-Format sollten sie noch staerker nach Risiko und Ansprechpartner priorisiert werden. |
| Konsistenz zu Dateien/Status | 8,5/10 | Zeichnung/Beschreibung/Regeln liegen vor; Statuslogik trennt bpmn_geprueft von Freigabe. |
| Gesamt | 8,4/10 | Teilinventur belastbar fuer weitere Aufnahme, aber nicht als vollstaendig abgeschlossen. |

## Prozessaufnahme-Interviewer Bewertung je Prozess

| Prozess | Score | Status | Hauptbefund | Naechste Massnahme |
|---|---:|---|---|---|
| MW-001 Planungslauf durchfuehren | 8.2/10 | nacharbeiten | Detailregeln zur stueckgenauen Bedarfsberechnung und seltene technische Stoerungen offen. | Regellogik und Stoerfallinterview nachziehen. |
| EK-001 Bestellvorschlag aus Planungslauf-Output erzeugen | 8.3/10 | nacharbeiten | Fehlerfall falscher/anderer Bestellvorschlag und Referenzfall offen. | Fehlerfall und echten Referenzfall aufnehmen. |
| EK-002 Bedarfe verteilen | 8.9/10 | nacharbeiten | Fuer BPMN ausreichend; fachliche Endabnahme/Referenzpruefung bleibt offen. | Kurzvalidierung mit Owner durchfuehren. |
| EK-003 Einkaufsmenge festlegen | 8.1/10 | nacharbeiten | VPE/MOQ, Preiszeilen, Terminaufteilung und Einbezug Einkaufsleiter offen. | Gezielte Prozessaufnahme zu Mengenlogik und Ausnahmen. |
| EK-004 Anfragen erstellen und versenden | 9.1/10 | vollstaendig_fuer_bpmn_gate | Keine zentrale offene Muss-Frage; Regeln fuer sichtbare Entscheidungen ausreichend. | Als Workshop-Grundlage nutzen; Detailregeln spaeter verfeinern. |
| EK-005 Angebote auswerten und Lieferant auswaehlen | 8.8/10 | nacharbeiten | BPMN-Mindestniveau erreicht; Detailkriterien Warten/Anmahnen und Referenzbeispiel offen. | Bewertungskriterien und Beispiel nachziehen. |
| EK-006 Bestellung erzeugen und ausloesen | 8.3/10 | nacharbeiten | Freigaben, Statuswechsel, GL-Reaktionszeit und manueller Anlageweg offen. | Bestellausloesung und Freigabelogik nachinterviewen. |
| EK-007 Sonderbestellung durchfuehren | 9.0/10 | vollstaendig_fuer_bpmn_gate | BPMN-Mindestniveau erreicht; konkretes Beispiel noch offen. | Referenzfall fuer Endabnahme nachziehen. |
| EK-008 Auftragsbestaetigung pflegen | 8.6/10 | nacharbeiten | Mindestangaben und Akzeptanz von Abweichungen noch zu vertiefen; Endabnahme offen. | AB-Mindestangaben und Abweichungsregeln aufnehmen. |
| EK-009 AB-Anmahnungen versenden | 8.2/10 | nacharbeiten | Versandkontrolle, Fristen fuer weitere Anmahnung und Anruf offen. | Fristen und Kontrollverantwortung klaeren. |
| EK-010 Lieferanmahnungen versenden | 8.4/10 | nacharbeiten | Versandkontrolle, Telefon-Dokumentation und Fristen offen; Fehlteile-Uebergang abgegrenzt. | Fristen/Kontrolle klaeren und EK-012-Bezug validieren. |
| EK-011 Angebots-Anmahnungen versenden | 9.0/10 | vollstaendig_fuer_bpmn_gate | BPMN-Mindestniveau erreicht; Schwellwert dauerhaft nicht anbietend bleibt Detailregel. | Detailregel spaeter in Regeldatenbank aufnehmen. |
| EK-012 Fehlteileliste erstellen und Fehlteile-Meeting durchfuehren | 8.8/10 | nacharbeiten | BPMN fachlich weitgehend ausreichend; Massnahmenpflege, Reservierungslauf und Materialbeschaffung sind ERP-detailrelevant. | ERP-/Reservierungsdetails nachinterviewen. |
| EK-014 Hersteller-Lieferantenmatrix pflegen | 9.2/10 | vollstaendig_fuer_bpmn_gate | Offene Punkte weitgehend bewusst entschieden; Regeln ausreichend. | Als stabile Workshop-Grundlage nutzen. |
| EK-015 Angebotspreise erfassen | 8.7/10 | nacharbeiten | Rhythmus zum Schliessen alter Anfragen und fachliche Endabnahme offen. | Rhythmus und Endabnahme klaeren. |

## Einordnung der Nacharbeit

### Harte Nachaufnahme priorisieren

- EK-003 Einkaufsmenge festlegen: VPE/MOQ, Preiszeilen, Terminaufteilung und Einbezug Einkaufsleiter offen.
- EK-006 Bestellung erzeugen und ausloesen: Freigaben, Statuswechsel, GL-Reaktionszeit und manueller Anlageweg offen.
- EK-009 AB-Anmahnungen versenden: Versandkontrolle, Fristen fuer weitere Anmahnung und Anruf offen.
- EK-010 Lieferanmahnungen versenden: Versandkontrolle, Telefon-Dokumentation und Fristen offen; Fehlteile-Uebergang abgegrenzt.
- MW-001 Planungslauf durchfuehren: Detailregeln zur stueckgenauen Bedarfsberechnung und seltene technische Stoerungen offen.
- EK-001 Bestellvorschlag aus Planungslauf-Output erzeugen: Fehlerfall falscher/anderer Bestellvorschlag und Referenzfall offen.

### Fuer BPMN-Gate ausreichend, aber nicht final freigegeben

- EK-004 Anfragen erstellen und versenden: Keine zentrale offene Muss-Frage; Regeln fuer sichtbare Entscheidungen ausreichend.
- EK-007 Sonderbestellung durchfuehren: BPMN-Mindestniveau erreicht; konkretes Beispiel noch offen.
- EK-011 Angebots-Anmahnungen versenden: BPMN-Mindestniveau erreicht; Schwellwert dauerhaft nicht anbietend bleibt Detailregel.
- EK-014 Hersteller-Lieferantenmatrix pflegen: Offene Punkte weitgehend bewusst entschieden; Regeln ausreichend.

### ERP-/Regeldetail spaeter vertiefen

- EK-005 Angebote auswerten und Lieferant auswaehlen: BPMN-Mindestniveau erreicht; Detailkriterien Warten/Anmahnen und Referenzbeispiel offen.
- EK-008 Auftragsbestaetigung pflegen: Mindestangaben und Akzeptanz von Abweichungen noch zu vertiefen; Endabnahme offen.
- EK-012 Fehlteileliste erstellen und Fehlteile-Meeting durchfuehren: BPMN fachlich weitgehend ausreichend; Massnahmenpflege, Reservierungslauf und Materialbeschaffung sind ERP-detailrelevant.
- EK-015 Angebotspreise erfassen: Rhythmus zum Schliessen alter Anfragen und fachliche Endabnahme offen.
- EK-002 Bedarfe verteilen: Fuer BPMN ausreichend; fachliche Endabnahme/Referenzpruefung bleibt offen.

## Empfehlungen fuer naechste Prozessaufnahmen

| Rang | Prozess | Begruendung | Erwarteter Nutzen |
|---:|---|---|---|
| 1 | EK-003 Einkaufsmenge festlegen | VPE/MOQ, Preiszeilen, Terminaufteilung und Einbezug Einkaufsleiter offen. | Bessere ERP-/BPMN-Reife und weniger Rueckfuehrungsschleifen |
| 2 | MW-001 Planungslauf durchfuehren | Detailregeln zur stueckgenauen Bedarfsberechnung und seltene technische Stoerungen offen. | Bessere ERP-/BPMN-Reife und weniger Rueckfuehrungsschleifen |
| 3 | EK-009 AB-Anmahnungen versenden | Versandkontrolle, Fristen fuer weitere Anmahnung und Anruf offen. | Bessere ERP-/BPMN-Reife und weniger Rueckfuehrungsschleifen |
| 4 | EK-001 Bestellvorschlag aus Planungslauf-Output erzeugen | Fehlerfall falscher/anderer Bestellvorschlag und Referenzfall offen. | Bessere ERP-/BPMN-Reife und weniger Rueckfuehrungsschleifen |
| 5 | EK-006 Bestellung erzeugen und ausloesen | Freigaben, Statuswechsel, GL-Reaktionszeit und manueller Anlageweg offen. | Bessere ERP-/BPMN-Reife und weniger Rueckfuehrungsschleifen |
| 6 | EK-010 Lieferanmahnungen versenden | Versandkontrolle, Telefon-Dokumentation und Fristen offen; Fehlteile-Uebergang abgegrenzt. | Bessere ERP-/BPMN-Reife und weniger Rueckfuehrungsschleifen |
| 7 | EK-008 Auftragsbestaetigung pflegen | Mindestangaben und Akzeptanz von Abweichungen noch zu vertiefen; Endabnahme offen. | Bessere ERP-/BPMN-Reife und weniger Rueckfuehrungsschleifen |
| 8 | EK-015 Angebotspreise erfassen | Rhythmus zum Schliessen alter Anfragen und fachliche Endabnahme offen. | Bessere ERP-/BPMN-Reife und weniger Rueckfuehrungsschleifen |

## Abschluss

- Inventur der 15 Pakete belastbar: ja, als Teilmenge / Arbeitsstand.
- Prozessaufnahme vollstaendig nach neuem Interviewer-Skill: fuer 4 von 15 Prozessen ausreichend fuer das BPMN-Gate; fuer 11 Prozesse ist Nacharbeit sinnvoll oder erforderlich.
- Weitere Interviews erforderlich: ja, vor allem fuer offene Regel-, Ausnahme-, Eskalations-, Kontroll- und ERP-Detailpunkte.
- Naechste Massnahme: EK-003, EK-006, EK-009, EK-010, MW-001 und EK-001 priorisiert nachinterviewen; danach Artefakte rueckfuehren und neu erzeugen, wenn fachliche Quellen geaendert werden.
