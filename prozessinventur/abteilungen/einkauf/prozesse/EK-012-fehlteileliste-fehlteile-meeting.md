---
id: EK-012
abteilung: Einkauf
ebene: L3
cluster: Terminverfolgung / Engpass / Fehlteile / Eskalation
prozessname: Fehlteileliste erstellen und Fehlteile-Meeting durchfuehren
status: beschrieben
vollstaendigkeit_pct: 70
owner_rolle: Einkaeuferin / Einkaufsleiter
letzte_aktualisierung: 2026-06-15
---

# Fehlteileliste erstellen und Fehlteile-Meeting durchfuehren

## Kurzbild
- Zusatz 2026-06-15: Massnahmen aus EK-010 haben unmittelbaren Einfluss auf das woechentlich durchgefuehrte Fehlteilemanagement.
- Zusatz 2026-06-15: Massnahmen aus EK-010 haben unmittelbaren Einfluss auf die Reservierungen.
- Zusatz 2026-06-15: Massnahmenprioritaet ist Material beschaffen, wo immer moeglich. Erst wenn das nicht moeglich ist, werden Termine verschoben.
- Zusatz 2026-06-15: Fehlteileliste erzeugen und Termine vorziehen werden von der Einkaeuferin durchgefuehrt. Das Fehlteilemeeting wird vom Einkaufsleiter zusammen mit Fertigungsleiter, Leiter Projektierung und Geschaeftsfuehrer durchgefuehrt.
- Zusatz 2026-06-15: Zusaetzliche Materialbestellungen bzw. Zusatzbestellungen werden vom Einkaufsleiter durchgefuehrt.
- Zweck / Ergebnis: Woechentliche Identifikation kritischer Fehlteile und abteilungsuebergreifende Entscheidung ueber Gegenmassnahmen.
- In Scope: Listenerstellung, Meeting, Entscheidung und Nachverfolgung der Massnahmen (Storno/Neubestellung, Zusatzbestellung, Fertigungsauftrag verschieben, Verkaufsauftrag verschieben) einschliesslich Reservierungspostenwirkung.
- Out of Scope: Regulaere Lieferanmahnungen (EK-010).

## Einordnung
- Abteilung: Einkauf (Federfuehrung), cross-funktional
- Ebene: L3
- Cluster: Terminverfolgung / Engpass / Fehlteile / Eskalation
- E2E-Kontext: Make2Stock, Order2Delivery, ETO
- Vorprozess(e): EK-010 Lieferanmahnungen, Navision-Routine Fehlteileliste
- Folgeprozess(e): EK-024 Bestellposition stornieren, EK-006 Neubestellung oder Zusatzbestellung, EK-021 Liefertermin vorziehen, Produktion bei Fertigungsauftragsverschiebung, Projektleitung/Vertrieb bei Verkaufsauftragsverschiebung, MW-002/MW-003/MW-004 bei Reservierungswirkung
- Trigger: Woechentlich (fester Rhythmus)

## Input
- Input 1: Navision-Routine: nicht reservierte Teile im 8-Wochen-Horizont (weder auf Bestand noch auf Bestellung reserviert)
- Input 2: Export aus Navision nach Excel (manuelle Kopie)
- Input 3: Massnahmen aus EK-010 nach Lieferanmahnung / Fehlteileuebergabe; diese beeinflussen Versorgungslage, Prioritaet oder Terminlage unmittelbar im woechentlichen Fehlteilemanagement.
- Input 4: Reservierungslage bzw. Reservierungswirkung aus MW-002/MW-003/MW-004, soweit Massnahmen aus EK-010 Reservierungen veraendern oder Veraenderungsbedarf ausloesen.

## Output
- Output 1: Fehlteileliste als Excel-Datei.
- Output 2: Entscheidungen aus dem Meeting: primaer Materialbeschaffung (Storno/Neubestellung, Zusatzbestellung durch Einkaufsleiter, Termin vorziehen), nachrangig Terminverschiebung (FA-/VA-Verschiebung bzw. bei Handelsware direkt Verkaufsauftrag).
- Output 3: Aktualisierte Bewertung der Fehlteilelage unter Beruecksichtigung bereits entschiedener oder angestossener Massnahmen aus EK-010.
- Output 4: Aktualisierte Bewertung der Reservierungslage bzw. erkannter Reservierungsaenderungsbedarf.

## Rollen
- Hauptrolle / Owner: Einkaeuferin (Fehlteileliste erzeugen, Termine vorziehen), Einkaufsleiter (Fehlteilemeeting leiten und zusaetzliche Materialbestellungen durchfuehren)
- Beteiligte Rollen: Fertigungsleiter, Leiter Projektierung, Geschaeftsfuehrer
- Externe Partner: keine im Fehlteilemeeting; Lieferantenkommunikation erfolgt in den Folgeprozessen, insbesondere EK-021/EK-010.
- Vertretung: noch offen

