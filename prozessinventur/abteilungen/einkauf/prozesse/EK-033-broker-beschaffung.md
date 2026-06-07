---
id: EK-033
abteilung: Einkauf
ebene: L3
cluster: Lieferanten- und Herstellerauswahl
prozessname: Broker-Beschaffung durchführen
status: beschrieben
vollstaendigkeit_pct: 70
owner_rolle: Einkäufer
letzte_aktualisierung: 2026-05-14
---

# Broker-Beschaffung durchführen

## Kurzbild
- Zweck / Ergebnis: Elektronikbauteile werden ausnahmsweise bei einem Broker beschafft, wenn kein Vertragsdistributor liefern kann
- In Scope: Entscheidung, Bestellung, Datecode-Freigabe bei alter Ware, Entwicklung informieren, WE-Routing zur Entwicklung
- Out of Scope: Standardbeschaffung über Vertragsdistributoren (→ EK-006)

## Einordnung
- Abteilung: Einkauf
- Ebene: L3
- Cluster: Lieferanten- und Herstellerauswahl
- E2E-Kontext: Procure2Stock, Make2Stock
- Vorprozess(e): EK-005 Angebote auswerten / Lieferant auswählen — Vertragsdistributor kann nicht liefern
- Folgeprozess(e): EK-006 Bestellung auslösen; Wareneingang (Lager, Sonderpfad → Entwicklung)
- Trigger: Beschaffungsproblem bei Elektronik — kein Vertragsdistributor lieferfähig

## Grundregel
- Elektronik darf grundsätzlich nur bei Vertragsdistributoren gekauft werden
- Broker-Kauf ist nur bei nachgewiesenem Beschaffungsproblem zulässig

## Input
- Input 1: Bestellvorschlagsposition oder Bedarf, für die kein Vertragsdistributor liefern kann
- Input 2: Broker-Angebot
- Input 3: Ggf. Datecode-Angabe des Brokers (bei alter Ware)

## Output
- Output 1: Bestellung beim Broker in Navision — Einkaufszeile mit Markierung (Anforderung: WE → Entwicklung)
- Output 2: Benachrichtigung der Entwicklung bei Bestellauslösung
- Output 3: Ggf. Datecode-Freigabe durch Entwicklung (vor Bestellung)
- Output 4: Ware beim WE direkt an Entwicklung zur Prüfung weitergeleitet

## Rollen
- Hauptrolle / Owner: Einkäufer — entscheidet selbst über Broker-Kauf
- Beteiligte Rollen: Entwicklung (Information bei Bestellung; Datecode-Freigabe bei alter Ware)
- Externe Partner: Broker

## Systeme und Daten
- Systeme / Masken / Listen: Navision – Einkaufszeile (Anforderungsfeld für WE-Routing)
- Wichtige Datenobjekte / Felder: Anforderung/Markierung in der Einkaufszeile, Datecode
- Relevante Stammdaten: freigegebener Herstellerartikel (Entwicklung), Broker als Lieferant

## Wesentliche Schritte
1. Einkäufer stellt fest: kein Vertragsdistributor lieferfähig → Broker-Kauf nötig
2. (Variante: alte Ware) Datecode des Brokers prüfen → Entwicklung um Freigabe bitten
3. Bestellung in Navision anlegen mit Markierung in der Einkaufszeile (WE → Entwicklung)
4. Entwicklung bei Bestellauslösung informieren
5. Bei Wareneingang: Lager leitet Ware direkt an Entwicklung weiter (kein Standard-WE-Pfad)
6. Entwicklung prüft Ware → entweder Freigabe zur Einlagerung (normaler Lagerweg) oder Reklamation

## Entscheidungen und Regeln
- Entscheidung 1: Einkäufer — liegt ein Beschaffungsproblem vor? (keine Freigabe nötig)
- Entscheidung 2: Ist die Ware sehr alt (Datecode)? → Entwicklung muss Datecode freigeben, bevor bestellt wird
- Regel: Einkaufszeile muss Markierung tragen, damit WE die Ware korrekt routet

## Varianten, Ausnahmen und Fehlerfälle
- Variante 1: Normale Broker-Ware → Einkäufer entscheidet, Entwicklung wird informiert
- Variante 2: Sehr alte Ware (alter Datecode) → Entwicklung gibt Datecode frei, bevor Bestellung ausgelöst wird
- Nach Entwicklungsprüfung: Freigabe → Einlagerung (normaler Lagerweg); oder Ablehnung → Reklamation (→ EK-016)

## Offene Fragen
- Frage 1 (geklärt 2026-05-14): Nach Prüfung durch Entwicklung → Einlagerung oder Reklamation (EK-016)
- Frage 2 (offen): Wie ist der Broker in Navision gelistet — eigene Lieferantenzeile oder Sondereintrag?
- Frage 3 (offen): Gibt es eine Definition, ab welchem Datecode die Ware als "sehr alt" gilt?

## Validierung
- Letzte Bestätigung durch: Thomas (Einkaufsleiter)
- Bestätigt am: 2026-05-14
- Statusbegründung: Kernprozess vollständig beschrieben inkl. Folgepfad; kleinere Details (Navision-Lieferantenzeile, Datecode-Grenzwert) offen
- Nächster Vertiefungsschritt: Lager-Sonderpfad bei Broker-WE im Lager-Interview vertiefen
