---
id: EK-021
abteilung: Einkauf
ebene: L3
cluster: Bestelländerung & Steuerung
prozessname: Liefertermin vorziehen
status: beschrieben
vollstaendigkeit_pct: 55
owner_rolle: Einkäufer
letzte_aktualisierung: 2026-05-09
---

# Liefertermin vorziehen

## Kurzbild
- Zweck / Ergebnis: Ein bereits bestätigter Liefertermin wird beim Lieferanten früher angefordert
- In Scope: Änderung Liefertermin in Navision, Kommunikation mit Lieferant, neue AB anfordern
- Out of Scope: Erstbestellung (→ EK-006), Sonderbeschaffung bei Nicht-Machbarkeit (→ EK-006)

## Einordnung
- Abteilung: Einkauf
- Ebene: L3
- Cluster: Bestelländerung & Steuerung
- E2E-Kontext: Make2Stock, Order2Delivery, ETO
- Vorprozess(e): EK-012 Fehlteile-Meeting
- Folgeprozess(e): EK-008 Auftragsbestätigung pflegen (neue AB)
- Trigger: Fehlteile-Meeting identifiziert kritisches Teil mit zu spätem Liefertermin

## Input
- Input 1: Bestehende Bestellung mit zu spätem Termin
- Input 2: Entscheidung aus Fehlteile-Meeting

## Output
- Output 1: Geänderter Liefertermin in Navision
- Output 2: Neue AB vom Lieferanten mit vorgezogenem Termin

## Rollen
- Hauptrolle / Owner: Einkäufer
- Beteiligte Rollen: Lieferant
- Externe Partner: Lieferant

## Systeme und Daten
- Systeme / Masken / Listen: Navision – Bestellformular
- Wichtige Datenobjekte / Felder: Liefertermin, AB-Nummer

## Wesentliche Schritte
1. Einkäufer kontaktiert Lieferanten (Telefon oder Mail)
2. Liefertermin in Navision anpassen
3. Neue AB mit vorgezogenem Termin anfordern
4. Bestellung nur erneut versenden wenn Lieferant es verlangt

## Entscheidungen und Regeln
- Manuelle Ermessensentscheidungen: Ist Vorziehung realistisch? Welcher neue Termin?
- Fallback: Wenn nicht möglich → Eilbestellung anderer Quelle oder FA-Verschiebung

## Varianten, Ausnahmen und Fehlerfälle
- Ausnahme: Lieferant kann nicht vorziehen → Eskalation zu EK-012

## Offene Fragen
- Frage 1: Wie wird dokumentiert, ob der Lieferant zugesagt hat?

## Validierung
- Letzte Bestätigung durch: Thomas (Einkaufsleiter)
- Bestätigt am: 2026-05-09
- Statusbegründung: Ablauf bekannt, Dokumentation offen
- Nächster Vertiefungsschritt: Dokumentation und Fallback klären
