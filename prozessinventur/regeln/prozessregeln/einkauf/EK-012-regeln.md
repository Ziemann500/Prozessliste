---
regeldatei_fuer_prozess: EK-012
abteilung: Einkauf
prozessdefinition: "prozessinventur/prozessdefinitionen/einkauf/EK-012-fehlteileliste-erstellen-und-fehlteile-meeting-durchfuehren.md"
regel_status: ausreichend_fuer_bpmn_gate
letzte_aktualisierung: 2026-06-15
---

# Prozessregeln EK-012 - Fehlteileliste erstellen und Fehlteile-Meeting durchfuehren

## Hinweis
Diese Datei enthaelt die fuer die EK-012-BPMN sichtbaren Entscheidungsregeln.
Die vollstaendige Detailregeldatenbank wird spaeter separat ausgearbeitet.

## Interviewstand
- Status: ausreichend fuer BPMN-Gate
- Naechste beste Frage fuer spaetere Regeldatenbank: Wie wird im woechentlichen Fehlteilemanagement konkret gepflegt, welche Massnahme aus EK-010 Versorgungslage, Prioritaet, Terminlage oder Reservierungslage veraendert hat?
- Offene Muss-Fragen fuer BPMN: keine
- Geklaerte Massnahmenprioritaet: Material beschaffen, wo immer moeglich. Erst wenn Materialbeschaffung nicht moeglich ist, werden Termine verschoben: bei Fertigung zuerst Produktion und in der Folge Vertrieb oder Projektierung; bei Handelsware direkt der Verkaufsauftrag.
- Geklaerte Rollenabgrenzung: Fehlteileliste erzeugen und Termine vorziehen werden von der Einkaeuferin durchgefuehrt. Das Fehlteilemeeting wird vom Einkaufsleiter zusammen mit Fertigungsleiter, Leiter Projektierung und Geschaeftsfuehrer durchgefuehrt.
- Geklaerte Zusatzbestellungsrolle: Zusaetzliche Materialbestellungen bzw. Zusatzbestellungen werden vom Einkaufsleiter durchgefuehrt.
- Offene Detailfragen fuer spaetere Regeldatenbank: konkrete Pflegeform des EK-010-Massnahmenstands; Detaildaten fuer Wiederreservierung nach Neubestellung oder Zusatzbestellung

