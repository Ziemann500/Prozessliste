---
id: EK-024
abteilung: Einkauf
ebene: L3
cluster: Bestelländerung & Steuerung
prozessname: Bestellposition stornieren
status: kandidat
vollstaendigkeit_pct: 30
owner_rolle: Einkäufer
letzte_aktualisierung: 2026-05-09
---

# Bestellposition stornieren

## Kurzbild
- Zweck / Ergebnis: Eine bereits ausgelöste Bestellposition wird beim Lieferanten storniert
- In Scope: Stornierung in Navision, Kommunikation mit Lieferant, Stornoregelung prüfen
- Out of Scope: Rahmenbestellung-Storno (→ EK-017, eigene Stornologik)

## Einordnung
- Abteilung: Einkauf
- Ebene: L3
- Cluster: Bestelländerung & Steuerung
- E2E-Kontext: Make2Stock, Order2Delivery
- Vorprozess(e): Bedarfsänderung, Fertigungsauftrag storniert, Projektänderung; oder Kollegin 3 meldet AB-Abweichung an Einkäufer (EK-008)
- Folgeprozess(e): ggf. EK-006 Neubestellung bei anderem Lieferanten
- Trigger: Bedarf entfällt (z. B. Fertigungsauftrag oder Kundenauftrag storniert) oder Lieferant kann Bestellung nicht erfüllen → Einkäufer entscheidet

## Input
- Input 1: Bestehende Bestellung mit nicht mehr benötigter Position

## Output
- Output 1: Stornierte Bestellposition in Navision
- Output 2: Bestätigung vom Lieferanten (Storno akzeptiert)
- Output 3: Ggf. Stornokostenrechnung des Lieferanten

## Rollen
- Hauptrolle / Owner: Einkäufer
- Externe Partner: Lieferant

## Systeme und Daten
- Systeme / Masken / Listen: Navision – Bestellformular

## Offene Fragen
- Frage 1: Gibt es Stornobedingungen mit Lieferanten — ab wann fallen Stornokosten an?
- Frage 2: Wie wird das in Navision abgebildet — gelöscht oder gesperrt?
- Frage 3: Wer entscheidet ob storniert wird — Einkäufer allein oder mit Rücksprache?

## Validierung
- Letzte Bestätigung durch: Thomas (Einkaufsleiter)
- Bestätigt am: 2026-05-09
- Statusbegründung: Prozess bestätigt als existent, Details offen
- Nächster Vertiefungsschritt: Stornobedingungen und Navision-Abbildung klären
