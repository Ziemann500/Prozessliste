---
id: MW-002
abteilung: Materialwirtschaft im Bereich Einkauf / Materialwirtschaft
ebene: L3
cluster: Bestaenderung / Steuerung
prozessname: Reservierungen manuell verwalten und anlegen
status: beschrieben
vollstaendigkeit_pct: 88
owner_rolle: Materialwirtschaft / Einkauf
letzte_aktualisierung: 2026-06-15
---

# Reservierungen manuell verwalten und anlegen

## Kurzbild
- Zweck / Ergebnis: Materialwirtschaft / Einkauf legt auf Anfrage Reservierungen manuell an, aendert oder loescht sie, damit Produktion oder Lieferung ermoeglicht werden.
- In Scope: Manuelle Reservierungen anlegen, loeschen und aendern; Korrektur fehlerhafter oder veralteter Reservierungen.
- Out of Scope: Automatische naechtliche Reservierungslaeufe fuer Produktion und Verkauf (siehe MW-003), operative ERP-Logik im Detail.

## Einordnung
- Abteilung: Materialwirtschaft im Bereich Einkauf / Materialwirtschaft
- Ebene: L3
- Cluster: Bestaenderung / Steuerung
- E2E-Kontext: Order2Delivery, Make2Stock, ETO
- Vorprozess(e): Anfrage anderer Abteilung (Produktion, Vertrieb, Projektierung), erkannte Fehlreservierung, Ergebnis aus MW-003, Massnahme aus EK-010/EK-012 mit Reservierungswirkung
- Folgeprozess(e): Lieferung, Fertigungsauftrag-Ausfuehrung, EK-012 Fehlteileliste bei nicht ausreichendem Bestand, ggf. MW-003 als Folgelauf am naechsten Tag
- Trigger: Andere Abteilung bittet um Reservierung; Materialwirtschaft / Einkauf erkennt fehlerhafte oder veraltete Reservierung; Korrekturbedarf nach MW-003; Massnahme aus EK-010/EK-012 veraendert die Reservierungslage

## Input
- Input 1: Anfrage mit Artikel, Menge und Bezugsobjekt (Fertigungsauftrag oder Verkaufsauftrag)
- Input 2: Navision-Bestand, offene Bestellungen, offene Fertigungsauftraege
- Input 3: Bestehende Reservierungen bzw. Korrekturbedarf aus dem System
- Input 4: Massnahme aus EK-010/EK-012, die Reservierungen unmittelbar beeinflusst

## Output
- Output 1: Reservierung in Navision manuell angelegt, geaendert oder geloescht
- Output 2: Lieferung oder Produktion ist freigegeben / ermoeglicht
- Output 3: Bestand wird bei geloeschter Reservierung fuer andere Verwendung freigegeben
- Output 4: Reservierungslage ist an die entschiedene Massnahme angepasst oder Aenderungsbedarf ist sichtbar

## Rollen
- Hauptrolle / Owner: Materialwirtschaft / Einkauf
- Beteiligte Rollen: Produktion, Vertrieb, Projektierung als Anfragende
- Externe Partner: keine

## Systeme und Daten
- Systeme / Masken / Listen: Navision (Reservierungsmaske)
- Wichtige Datenobjekte / Felder: Artikel, Menge, Fertigungsauftrag, Verkaufsauftrag, Lagerbestand, offene Bestellungen, offene Fertigungsauftraege, Reservierung
- Relevante Stammdaten / Belege: Artikel, Verkaufsauftrag, Fertigungsauftrag, Bestellung, Lagerbestand

## Wesentliche Schritte

### Variante A: Reservierung fuer Fertigungsauftrag
1. Produktion bittet Materialwirtschaft / Einkauf um Reservierung fuer einen Fertigungsauftrag.
2. Materialwirtschaft / Einkauf prueft verfuegbare Quellen in Navision.
3. Reservierung wird manuell auf Lagerbestand, offene Bestellungen und/oder Fertigungsauftraege angelegt.
4. Produktion kann mit dem Fertigungsauftrag planen.

### Variante B: Reservierung fuer Verkaufsauftrag
1. Vertrieb oder Projektierung bittet Materialwirtschaft / Einkauf um Reservierung fuer einen Verkaufsauftrag.
2. Materialwirtschaft / Einkauf prueft Lagerbestand in Navision.
3. Reservierung wird manuell ausschliesslich auf Lagerbestand angelegt.
4. Lieferung an Kunden ist gesichert.

### Variante C: Reservierung loeschen oder aendern
1. Materialwirtschaft / Einkauf erkennt eine fehlerhafte oder veraltete Reservierung.
2. Oder eine Abteilung bittet darum, eine Reservierung umzubuchen.
3. Materialwirtschaft / Einkauf loescht oder aendert die Reservierung in Navision.
4. Bestand wird fuer die richtige Verwendung freigegeben.

