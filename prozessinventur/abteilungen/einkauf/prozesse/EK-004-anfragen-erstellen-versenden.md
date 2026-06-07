---
id: EK-004
abteilung: Einkauf
ebene: L3
cluster: Anfragewesen / RFQ
prozessname: Anfragen erstellen und versenden
status: kandidat
vollstaendigkeit_pct: 55
owner_rolle: System (automatisch) / Einkäufer
letzte_aktualisierung: 2026-05-08
---

# Anfragen erstellen und versenden

## Kurzbild
- Zweck / Ergebnis: Preisanfragen werden automatisch an die relevanten Lieferanten versendet
- In Scope: Erzeugung der Anfragedokumente, automatischer Mailversand
- Out of Scope: Angebotsauswertung, Lieferantenentscheidung

## Einordnung
- Abteilung: Einkauf
- Ebene: L3
- Cluster: Anfragewesen / RFQ
- E2E-Kontext: Procure2Stock, Make2Stock
- Vorprozess(e): EK-003 Einkaufsmenge festlegen
- Folgeprozess(e): EK-005 Angebote auswerten und Lieferant auswählen
- Trigger: Bestellmenge festgelegt, Anfrage wird ausgelöst

## Input
- Input 1: Bedarfsposition mit festgelegter Menge
- Input 2: Lieferantenzuordnung (Artikel → freigegebene Herstellerartikel → Lieferanten)

## Output
- Output 1: Versendete Anfragen per Mail an alle zugeordneten Lieferanten
- Output 2: Flowfield "Menge in Anfrage" zeigt offene Anfragemengen

## Rollen
- Hauptrolle / Owner: System (Routine) / Einkäufer (Auslösung)
- Beteiligte Rollen: keine weiteren
- Externe Partner: Lieferanten (Empfänger)

## Systeme und Daten
- Systeme / Masken / Listen: Navision – Anfrage-Routine, Mailversand (custom)
- Wichtige Datenobjekte / Felder: Flowfield "Menge in Anfrage", Lieferantenzuordnung
- Relevante Stammdaten: Artikel → Herstellerartikel → Lieferanten, Mailadresse Lieferant

## Wesentliche Schritte
1. Routine erzeugt Anfragedokumente aus den Bedarfspositionen
2. Anfragen werden automatisch per Mail an alle zugeordneten Lieferanten versendet
3. Flowfield "Menge in Anfrage" zählt offene Anfragen herunter

## Entscheidungen und Regeln
- Regel / Logik: Anfrage geht an alle zum Artikel freigegebenen Lieferanten
- Indikator für vollständigen Angebotseingang: Flowfield "Menge in Anfrage" = 0

## Varianten, Ausnahmen und Fehlerfälle
- Ausnahme: Was passiert, wenn ein Lieferant nicht antwortet?
- Medienbruch: Angebote kommen per Mail zurück — Erfassung unklar (manuell oder automatisch?)

## Offene Fragen
- Frage 1: Wie werden eingegangene Angebote erfasst — manuell eingetragen oder automatisch eingelesen?
- Frage 2: Gibt es eine Frist oder Erinnerung, wenn Angebote ausbleiben?
- Frage 3: Können auch manuelle Einzelanfragen erstellt werden?

## Validierung
- Letzte Bestätigung durch: Thomas (Einkaufsleiter)
- Bestätigt am: 2026-05-07
- Statusbegründung: Versandweg klar, Angebotseingang noch offen
- Nächster Vertiefungsschritt: Angebotserfassung klären
