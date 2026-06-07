---
id: EK-022
abteilung: Einkauf
ebene: L3
cluster: Stammdaten / Preise / Konditionen / Zuordnungslogik
prozessname: Neuen Lieferanten qualifizieren und anlegen
status: beschrieben
vollstaendigkeit_pct: 65
owner_rolle: Verwaltung (Anlage) / Einkauf (Qualifikation)
letzte_aktualisierung: 2026-05-09
---

# Neuen Lieferanten qualifizieren und anlegen

## Kurzbild
- Zweck / Ergebnis: Ein neuer Lieferant wird geprüft, ggf. qualifiziert und in Navision angelegt, bevor die erste Bestellung ausgelöst wird
- In Scope: Gespräch mit Lieferant, Zertifizierungsprüfung, Anlage in Navision durch Verwaltung — primär für Händler/Distributoren
- Out of Scope: Fertigungslieferanten (deren Qualifikation läuft indirekt über Teilefreigabe → EK-013); Aufnahme in Matrix (→ EK-014); erste Bestellung (→ EK-006)

## Einordnung
- Abteilung: Einkauf (Qualifikation), Verwaltung (Anlage)
- Ebene: L3
- Cluster: Stammdaten / Preise / Konditionen / Zuordnungslogik
- E2E-Kontext: Procure2Stock
- Vorprozess(e): Lieferantenbesuch oder Marktrecherche (→ EK-018)
- Folgeprozess(e): EK-014 Hersteller-Lieferantenmatrix pflegen
- Trigger: Neuer Lieferant soll erstmals beliefern

## Input
- Input 1: Lieferantendaten (Name, Adresse, Kontakt)
- Input 2: Zertifizierungsnachweis (z. B. ISO)

## Output
- Output 1: Lieferant in Navision angelegt (durch Verwaltung)
- Output 2: Qualifikation informell bestätigt (nicht dokumentiert)

## Rollen
- Hauptrolle / Owner: Verwaltung (Systemanlage), Einkauf (Qualifikationsgespräch)
- Beteiligte Rollen: Lieferant
- Externe Partner: Lieferant

## Systeme und Daten
- Systeme / Masken / Listen: Navision – Lieferantenstamm
- Wichtige Datenobjekte / Felder: Lieferantenname, Adresse, Zahlungsbedingungen, Mailadresse

## Wesentliche Schritte
1. Einkäufer entscheidet, dass ein neuer Lieferant sinnvoll ist
2. ISO 9001-Zertifizierung des Lieferanten prüfen
3. Verwaltung legt Lieferanten in Navision an
4. Einkauf nimmt Lieferanten in Hersteller-Lieferantenmatrix auf (→ EK-014)
5. Erste Bestellung kann ausgelöst werden (→ EK-006)

## Entscheidungen und Regeln
- Entscheidung: Einkäufer — ist der neue Lieferant sinnvoll?
- Regel: ISO 9001-Zertifizierung wird geprüft; kein hartes Ausschlusskriterium — Einkäufer entscheidet bei fehlender Zertifizierung, ob der Lieferant trotzdem genutzt wird
- Regel: Anlage immer durch Verwaltung, vor erster Bestellung

## Varianten, Ausnahmen und Fehlerfälle
- Variante A: Händler / Distributor → Qualifikation durch Einkauf (dieser Prozess)
- Variante B: Fertigungslieferant → Qualifikation indirekt über Entwicklung via Teilefreigabe; kein separater Einkaufsprozess
- Variante: Kein ISO 9001 → Einkäufer entscheidet, ob Lieferant trotzdem genutzt wird (kein hartes Ausschlusskriterium)

## Offene Fragen
- Frage 1 (geklärt 2026-05-14): Pflichtkriterium ist ISO 9001; Entscheidung liegt beim Einkäufer
- Frage 2 (offen): Wie wird die ISO-Zertifizierung geprüft — Zertifikat anfordern, Online-Check?
- Frage 3 (geklärt 2026-05-14): Kein ISO 9001 → kein hartes Ausschlusskriterium; Einkäufer entscheidet

## Validierung
- Letzte Bestätigung durch: Thomas (Einkaufsleiter)
- Bestätigt am: 2026-05-09
- Statusbegründung: Prozess existiert, ist aber weitgehend informell und nicht dokumentiert
- Nächster Vertiefungsschritt: Mindestanforderungen und Entscheidungskriterien klären