## Regeln
| Regel-ID | BPMN-Bezug | Bedingung / Ausloeser | Entscheidung / Logik | Datenbasis | Owner | Ergebnis im Prozess | Ausnahme / Fehlerfall | Beispiel | Status |
|---|---|---|---|---|---|---|---|---|---|
| REG-EK-012-001 | start, t1 | woechentlicher Fehlteilemanagement-Zyklus startet | Fehlteileliste wird aus Navision / Excel-Arbeitsstand erstellt oder aktualisiert | Navision Fehlteileliste, Excel-Export | Einkaeuferin | Woechentliche Fehlteileliste liegt zur Bewertung vor | Datenqualitaet / Exportfehler bleibt Detailfrage | Thomas 2026-06-15 | ausreichend fuer BPMN |
| REG-EK-012-002 | t2, ex1 | EK-010-Massnahme wurde entschieden oder angestossen | Die Massnahme beeinflusst das woechentliche Fehlteilemanagement unmittelbar, weil Versorgungslage, Prioritaet, Terminlage oder Reservierungslage neu bewertet werden muessen | EK-010-Massnahmenstand, Fehlteileliste, offene Bestellung, Reservierungs-/Terminlage | Einkaeuferin / Fehlteilemeeting Leitungskreis | Fehlteilelage wird mit EK-010-Massnahme neu bewertet | konkrete Sichtbarkeit und Pflege im System/Excel offen | Thomas 2026-06-15 | bestaetigt |
| REG-EK-012-003 | t4, gw1, end_ok | Fehlteil wird im Meeting bewertet | Fehlteilemeeting entscheidet oder bestaetigt Massnahme anhand Versorgungslage, Prioritaet, Terminlage und Reservierungslage. Prioritaet: Material beschaffen, wo immer moeglich; erst wenn das nicht moeglich ist, Termine verschieben. Bei Fertigung wird zuerst Produktion verschoben und daraus folgen Vertrieb oder Projektierung; bei Handelsware wird direkt der Verkaufsauftrag verschoben. | Fehlteileliste, EK-010-Massnahmenstand, offene Bestellungen, Fertigungs-/Verkaufsauftraege, Reservierungslage, Artikelart Fertigung/Handelsware | Einkaufsleiter / Fertigungsleiter / Leiter Projektierung / Geschaeftsfuehrer | Massnahme oder Massnahmenstand ist fuer die Woche festgelegt | Detailkriterien der Beschaffungsunmoeglichkeit bleiben spaetere Regeldatenbank | Thomas 2026-06-15 | bestaetigt |
| REG-EK-012-004 | t3, ex1 | EK-010-Massnahme veraendert Reservierungslage | Die Reservierungswirkung wird im Fehlteilemanagement beruecksichtigt; die Aktualisierung erfolgt als Kombination aus MW-002, MW-003 und MW-004 | EK-010-Massnahmenstand, Reservierungen, Verkaufsauftraege, Fertigungsauftraege, Bestellungen, Lagerbestand | Materialwirtschaft / Einkauf | Reservierungswirkung ist fuer die Fehlteilebewertung sichtbar | Detailzeitpunkt der automatischen Loeschung offen | Thomas 2026-06-15 | bestaetigt |
| REG-EK-012-005 | t5, t10, ex2, ex4 | Storno wird umgesetzt; bei Verschiebung muss nach Reservierungsposten-Meldung der Reservierungsposten storniert werden | Storno loescht Reservierungen sofort automatisch. Eine Verschiebung loescht Reservierungen nicht direkt, sondern fuehrt zunaechst zu einer Meldung ueber vorhandene Reservierungsposten. Den Reservierungsposten storniert dieselbe Person, die die Verschiebung durchfuehren will, da sie die Aktion sonst nicht fortsetzen kann. | Bestellung, Reservierungen, Fertigungsauftrag, Verkaufsauftrag, Reservierungsposten | Verschiebende Person / System / Materialwirtschaft | Betroffener Reservierungsposten ist storniert; Reservierung ist sofort geloescht | keine offene Frage zum Storno-Objekt | Thomas 2026-06-15 | bestaetigt |
| REG-EK-012-006 | t6, t7, t8, end_storno, end_zusatz, ex2, ex3 | Neubestellung oder Zusatzbestellung liegt vor | Der Reservierungslauf kann auf Basis der neuen bzw. zusaetzlichen Versorgung wieder reservieren | Neubestellung, Zusatzbestellung, Reservierungen, Bedarfsbezug, Reservierungsregeln | System / Materialwirtschaft | Reservierung durch Reservierungslauf ist moeglich | Detaildaten fuer Wiederreservierung bleiben spaetere Regeldatenbank-Frage | Thomas 2026-06-15 | bestaetigt |
| REG-EK-012-007 | t9, t10, t11, end_shift, ex4 | Verschiebung von Fertigungsauftrag oder Verkaufsauftrag wird versucht | Das System meldet, dass Reservierungsposten vorhanden sind. Diese Meldung blockiert bzw. unterbricht die Verschiebung und macht Storno des Reservierungspostens durch dieselbe Person notwendig. Die genaue Meldung muss fuer Zeichnung und Prozessverstaendnis nicht weiter detailliert werden. | Fertigungsauftrag, Verkaufsauftrag, Reservierungsposten | System / verschiebende Person | Verschiebung kann erst nach Storno des Reservierungspostens weitergefuehrt werden | keine offene Detailfrage zur Meldung | Thomas 2026-06-15 | bestaetigt |
| REG-EK-012-008 | t7 | Zusatzbestellung oder zusaetzliche Materialbestellung ist als Massnahme erforderlich | Der Einkaufsleiter fuehrt die Zusatzbestellung bzw. zusaetzliche Materialbestellung durch. EK-006 bleibt der technische Folgeprozess fuer die Bestellausloesung. | Fehlteileliste, Massnahmenentscheidung, Zusatzmenge, Lieferant, Artikel | Einkaufsleiter | Zusatzbestellung ist durchgefuehrt oder zur Bestellausloesung angestossen | Detailkriterien fuer Menge, Lieferant und Preis bleiben spaetere Regeldatenbank | Thomas 2026-06-15 | bestaetigt |