## Entscheidungen und Regeln
- Fertigungsauftrag: darf auf Lager, Bestellungen und Fertigungsauftraege reserviert werden.
- Verkaufsauftrag: darf nur auf Lagerbestand reserviert werden.
- Priorisierung: Es gibt keine fachliche Prioritaetsregel zwischen konkurrierenden Bedarfen. Wer zuerst kommt, gewinnt.
- Reservierungsrecht: Materialwirtschaft / Einkauf hat Reservierungsrecht; andere Abteilungen haben dieses Recht nicht oder nutzen es nicht selbst.
- Massnahmenwirkung: EK-010/EK-012-Massnahmen koennen Reservierungen unmittelbar beeinflussen. Die Reservierungswirkung entsteht als Kombination aus MW-002, MW-003 und MW-004; MW-002 deckt die manuelle Pflege bzw. Korrektur ab.
- Zuordnung 2026-06-15: Bei Storno werden Reservierungen sofort automatisch geloescht. Neubestellungen und Zusatzbestellungen koennen durch den Reservierungslauf wieder reserviert werden. Bei Verschiebung von Fertigungsauftrag oder Verkaufsauftrag muss vorher storniert werden; die Reservierungsloeschung erfolgt ueber diesen Storno. MW-002 bleibt fuer manuelle Pflege/Korrektur zustaendig, wenn die automatische Wirkung fachlich nicht passt oder manuell nachgearbeitet werden muss.
- Systemmeldung 2026-06-15: Der Versuch einer Verschiebung fuehrt zu einer Meldung, dass Reservierungsposten vorhanden sind. Diese Meldung zeigt an, dass vor der Verschiebung storniert werden muss.
- Rollenlogik 2026-06-15: Den Storno nach der Reservierungsposten-Meldung fuehrt dieselbe Person aus, die die Verschiebung durchfuehren will, weil sie die Aktion sonst nicht fortsetzen kann.
- Storno-Objekt 2026-06-15: Es wird kein Beleg storniert, sondern der Reservierungsposten.
- Manuelle Ermessensentscheidungen: Auswahl und Korrektur erfolgen im Rahmen der bekannten Reservierungsregeln; Detailregeln zur Quellenauswahl bleiben bei Bedarf Vertiefungsthema.

## Varianten, Ausnahmen und Fehlerfaelle
- Ausnahme: Bestand nicht ausreichend -> Materialwirtschaft / Einkauf informiert die anfragende Abteilung, ggf. Folgeprozess EK-012 Fehlteileliste.
- Ausnahme: Fehlerhafte oder veraltete Reservierung -> manuelle Korrektur in Navision.
- Abgrenzung: Wenn ein automatischer Reservierungslauf fehlt oder fehlschlaegt, wird keine manuelle Ersatzlogik gestartet; es wird auf den Folgetagslauf in MW-003 gewartet.
- Medienbruch / Nebenliste: keine bekannt.

## Konkretes Beispiel
- Referenzfall / Zeitraum: noch offen
- Kurzablauf: noch kein konkreter Einzelfall dokumentiert
- Was war typisch?: noch offen
- Was war besonders?: noch offen

## Kennzahlen und Steuerung
- Genutzte Kennzahlen: keine eigene Kennzahl dokumentiert
- Fristen / SLA / Zielwerte: keine eigene Frist dokumentiert
- Prozessfrequenz: anlassbezogen

## Risiken, Probleme, Hinweise
- ERP-kritisch: Reservierungen duerfen nicht doppelt, falsch priorisiert oder auf falsche Quellen gelegt werden.
- ERP-kritisch: Massnahmen aus Lieferanmahnung/Fehlteilemanagement muessen korrekt auf Reservierungen wirken, sonst entstehen falsche Verfuegbarkeiten fuer Produktion oder Verkauf.
- Offene Detailfrage: Nach welchen Regeln wird bei Fertigungsauftraegen zwischen Lager, offener Bestellung und Fertigungsauftrag als Reservierungsquelle gewaehlt?
- Hinweis: Der fruehere EK-030 wurde fachlich der Materialwirtschaft zugeordnet und als MW-002 neu abgegrenzt.

## Offene Fragen
- Frage 1 (offen): Nach welchen Regeln waehlt Materialwirtschaft / Einkauf zwischen den Reservierungsquellen Lager, Bestellung und Fertigungsauftrag?
- Frage 2 (geklaert 2026-06-10): Es gibt keine fachliche Prioritaetsregel zwischen konkurrierenden Bedarfen; wer zuerst kommt, gewinnt.
- Frage 3 (geklaert 2026-06-13): Der automatische naechtliche Reservierungslauf ist ein eigener Materialwirtschaftsprozess (MW-003).
- Frage 4 (geklaert 2026-06-13): Der manuelle Reservierungsprozess wird nicht mehr als EK-030, sondern als MW-002 gefuehrt.
- Frage 5 (geklaert 2026-06-15): Storno loescht Reservierungen sofort automatisch; Neubestellung und Zusatzbestellung koennen durch den Reservierungslauf wieder reserviert werden; Verschiebung erzwingt vorher Storno.
- Frage 6 (offen): Wann ist trotz automatischer Wirkung eine manuelle Korrektur in MW-002 erforderlich?
- Frage 7 (geklaert 2026-06-15): Bei Fertigungsauftrags- oder Verkaufsauftragsverschiebung wird kein Beleg storniert, sondern der Reservierungsposten.
- Frage 8 (geklaert 2026-06-15): Den Storno nach der Meldung ueber Reservierungsposten fuehrt dieselbe Person aus, die die Verschiebung durchfuehren will.
- Frage 9 (geklaert 2026-06-15): Storno-Objekt ist der Reservierungsposten, kein Beleg.

## Validierung
- Letzte Bestaetigung durch: Thomas (Einkaufsleiter)
- Bestaetigt am: 2026-06-13
- Statusbegruendung: Manuelle Reservierungen/Korrekturen, Reservierungsregeln fuer Fertigungsauftrag und Verkaufsauftrag, Reihenfolgeprinzip ohne fachliche Prioritaet, Abgrenzung zum Nachtlauf MW-003 und unmittelbarer Einfluss von EK-010/EK-012-Massnahmen auf Reservierungen sind beschrieben. Bestaetigt ist die Kombination aus MW-002, MW-003 und MW-004 sowie die Grundzuordnung: Storno loescht Reservierungen sofort automatisch; Neubestellung/Zusatzbestellung kann wieder reserviert werden; Verschiebung erzwingt vorher Storno.
- Naechster Vertiefungsschritt: Detailregeln zur Quellenauswahl Lager vs. Bestellung vs. Fertigungsauftrag klaeren.
