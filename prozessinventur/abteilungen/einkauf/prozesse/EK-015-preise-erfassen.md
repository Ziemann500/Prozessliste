---
id: EK-015
abteilung: Einkauf
ebene: L3
cluster: Stammdaten / Preise / Konditionen / Zuordnungslogik
prozessname: Angebotspreise erfassen
status: beschrieben
vollstaendigkeit_pct: 65
owner_rolle: System (Routine) / Einkäuferin (Kollegin 3)
letzte_aktualisierung: 2026-05-08
---

# Angebotspreise erfassen

## Kurzbild
- Zweck / Ergebnis: Angebotene Preise, Staffeln und Lieferzeiten werden in die Preisdatenbank in Navision übernommen
- In Scope: Automatischer Import (Excel-Rückantwort) und manuelle Erfassung (schriftliche Angebote)
- Out of Scope: Anfrageerstellung (→ EK-004), Lieferantenentscheidung (→ EK-005)

## Einordnung
- Abteilung: Einkauf
- Ebene: L3
- Cluster: Stammdaten / Preise / Konditionen / Zuordnungslogik
- E2E-Kontext: Procure2Stock, Make2Stock
- Vorprozess(e): EK-004 Anfragen erstellen und versenden
- Folgeprozess(e): EK-005 Angebote auswerten und Lieferant auswählen
- Trigger: Angebotsantwort des Lieferanten geht ein (Excel oder schriftlich)

## Input
- Input 1: Ausgefüllte Excel-Anfragelistе vom Lieferanten (strukturiert)
- Input 2: Schriftliches Angebot vom Lieferanten (PDF, Word, etc.)

## Output
- Output 1: Preisdatenbank in Navision mit Staffelpreisen und Lieferzeiten aktualisiert

## Rollen
- Hauptrolle / Owner: System (Routine, bei Excel-Rückantwort) / Einkäuferin Kollegin 3 (bei schriftlichem Angebot)
- Beteiligte Rollen: keine weiteren
- Externe Partner: Lieferant

## Systeme und Daten
- Systeme / Masken / Listen: Navision – Preisdatenbank, Import-Routine; Excel
- Wichtige Datenobjekte / Felder: Preis, Staffelpreise, Lieferzeit, Lieferant, Artikel
- Relevante Stammdaten: Lieferant, Herstellerartikel, Lieferantenteil

## Wesentliche Schritte
**Weg A (automatisch):**
1. Lieferant füllt Excel-Anfrageliste aus und schickt sie zurück
2. Routine importiert Preise, Staffeln und Lieferzeit in Preisdatenbank

**Weg B (manuell):**
1. Lieferant schickt schriftliches Angebot (PDF/Word)
2. Kollegin 3 trägt Preise, Staffeln und Lieferzeit manuell in Navision ein

## Entscheidungen und Regeln
- Keine Entscheidung in diesem Schritt — reine Datenübernahme
- Offene Frage: Werden Plausibilitätsprüfungen beim Import durchgeführt?

## Varianten, Ausnahmen und Fehlerfälle
- Variante A: Excel-Rückantwort → automatischer Import
- Variante B: Schriftliches Angebot → manuelle Erfassung
- Medienbruch (Weg B): schriftliches Angebot → manuelle Übertragung

## Offene Fragen
- Frage 1: Gibt es eine Prüfung beim automatischen Import (Plausibilität, Vollständigkeit)?
- Frage 2: Was passiert, wenn ein Lieferant weder Excel zurückschickt noch ein schriftliches Angebot sendet?

## Validierung
- Letzte Bestätigung durch: Thomas (Einkaufsleiter)
- Bestätigt am: 2026-05-08
- Statusbegründung: Beide Wege beschrieben, Importvalidierung offen
- Nächster Vertiefungsschritt: Importprüfung und Ausnahmebehandlung klären
