---
id: EK-017
abteilung: Einkauf
ebene: L3
cluster: Bestellung / Freigabe / Auslösung
prozessname: Rahmenbestellung abschließen und verwalten
status: beschrieben
vollstaendigkeit_pct: 60
owner_rolle: Einkaufsleiter / Einkäufer
letzte_aktualisierung: 2026-05-08
---

# Rahmenbestellung abschließen und verwalten

## Kurzbild
- Zweck / Ergebnis: Jahresrahmen für mechanische Teile wird vereinbart, in Tranchen abgerufen und ggf. storniert
- In Scope: Rahmenvereinbarung, Abrufsteuerung (2 Tranchen), Stornoregelung, Nachberechnung
- Out of Scope: Reguläre Einzelbestellung (→ EK-006)

## Einordnung
- Abteilung: Einkauf
- Ebene: L3
- Cluster: Bestellung / Freigabe / Auslösung
- E2E-Kontext: Make2Stock, Procure2Stock
- Vorprozess(e): EK-005 Angebote auswerten, Jahresbedarfsplanung
- Folgeprozess(e): EK-008 AB pflegen, Wareneingang (Lager)
- Trigger: Jahresbedarf für mechanisches Teil bekannt; Rahmenverhandlung mit Lieferant

## Input
- Input 1: Jahresbedarf für mechanische Teile
- Input 2: Lieferantenangebot / Konditionen

## Output
- Output 1: Rahmenbestellung in Navision (eigener Bestelltyp)
- Output 2: Erste Tranche (50 %): sofort gefertigt und abrufbereit
- Output 3: Zweite Tranche (50 %): später freigegeben
- Output 4: Bei Storno: Nachberechnung durch Lieferanten

## Rollen
- Hauptrolle / Owner: Einkaufsleiter / Einkäufer
- Beteiligte Rollen: Lieferant, ggf. Produktion (Bedarfsplanung)
- Externe Partner: Lieferant (Hersteller mechanischer Teile)

## Systeme und Daten
- Systeme / Masken / Listen: Navision — Rahmenbestellung ist eigener Bestelltyp; Abrufbestellungen werden separat dagegen erzeugt
- Wichtige Datenobjekte / Felder: Jahresbedarf, Tranchentermine, Stornoregelung, Nachberechnungslogik
- Relevante Stammdaten: Artikel, Lieferant, Preis

## Wesentliche Schritte
1. Jahresbedarf ermitteln
2. Rahmen mit Lieferant verhandeln (inkl. Stornoregelung wenn möglich)
3. Erste Tranche (50 %): Abrufbestellung gegen die Rahmenbestellung erzeugen
4. Weitere Abrufbestellungen bis Rahmenbestellung vollständig abgerufen
5. Bei Storno: Nachberechnung abwickeln

## Entscheidungen und Regeln
- Entscheidung 1: Rahmen oder Einzelbestellung? Regel: Mechanische Teile → grundsätzlich immer Jahresrahmen. Andere Teile → Rahmen wenn Bedarf zeitlich stabil und Preisvorteile erkennbar. Entscheidet Einkäufer.
- Entscheidung 2: Wann wird die nächste Abrufbestellung ausgelöst? → Einkäufer entscheidet manuell (nicht aus Bestellvorschlag)
- Regel: Stornoregelung wird wann immer möglich vereinbart
- Regel: Bei Storno steigt der Preis → Nachberechnung durch Lieferant

## Varianten, Ausnahmen und Fehlerfälle
- Ausnahme: Kein Rahmen möglich → Einzelbestellung
- Ausnahme: Storno ohne vereinbarte Stornoregelung → tbd
- Ausnahme: Bedarf ändert sich → zweite Tranche anpassen?

## Offene Fragen
- Frage 1 (geklärt 2026-05-14): Rahmenbestellung ist eigener Navision-Bestelltyp; Abrufbestellungen werden separat dagegen erzeugt bis Rahmen vollständig abgerufen
- Frage 2 (geklärt 2026-05-14): Abrufzeitpunkt entscheidet Einkäufer manuell — kein Bestellvorschlag
- Frage 3: Gibt es eine Übersicht aller offenen Rahmen?

## Validierung
- Letzte Bestätigung durch: Thomas (Einkaufsleiter)
- Bestätigt am: 2026-05-08
- Statusbegründung: Grundstruktur und Logik bekannt, technische Abbildung in Navision offen
- Nächster Vertiefungsschritt: Navision-Abbildung und Tranchensteuerung klären
