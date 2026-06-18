---
id: EK-017
abteilung: Einkauf
ebene: L3
cluster: Bestellung / Freigabe / Ausloesung
prozessname: Rahmenbestellung abschliessen und verwalten
status: beschrieben
vollstaendigkeit_pct: 97
owner_rolle: Einkaufsleiter / Einkaeufer
letzte_aktualisierung: 2026-06-07
---

# Rahmenbestellung abschliessen und verwalten

## Kurzbild
- Zweck / Ergebnis: Jahresrahmen wird vereinbart; normale Bestellungen werden mit der Rahmenbestellung verbunden und dort zugeordnet
- In Scope: Rahmenvereinbarung, Verbindung normaler Bestellungen mit Rahmenbestellung, Abrufsteuerung / Tranchen als Prozessstelle, Storno-/Nichtabnahmefall als Prozessstelle
- Out of Scope: Regulaere Einzelbestellung ohne Rahmenbezug (EK-006)

## Einordnung
- Abteilung: Einkauf
- Ebene: L3
- Cluster: Bestellung / Freigabe / Ausloesung
- E2E-Kontext: Make2Stock, Procure2Stock
- Vorprozess(e): EK-005 Angebote auswerten, Jahresbedarfsplanung
- Folgeprozess(e): EK-001 Bestellvorschlag generieren, EK-006 Bestellung erzeugen und ausloesen, EK-008 AB pflegen, Wareneingang Lager
- Trigger: Jahresbedarf fuer mechanisches Teil bekannt; Rahmenverhandlung mit Lieferant

## Input
- Input 1: Jahresbedarf fuer mechanische Teile
- Input 2: Lieferantenangebot / Konditionen
- Input 3: Entscheidung, Bedarf ueber Rahmenbestellung abzuwickeln
- Input 4: Stornierungsoption / Stornoregelung, wenn mit Lieferant moeglich

## Output
- Output 1: Rahmenbestellung in Navision
- Output 2: Normale Bestellungen sind mit der Rahmenbestellung verbunden
- Output 3: In der Rahmenbestellung sind die zugeordneten Bestellungen sichtbar / zugeordnet
- Output 4: Rahmenabrufe / Tranchen werden prozessual gesteuert
- Output 5: Detailregeln zur Abnahme / Freigabe sind als spaetere Regeldatenbank-Kandidaten markiert
- Output 6: Bei Storno ggf. Nachberechnung durch Lieferanten
- Output 7: Noch nicht bestellte Rahmenmenge ist im Bestellvorschlag sichtbar
- Output 8: Einkaufszeile ist mit der Rahmenbestellposition verbunden
- Output 9: Restmenge ist auf der Artikelkarte als Flowfield sichtbar
- Output 10: Bei Nutzung der Stornierungsoption ist der Lieferant informiert und die Rahmenbestellung reduziert

## Rollen
- Hauptrolle / Owner: Einkaufsleiter / Einkaeufer
- Beteiligte Rollen: Lieferant, ggf. Produktion (Bedarfsplanung)
- Externe Partner: Lieferant (Hersteller mechanischer Teile)

## Systeme und Daten
- Systeme / Masken / Listen: Navision - Rahmenbestellung, normale Bestellungen mit Verbindung zur Rahmenbestellung, Artikelkarte
- Wichtige Datenobjekte / Felder: Jahresbedarf, Tranchentermine, Stornoregelung, Nachberechnungslogik, Zuordnung normale Bestellung zu Rahmenbestellung, noch nicht bestellte Rahmenmenge, Restmenge als Flowfield
- Relevante Stammdaten: Artikel, Lieferant, Preis

## Wesentliche Schritte
1. Jahresbedarf ermitteln
2. Rahmen mit Lieferant verhandeln (inkl. Stornoregelung wenn moeglich)
3. Rahmenbestellung in Navision anlegen / fuehren
4. Normale Bestellung fuer eine Tranche / einen Abruf erzeugen
5. Normale Bestellung mit der Rahmenbestellung verbinden
6. In der Rahmenbestellung werden die zugeordneten Bestellungen zugeordnet / sichtbar
7. Im Bestellvorschlag ist die noch nicht bestellte Rahmenmenge sichtbar
8. Der Einkaeufer loest die naechste Bestellung aus
9. Der Einkaeufer verbindet in der Einkaufszeile mit der Rahmenbestellposition
10. Auf der Artikelkarte ist die Restmenge als Flowfield sichtbar
11. Rahmenbestellungen koennen aus Navision heraus aufgerufen werden
12. Weitere normale Bestellungen bis Rahmen vollstaendig abgerufen ist
13. Bei Storno / Nichtabnahme: Lieferant ueber Stornierung informieren
14. Ggf. vereinbarte Stornierungsregeln anwenden (Detailregel spaeter Regeldatenbank)
15. Einkaeufer reduziert die Rahmenbestellung in Navision

