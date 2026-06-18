---
id: EK-014
abteilung: Einkauf
ebene: L3
cluster: Stammdaten / Preise / Konditionen / Zuordnungslogik
prozessname: Hersteller-Lieferantenmatrix pflegen
status: beschrieben
vollstaendigkeit_pct: 96
owner_rolle: Einkaeufer
letzte_aktualisierung: 2026-06-16
---

# Hersteller-Lieferantenmatrix pflegen

## Kurzbild
- Zweck / Ergebnis: Zuordnung von Lieferanten zu freigegebenen Herstellerartikeln wird aktuell gehalten; pro Hersteller sind alle Vertragsdistributoren hinterlegt
- In Scope: Pflege der Matrix in Navision, automatische Erzeugung von Lieferanteneinträgen, manuelle Ergänzungen
- Out of Scope: Freigabe neuer Herstellerartikel (→ EK-013)

## Einordnung
- Abteilung: Einkauf
- Ebene: L3
- Cluster: Stammdaten / Preise / Konditionen / Zuordnungslogik
- E2E-Kontext: Procure2Stock, Make2Stock
- Vorprozess(e): EK-013 Herstellerartikel freigeben
- Folgeprozess(e): EK-004 Anfragen erstellen (nutzt Lieferantenzuordnung)
- Trigger: Neuer Lieferant, Lieferantenbesuch oder Aenderungsmitteilung eines Lieferanten

## Input
- Input 1: Neuer Lieferant bzw. neue oder geaenderte Lieferanteninformation
- Input 2: Information aus Lieferantenbesuch
- Input 3: Aenderungsmitteilung eines Lieferanten, z. B. geaenderte Linecard / Herstellervertretung / Liefermoeglichkeit
- Input 4: Freigegebener Herstellerartikel in Navision als moeglicher Zuordnungspunkt
- Input 5: Herstellerseite als Pruefquelle, wenn die Vertragsdistributor-Eigenschaft unklar ist

## Output
- Output 1: Aktualisierte Hersteller-Lieferantenmatrix in Navision
- Output 2: Automatisch erzeugte Lieferanteneinträge aus der Matrix
- Output 3: Manuell ergänzte Lieferantenteile (mit Verbindung zur Herstellerzeile)
- Output 4: Zu einem Hersteller sind alle bekannten Vertragsdistributoren hinterlegt
- Output 5: Bei echter Entfernung aus der Matrix laufen bestehende Anfragen zu Ende; automatisch erzeugte Zeilen verschwinden zeitverzoegert beim regelmaessigen Aufruf der Funktion "Erweiterung des Lieferantenkatalogs"
- Output 6: Broker werden nicht automatisch angefragt; Anfragen an Broker werden manuell erstellt

## Rollen
- Hauptrolle / Owner: Einkaeufer
- Beteiligte Rollen: keine weiteren intern
- Externe Partner: Lieferant (Linecard-Information)

## Systeme und Daten
- Systeme / Masken / Listen: Navision – Hersteller-Lieferantenmatrix
- Wichtige Datenobjekte / Felder: Herstellerartikel, Lieferant, Lieferantenteil, Verbindung Hersteller↔Lieferant
- Relevante Stammdaten: Lieferantenstamm, Herstellerartikel

## Wesentliche Schritte
1. Ein neuer Lieferant, ein Lieferantenbesuch oder eine Aenderungsmitteilung eines Lieferanten loest die Pruefung aus.
2. Einkauf prueft, ob die Hersteller-Lieferantenmatrix in Navision angepasst werden muss.
3. Wenn unklar ist, ob ein Lieferant Vertragsdistributor ist, prueft der Einkaeufer dies auf der Herstellerseite nach.
4. Einkauf ergaenzt oder aendert die Matrix in Navision, wenn die reale Vertragsdistributor-Beziehung dies erfordert.
5. Routine erzeugt automatisch Lieferanteneintraege aus der Matrix.
6. Ggf. manuelle Ergaenzung weiterer Lieferantenteile mit Verbindung zur Herstellerzeile.
7. Der Vorgang ist fachlich fertig, wenn zu einem Hersteller alle Vertragsdistributoren hinterlegt sind.
8. Bei einer Lieferantensperre muss die Matrix nicht angepasst werden.
9. Bei echter Entfernung aus der Matrix laufen bestehende Anfragen zu Ende.
10. Automatisch erzeugte Zeilen verschwinden zeitverzoegert beim regelmaessigen Aufruf der Funktion "Erweiterung des Lieferantenkatalogs".
11. Bei Brokern wird auf der Kreditorenkarte "Nicht anfragen" hinterlegt.
12. Broker-Anfragen werden manuell erstellt und nicht automatisch ueber die Anfrageroutine.