## Systeme und Daten
- Systeme / Masken / Listen: Navision - Routine Fehlteileliste; Excel (Export)
- Wichtige Datenobjekte / Felder: Artikel, Fehlmenge, Reservierungsstatus, offene Bestellungen, Fertigungsauftrag, Verkaufsauftrag, Reservierungsposten
- Relevante Stammdaten: Artikel, Fertigungsauftraege, Verkaufsauftraege, Bestellungen

## Wesentliche Schritte
- Zusatzschritt 2026-06-15: Massnahmen aus EK-010 werden als unmittelbarer Einfluss auf Versorgungslage, Prioritaet, Terminlage oder Reservierungslage beruecksichtigt.
- Zusatzschritt 2026-06-15: Die Reservierungswirkung der EK-010-Massnahmen wird im Fehlteilemanagement beruecksichtigt.
1. Einkaeuferin ruft Navision-Routine auf (8-Wochen-Horizont, nicht reservierte Teile).
2. Gefilterte Zeilen werden nach Excel kopiert.
3. Einkaeuferin klaert, wo sinnvoll, vor dem oder im Anschluss an das Fehlteilemanagement Terminvorziehungen mit Lieferanten (EK-021).
4. Woechentliches Fehlteilemeeting: Einkaufsleiter, Fertigungsleiter, Leiter Projektierung, Geschaeftsfuehrer.
5. Fuer jede Fehlteile-Position: Entscheidung ueber Massnahme.
6. Massnahmen werden umgesetzt: Termin vorziehen, Storno/Neubestellung, Zusatzbestellung durch Einkaufsleiter, FA-Verschiebung oder VA-Verschiebung.

## Entscheidungen und Regeln
- Regel / Logik 2026-06-15: Bereits entschiedene oder angestossene Massnahmen aus EK-010 beeinflussen das woechentliche Fehlteilemanagement unmittelbar; die konkrete Detailpflege des Massnahmenstands bleibt fuer die spaetere Regeldatenbank zu klaeren.
- Regel / Logik 2026-06-15: Bereits entschiedene oder angestossene Massnahmen aus EK-010 beeinflussen Reservierungen unmittelbar. Die Aktualisierung erfolgt als Kombination aus manueller Reservierungspflege MW-002, naechtlichen Reservierungslaeufen MW-003 und automatischen Tagesreservierungen MW-004.
- Regel / Logik 2026-06-15: Storno fuehrt sofort automatisch dazu, dass Reservierungen geloescht werden. Aus der anschliessenden Neubestellung folgt, dass der Reservierungslauf wieder reservieren kann. Das gilt genauso bei Zusatzbestellungen. Eine Verschiebung von Fertigungsauftrag oder Verkaufsauftrag erzwingt, dass vorher storniert wird; die Reservierungsloeschung erfolgt also ueber den vorherigen Storno.
- Regel / Logik 2026-06-15: Der Versuch der Verschiebung fuehrt zu einer Systemmeldung, dass Reservierungsposten vorhanden sind. Diese Meldung zeigt, dass vor der Verschiebung ein Storno notwendig ist.
- Regel / Logik 2026-06-15: Den Storno nach der Reservierungsposten-Meldung fuehrt dieselbe Person aus, die die Verschiebung durchfuehren will. Sonst kann sie die Aktion nicht fortsetzen.
- Regel / Logik 2026-06-15: Bei der Verschiebung wird kein Beleg storniert, sondern ein Reservierungsposten.
- Regel / Logik 2026-06-15: Im Fehlteilemanagement wird zuerst versucht, Material zu beschaffen, wo immer moeglich. Erst wenn Materialbeschaffung nicht moeglich ist, werden Termine verschoben. Bei Fertigung wird zuerst der Fertigungsauftrag bzw. Produktion verschoben; daraus folgen Vertrieb oder Projektierung. Bei Handelsware wird direkt der Verkaufsauftrag verschoben.
- Regel / Logik 2026-06-15: Die operative Fehlteileliste und das Vorziehen von Terminen liegen bei der Einkaeuferin. Die Massnahmenbewertung im Fehlteilemeeting liegt beim Einkaufsleiter zusammen mit Fertigungsleiter, Leiter Projektierung und Geschaeftsfuehrer.
- Regel / Logik 2026-06-15: Zusaetzliche Materialbestellungen bzw. Zusatzbestellungen werden vom Einkaufsleiter durchgefuehrt.
- Entscheidung 1: Terminvorziehung moeglich und sinnvoll? -> Einkaeuferin / EK-021
- Entscheidung 2: Storno der Bestellung und Bestellung woanders erforderlich? -> Einkaeuferin / Einkauf / EK-024 und EK-006
- Entscheidung 3: Zusatzbestellung der moeglichen Fehlmenge erforderlich? -> Einkaufsleiter / EK-025 und EK-006
- Entscheidung 4: Fertigungsauftrag oder Verkaufsauftrag verschieben? -> Fehlteilemeeting Leitungskreis; Umsetzung durch Produktion bzw. Projektleitung, bei Reservierungsposten vorher Storno des Reservierungspostens durch dieselbe Person
- Manuelle Ermessensentscheidungen: Priorisierung der Fehlteile im Meeting

