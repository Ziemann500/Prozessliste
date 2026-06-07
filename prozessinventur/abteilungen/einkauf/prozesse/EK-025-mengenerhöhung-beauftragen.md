---
id: EK-025
abteilung: Einkauf
ebene: L3
cluster: Bestelländerung & Steuerung
prozessname: Bestellmenge erhöhen
status: kandidat
vollstaendigkeit_pct: 30
owner_rolle: Einkäufer
letzte_aktualisierung: 2026-05-09
---

# Bestellmenge erhöhen

## Kurzbild
- Zweck / Ergebnis: Die Menge einer bereits ausgelösten Bestellung wird nachträglich erhöht
- In Scope: Mengenanpassung in Navision, Lieferant informieren, neue AB
- Out of Scope: Neue Bestellung für denselben Artikel (→ EK-006)

## Einordnung
- Abteilung: Einkauf
- Ebene: L3
- Cluster: Bestelländerung & Steuerung
- E2E-Kontext: Make2Stock, Procure2Stock
- Vorprozess(e): Bedarfserhöhung (Fertigungsauftrag, Bestandskorrektur); oder Kollegin 3 meldet AB-Abweichung an Einkäufer (EK-008)
- Folgeprozess(e): EK-008 Auftragsbestätigung pflegen
- Trigger: Mehrbedarf entsteht nach bereits ausgelöster Bestellung

## Input
- Input 1: Bestehende Bestellung
- Input 2: Neuer höherer Bedarf

## Output
- Output 1: Erhöhte Bestellmenge in Navision
- Output 2: Neue AB vom Lieferanten

## Rollen
- Hauptrolle / Owner: Einkäufer
- Externe Partner: Lieferant

## Systeme und Daten
- Systeme / Masken / Listen: Navision – Bestellformular

## Offene Fragen
- Frage 1: Ändert sich der Preis bei Mengenerhöhung (Preisstaffel)?
- Frage 2: Wann wird eine neue Bestellung angelegt statt die bestehende erhöht?

## Validierung
- Letzte Bestätigung durch: Thomas (Einkaufsleiter)
- Bestätigt am: 2026-05-09
- Statusbegründung: Prozess bestätigt als existent, Details offen
- Nächster Vertiefungsschritt: Preisstaffellogik und Abgrenzung zur Neubestellung klären
