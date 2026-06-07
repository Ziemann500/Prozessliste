---
id: EK-009
abteilung: Einkauf
ebene: L3
cluster: Terminverfolgung / Engpass / Fehlteile / Eskalation
prozessname: AB-Anmahnungen versenden
status: beschrieben
vollstaendigkeit_pct: 60
owner_rolle: System (Routine) / Einkäuferin (Kollegin 3)
letzte_aktualisierung: 2026-05-08
---

# AB-Anmahnungen versenden

## Kurzbild
- Zweck / Ergebnis: Lieferanten ohne bestätigten Liefertermin werden automatisch per Mail angemahnt
- In Scope: Wöchentliche Routine, Mailversand
- Out of Scope: Lieferterminüberwachung (→ EK-010)

## Einordnung
- Abteilung: Einkauf
- Ebene: L3
- Cluster: Terminverfolgung / Engpass / Fehlteile / Eskalation
- E2E-Kontext: Procure2Stock, Make2Stock
- Vorprozess(e): EK-006 Bestellung auslösen, EK-008 AB pflegen
- Folgeprozess(e): EK-008 AB pflegen (nach Eingang der Terminbestätigung)
- Trigger: Wöchentlicher Aufruf der Routine (manuell gestartet oder automatisch — tbd)

## Input
- Input 1: Bestellungen ohne bestätigten Liefertermin in Navision

## Output
- Output 1: Mahnung per Mail an Lieferanten

## Rollen
- Hauptrolle / Owner: Einkäuferin (Kollegin 3)
- Beteiligte Rollen: keine weiteren
- Externe Partner: Lieferant

## Systeme und Daten
- Systeme / Masken / Listen: Navision – Routine für AB-Überwachung
- Wichtige Datenobjekte / Felder: Liefertermin (bestätigt), AB-Nummer

## Wesentliche Schritte
1. Wöchentliche Routine prüft Bestellungen ohne bestätigten Liefertermin
2. Mahnung wird automatisch per Mail an Lieferanten versendet

## Entscheidungen und Regeln
- Regel: Routine läuft wöchentlich
- Manuelle Ermessensentscheidungen: keine bekannt

## Varianten, Ausnahmen und Fehlerfälle
- Ausnahme: Was passiert, wenn Lieferant dauerhaft nicht antwortet?

## Offene Fragen
- Frage 1: Wird die Routine manuell gestartet oder läuft sie automatisch?
- Frage 2: Gibt es einen Eskalationspfad, wenn trotz Mahnung kein Termin kommt?

## Validierung
- Letzte Bestätigung durch: Thomas (Einkaufsleiter)
- Bestätigt am: 2026-05-08
- Statusbegründung: Ablauf beschrieben, Eskalation offen
- Nächster Vertiefungsschritt: Eskalationspfad bei dauerhaft fehlender AB klären
