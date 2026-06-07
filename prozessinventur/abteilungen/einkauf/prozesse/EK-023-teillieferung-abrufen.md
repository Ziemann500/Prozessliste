---
id: EK-023
abteilung: Einkauf
ebene: L3
cluster: Bestelländerung & Steuerung
prozessname: Teillieferung vorab abrufen
status: kandidat
vollstaendigkeit_pct: 35
owner_rolle: Einkäufer
letzte_aktualisierung: 2026-05-09
---

# Teillieferung vorab abrufen

## Kurzbild
- Zweck / Ergebnis: Ein Teil der bestellten Menge wird früher als der Rest angefordert
- In Scope: Teilmenge definieren, Lieferant informieren, Bestellung anpassen
- Out of Scope: Vollständige Vorziehung (→ EK-021)

## Einordnung
- Abteilung: Einkauf
- Ebene: L3
- Cluster: Bestelländerung & Steuerung
- E2E-Kontext: Make2Stock, Order2Delivery
- Vorprozess(e): EK-012 Fehlteile-Meeting
- Folgeprozess(e): EK-008 Auftragsbestätigung pflegen
- Trigger: Fehlteile-Meeting — Teilmenge wird dringend benötigt, Rest kann warten

## Input
- Input 1: Bestehende Bestellung mit Gesamtmenge
- Input 2: Dringend benötigte Teilmenge aus Fehlteile-Meeting

## Output
- Output 1: Geänderte Bestellung (Teilmenge früher, Rest ursprünglicher Termin)
- Output 2: Neue AB für Teillieferung

## Rollen
- Hauptrolle / Owner: Einkäufer
- Externe Partner: Lieferant

## Systeme und Daten
- Systeme / Masken / Listen: Navision – Bestellformular
- Wichtige Datenobjekte / Felder: Menge, Liefertermin, Bestellzeilen

## Offene Fragen
- Frage 1: Wird die Bestellung in Navision aufgeteilt (zwei Zeilen) oder nur kommentiert?
- Frage 2: Entstehen Mehrkosten durch Teillieferung — wer trägt die?

## Validierung
- Letzte Bestätigung durch: Thomas (Einkaufsleiter)
- Bestätigt am: 2026-05-09
- Statusbegründung: Prozess bestätigt, Details noch offen
- Nächster Vertiefungsschritt: Navision-Abbildung und Kostenfrage klären