## Entscheidungen und Regeln
- Entscheidung 1: Rahmen oder Einzelbestellung? Entscheidung durch Einkaeufer; Detailregeln gehoeren spaeter in die Regeldatenbank.
- Entscheidung 2: Wann wird die naechste Bestellung / Tranche ausgeloest? Die noch nicht bestellte Rahmenmenge ist im Bestellvorschlag sichtbar; der Einkaeufer loest die Bestellung aus.
- Regel: Normale Bestellungen werden mit der Rahmenbestellung verbunden.
- Regel: Die Verbindung erfolgt in der Einkaufszeile zur Rahmenbestellposition.
- Regel: In der Rahmenbestellung werden die zugeordneten Bestellungen zugeordnet / sichtbar gemacht.
- Regel: Im Bestellvorschlag sieht man die noch nicht bestellte Rahmenmenge.
- Regel: Auf der Artikelkarte sieht man die Restmenge als Flowfield.
- Regel: Rahmenbestellungen koennen aufgerufen werden.
- Regelverweis: Detailregeln zu Abnahmegarantie, Freigabe weiterer Mengen, Stornoregelung und Nachberechnung gehoeren spaeter in die Regeldatenbank.
- Prozessregel: Es gibt viele Rahmenbestellungen; die Stornierungsoption wird, wenn moeglich, vereinbart.
- Prozessregel: Bei mechanischen Teilen wird die Stornierungsoption besonders genutzt; wenn moeglich auch bei anderen Teilen.
- Prozessregel: Bei Nutzung der Stornierungsoption wird der Lieferant informiert und die Rahmenbestellung reduziert.
- Prozessregel: Die Reduzierung der Rahmenbestellung in Navision erfolgt durch den Einkaeufer.

## Varianten, Ausnahmen und Fehlerfaelle
- Ausnahme: Kein Rahmen moeglich -> Einzelbestellung
- Ausnahme: Storno ohne vereinbarte Stornoregelung -> noch offen
- Ausnahme: Bedarf aendert sich / Nichtabnahme -> Lieferant informieren, ggf. Stornierungsregeln anwenden, Rahmenbestellung reduzieren; Detailregel spaeter Regeldatenbank
- Ausnahme: Stornierungsoption nicht vereinbart oder nicht moeglich -> Klaerfall mit Lieferant / Einkauf

## Konkretes Beispiel
- Referenzfall / Zeitraum: noch offen
- Kurzablauf: noch kein konkreter Einzelfall dokumentiert
- Was war typisch? Mechanische Teile mit Jahresrahmen und Bestellungen gegen Rahmenbezug
- Was war besonders? Normale Bestellungen bleiben normale Bestellungen, werden aber mit der Rahmenbestellung verbunden

## Kennzahlen und Steuerung
- Genutzte Kennzahlen: offener Rahmen, abgerufene Menge / Wert, Restmenge / Restwert
- Fristen / SLA / Zielwerte: noch offen
- Prozessfrequenz: jahresbezogen / bedarfsbezogen

## Risiken, Probleme, Hinweise
- Pain Points: Bedarfsaenderung vor weiterer Tranche noch nicht ausreichend beschrieben
- bekannte Qualitaetsprobleme: noch offen
- Vermutete Luecken in der Beschreibung: konkretes Beispiel fuer Validierung, Regelabgrenzung fuer spaetere Regeldatenbank

## Offene Fragen
- Frage 1 (geklaert 2026-06-07): Normale Bestellungen werden mit der Rahmenbestellung verbunden; in der Rahmenbestellung werden die zugeordneten Bestellungen zugeordnet.
- Frage 2 (teilweise geklaert 2026-06-07): Im Bestellvorschlag sieht man die noch nicht bestellte Rahmenmenge.
- Frage 3 (geklaert 2026-06-07): Auf der Artikelkarte sieht man die Restmenge als Flowfield; Rahmenbestellungen koennen aufgerufen werden.
- Frage 4 (geklaert 2026-06-07): Der Einkaeufer loest die Bestellung aus und verbindet in der Einkaufszeile mit der Rahmenbestellposition.
- Frage 5 (Regeldatenbank-Kandidat 2026-06-07): Detailregel zur Abnahme / Freigabe weiterer Rahmenmengen spaeter in Regeldatenbank dokumentieren.
- Frage 6 (teilweise geklaert 2026-06-07): Es gibt viele Rahmenbestellungen; Stornierungsoption wird wenn moeglich vereinbart, besonders bei mechanischen Teilen, aber wenn moeglich auch bei anderen Teilen.
- Frage 7 (geklaert 2026-06-07): Lieferant wird ueber Stornierung informiert; ggf. werden Regeln angewendet; Rahmenbestellung wird reduziert.
- Frage 8 (geklaert 2026-06-07): Der Einkaeufer reduziert die Rahmenbestellung in Navision.

## Validierung
- Letzte Bestaetigung durch: Thomas (Einkaufsleiter)
- Bestaetigt am: 2026-06-07
- Statusbegruendung: Grundstruktur, Verbindung normaler Bestellungen mit Rahmenbestellung, Verbindung der Einkaufszeile zur Rahmenbestellposition, Sichtbarkeit zugeordneter Bestellungen, sichtbare Rahmen-Restmenge auf der Artikelkarte, Aufruf der Rahmenbestellungen, Prozessschritt bei Nutzung der Stornierungsoption und Verantwortlichkeit des Einkaeufers bekannt; Detailregeln werden spaeter in einer Regeldatenbank dokumentiert
- Naechster Vertiefungsschritt: Konkretes Beispiel fuer Validierung aufnehmen
