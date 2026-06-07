---
id: EK-014
abteilung: Einkauf
ebene: L3
cluster: Stammdaten / Preise / Konditionen / Zuordnungslogik
prozessname: Hersteller-Lieferantenmatrix pflegen
status: beschrieben
vollstaendigkeit_pct: 60
owner_rolle: Einkauf
letzte_aktualisierung: 2026-05-08
---

# Hersteller-Lieferantenmatrix pflegen

## Kurzbild
- Zweck / Ergebnis: Zuordnung von Lieferanten zu freigegebenen Herstellerartikeln wird aktuell gehalten
- In Scope: Pflege der Matrix in Navision, automatische Erzeugung von Lieferanteneinträgen, manuelle Ergänzungen
- Out of Scope: Freigabe neuer Herstellerartikel (→ EK-013)

## Einordnung
- Abteilung: Einkauf
- Ebene: L3
- Cluster: Stammdaten / Preise / Konditionen / Zuordnungslogik
- E2E-Kontext: Procure2Stock, Make2Stock
- Vorprozess(e): EK-013 Herstellerartikel freigeben
- Folgeprozess(e): EK-004 Anfragen erstellen (nutzt Lieferantenzuordnung)
- Trigger: Neuer freigegebener Herstellerartikel, Lieferantenbesuch, Linecard-Änderung

## Input
- Input 1: Freigegebener Herstellerartikel in Navision
- Input 2: Linecard des Lieferanten (besprochen bei Lieferantenbesuchen)

## Output
- Output 1: Aktualisierte Hersteller-Lieferantenmatrix in Navision
- Output 2: Automatisch erzeugte Lieferanteneinträge aus der Matrix
- Output 3: Manuell ergänzte Lieferantenteile (mit Verbindung zur Herstellerzeile)

## Rollen
- Hauptrolle / Owner: Einkauf (Einkaufsleiter oder Einkäufer — tbd)
- Beteiligte Rollen: keine weiteren intern
- Externe Partner: Lieferant (Linecard-Information)

## Systeme und Daten
- Systeme / Masken / Listen: Navision – Hersteller-Lieferantenmatrix
- Wichtige Datenobjekte / Felder: Herstellerartikel, Lieferant, Lieferantenteil, Verbindung Hersteller↔Lieferant
- Relevante Stammdaten: Lieferantenstamm, Herstellerartikel

## Wesentliche Schritte
1. Lieferantenbesuch oder Linecard-Änderung liegt vor
2. Einkauf prüft und ergänzt die Matrix in Navision
3. Routine erzeugt automatisch Lieferanteneinträge aus der Matrix
4. Ggf. manuelle Ergänzung weiterer Lieferantenteile mit Verbindung zur Herstellerzeile

## Entscheidungen und Regeln
- Regel: Nur Lieferanten, die in der Matrix hinterlegt sind, erscheinen als Anfrageziel
- Manuelle Ermessensentscheidungen: Aufnahme neuer Lieferanten in die Matrix

## Varianten, Ausnahmen und Fehlerfälle
- Ausnahme: Broker — tbd, ob in Matrix oder als Ausnahme behandelt
- Medienbruch: Linecard kommt mündlich aus Lieferantenbesuch → manuelle Pflege

## Offene Fragen
- Frage 1: Wer im Einkauf pflegt die Matrix konkret?
- Frage 2: Wie regelmäßig werden Lieferantenbesuche gemacht, und gibt es dafür einen eigenen Prozess?
- Frage 3: Was passiert, wenn ein Lieferant aus der Matrix entfernt wird — laufende Anfragen?

## Validierung
- Letzte Bestätigung durch: Thomas (Einkaufsleiter)
- Bestätigt am: 2026-05-08
- Statusbegründung: Mechanismus beschrieben, Detailzuständigkeiten und Ausnahmen offen
- Nächster Vertiefungsschritt: Broker-Handling und Pflegezuständigkeit klären