## Varianten, Ausnahmen und Fehlerfaelle
- Eskalation: Mehrere kritische Teile gleichzeitig -> Priorisierung im Meeting.
- Medienbruch: Navision -> Excel (manuelle Kopie, fehleranfaellig).
- Ausnahme: Fehlteile, die weder beschafft noch durch Terminverschiebung geloest werden koennen -> spaetere Regeldatenbank / Eskalation offen.

## Konkretes Beispiel
- Referenzfall / Zeitraum: tbd

## Kennzahlen und Steuerung
- Prozessfrequenz: woechentlich
- Horizont der Routine: 8 Wochen

## Risiken, Probleme, Hinweise
- Pain Points: Medienbruch Navision -> Excel; Meeting-Entscheidungen ohne abschliessend geklaerte Systemdokumentation.
- Vermutete Luecken: Detail der Dokumentation und Pflege des Massnahmenstands im Fehlteilemanagement.
- Hinweis BPMN: Die vorhandene EK-012-Zeichnung wurde vor der Rollenabgrenzung erstellt und muss vor erneuter Freigabe mit den korrekten Lanes aktualisiert werden.

## Offene Fragen
- Frage 1: Wie wird der Massnahmenstand im Fehlteilemanagement konkret dokumentiert und gepflegt?
- Frage 2: Was passiert mit Fehlteilen, die weder beschafft noch verschoben werden koennen?
- Frage 3: Gibt es eine Regelung, wann Vertrieb/Projektierung informiert werden muessen?
- Frage 4: Wie wird im woechentlichen Fehlteilemanagement konkret gepflegt, welche Massnahme aus EK-010 Versorgungslage, Prioritaet, Terminlage oder Reservierungslage veraendert hat?
- Frage 5 (geklaert 2026-06-15): Storno loescht Reservierungen sofort automatisch; Neubestellung und Zusatzbestellung ermoeglichen Reservierung durch den Reservierungslauf; Verschiebung erzwingt vorher Storno.
- Frage 6 (geklaert 2026-06-15): Der Verschiebeversuch meldet vorhandene Reservierungsposten und erzwingt dadurch vorher Storno.
- Frage 7 (geklaert 2026-06-15): Den Storno fuehrt dieselbe Person aus, die die Verschiebung durchfuehren will.
- Frage 8 (geklaert 2026-06-15): Es wird kein Beleg storniert, sondern ein Reservierungsposten.
- Frage 9 (geklaert 2026-06-15): Materialbeschaffung hat Vorrang. Erst wenn Material nicht beschafft werden kann, werden Termine verschoben: bei Fertigung zuerst Produktion und daraus folgend Vertrieb/Projektierung; bei Handelsware direkt Verkaufsauftrag.
- Frage 10 (offen, spaetere Regeldatenbank): Nach welchen Detailkriterien gilt Materialbeschaffung als nicht moeglich?
- Frage 11 (geklaert 2026-06-15): Fehlteileliste erzeugen und Termine vorziehen werden von der Einkaeuferin durchgefuehrt. Das Fehlteilemeeting wird vom Einkaufsleiter zusammen mit Fertigungsleiter, Leiter Projektierung und Geschaeftsfuehrer durchgefuehrt.
- Frage 12 (geklaert 2026-06-15): Zusaetzliche Materialbestellungen bzw. Zusatzbestellungen werden vom Einkaufsleiter durchgefuehrt.

## Validierung
- Ergaenzung EK-010-Massnahmeneinfluss bestaetigt durch Thomas am 2026-06-15.
- Ergaenzung unmittelbarer Einfluss auf Reservierungen bestaetigt durch Thomas am 2026-06-15.
- Rollenabgrenzung Fehlteileliste / Terminvorziehung / Fehlteilemeeting bestaetigt durch Thomas am 2026-06-15.
- Rollenabgrenzung Zusatzbestellung / zusaetzliche Materialbestellung bestaetigt durch Thomas am 2026-06-15.
- Letzte Bestaetigung durch: Thomas (Einkaufsleiter)
- Bestaetigt am: 2026-06-15
- Statusbegruendung: Ablauf, Entscheidungslogik, Reservierungspostenwirkung, Rollenabgrenzung und Nachverfolgung ueber Fehlteilemanagement sind fuer die Inventur beschrieben; Detailpflege des Massnahmenstands und seltene Ausnahmen bleiben spaeter zu klaeren.
- Naechster Vertiefungsschritt: Detailpflege des Massnahmenstands im Fehlteilemanagement klaeren.