## Entscheidungen und Regeln
- Regel: Nur Lieferanten, die in der Matrix hinterlegt sind, erscheinen als Anfrageziel
- Ausloeseregel: Neuer Lieferant, Lieferantenbesuch oder Aenderungsmitteilung eines Lieferanten fuehren zur Pruefung der Matrix.
- Abschlussregel: Matrixpflege ist fertig, wenn zu einem Hersteller alle Vertragsdistributoren hinterlegt sind.
- Aenderungsregel: Die Matrix folgt der Realitaet; wenn ein Lieferant Vertragsdistributor fuer einen Hersteller ist, wird diese Zuordnung in der Matrix hinterlegt.
- Pruefregel: Wenn die Vertragsdistributor-Eigenschaft unklar ist, prueft der Einkaeufer auf der Herstellerseite nach.
- Sperrregel: Bei einer Lieferantensperre muss die Matrix nicht angepasst werden.
- Entfernungsregel: Laufende Anfragen laufen bei echter Entfernung aus der Matrix zu Ende; die Wirkung auf automatisch erzeugte Zeilen erfolgt zeitverzoegert ueber die Funktion "Erweiterung des Lieferantenkatalogs".
- Aufrufregel: Die Funktion "Erweiterung des Lieferantenkatalogs" wird einmal woechentlich von einem Einkaeufer aufgerufen.
- Broker-Ausnahmeregel: Auf der Kreditorenkarte wird "Nicht anfragen" hinterlegt; Broker-Anfragen werden manuell erstellt und nicht automatisch.
- Manuelle Ermessensentscheidungen: keine separate Freigabelogik dokumentiert; fachlich entscheidend ist die reale Vertragsdistributor-Beziehung

## Varianten, Ausnahmen und Fehlerfälle
- Ausnahme: Broker werden auf der Kreditorenkarte mit "Nicht anfragen" gekennzeichnet; Anfragen werden manuell erstellt und nicht automatisch
- Ausnahme: Lieferantensperre fuehrt nicht automatisch zu einer Matrixanpassung
- Ausnahme: Echte Entfernung aus der Matrix bricht laufende Anfragen nicht ab; diese laufen zu Ende.
- Medienbruch: Information kommt muendlich aus Lieferantenbesuch oder als Lieferantenmitteilung -> manuelle Pflege

## Offene Fragen
- Frage 1 (geklaert 2026-06-16): Die Einkaeufer pflegen und entscheiden die Hersteller-Lieferantenmatrix.
- Frage 2 (teilweise geklaert 2026-06-16): Lieferantenbesuch ist ein Ausloeser fuer die Matrixpflege. Wie regelmaessig Lieferantenbesuche stattfinden, bleibt fuer EK-018 offen.
- Frage 3 (geklaert 2026-06-16): Bei echter Entfernung aus der Matrix laufen laufende Anfragen zu Ende. Die Wirkung erfolgt zeitverzoegert; automatisch erzeugte Zeilen verschwinden beim regelmaessigen Aufruf der Funktion "Erweiterung des Lieferantenkatalogs".
- Frage 4 (geklaert 2026-06-16): Ausloeser der Matrixpflege sind neuer Lieferant, Lieferantenbesuch oder Aenderungsmitteilung eines Lieferanten.
- Frage 5 (geklaert 2026-06-16): Fachlicher Endzustand ist erreicht, wenn zu einem Hersteller alle Vertragsdistributoren hinterlegt sind.
- Frage 6 (geklaert 2026-06-16): Die Matrix wird angepasst, wenn notwendig. Bei einer Sperre muss die Matrix nicht angepasst werden.
- Frage 7 (geklaert 2026-06-16): Die Funktion "Erweiterung des Lieferantenkatalogs" wird einmal woechentlich von einem Einkaeufer aufgerufen.
- Frage 8 (geklaert 2026-06-16): Broker werden nicht automatisch angefragt. Auf der Kreditorenkarte wird "Nicht anfragen" hinterlegt; Anfragen werden manuell erstellt.
- Frage 9 (geklaert 2026-06-16): Die Matrix folgt der Realitaet. Wenn ein Lieferant Vertragsdistributor fuer einen Hersteller ist, wird er entsprechend in der Hersteller-Lieferantenmatrix hinterlegt.
- Frage 10 (geklaert 2026-06-16): Wenn die Vertragsdistributor-Eigenschaft unklar ist, prueft der Einkaeufer auf der Herstellerseite nach.

## Validierung
- Letzte Bestätigung durch: Thomas (Einkaufsleiter)
- Bestätigt am: 2026-05-08
- Statusbegründung: Mechanismus, wesentliche Ausloeser, Pflegeverantwortung durch die Einkaeufer, Endzustand, Entscheidungskriterium Vertragsdistributor, Pruefung auf Herstellerseite bei Unklarheit, Sperrlogik, Entfernungswirkung, woechentlicher Funktionsaufruf und Broker-Ausnahme beschrieben
- Nächster Vertiefungsschritt: BPMN-Fluesse validieren und Zeichnung pruefen
