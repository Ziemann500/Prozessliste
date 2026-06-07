---
id: EK-030
abteilung: Einkauf
ebene: L3
cluster: Bestelländerung & Steuerung
prozessname: Reservierungen verwalten und anlegen
status: beschrieben
vollstaendigkeit_pct: 70
owner_rolle: Einkäufer
letzte_aktualisierung: 2026-05-09
---

# Reservierungen verwalten und anlegen

## Kurzbild
- Zweck / Ergebnis: Einkauf legt auf Anfrage anderer Abteilungen Reservierungen an oder korrigiert bestehende, um Lieferungen und Produktion zu ermöglichen
- In Scope: Reservierungen anlegen, löschen, ändern auf Anfrage oder zur Korrektur
- Out of Scope: Nächtlicher automatischer Reservierungslauf (→ Lager/System), operative Reservierungslogik des ERP

## Einordnung
- Abteilung: Einkauf
- Ebene: L3
- Cluster: Bestelländerung & Steuerung
- E2E-Kontext: Order2Delivery, Make2Stock, ETO
- Vorprozess(e): Anfrage anderer Abteilung (Produktion, Vertrieb, Projektierung); oder Fehlreservierung aus nächtlichem Lauf
- Folgeprozess(e): Lieferung, Fertigungsauftrag-Ausführung
- Trigger: Andere Abteilung bittet Einkauf um Reservierung; oder Einkauf erkennt fehlerhafte Reservierung

## Input
- Input 1: Anfrage mit Artikel, Menge und Bezugsobjekt (Fertigungsauftrag oder Verkaufsauftrag)
- Input 2: Navision-Bestand, offene Bestellungen, offene Fertigungsaufträge

## Output
- Output 1: Reservierung in Navision angelegt, geändert oder gelöscht
- Output 2: Lieferung oder Produktion ist freigegeben / ermöglicht

## Rollen
- Hauptrolle / Owner: Einkäufer
- Beteiligte Rollen: Produktion, Vertrieb, Projektierung (als Anfragende)

## Systeme und Daten
- Systeme / Masken / Listen: Navision (Reservierungsmaske)
- Wichtige Datenobjekte / Felder: Artikel, Menge, Fertigungsauftrag, Verkaufsauftrag, Lagerbestand, offene Bestellungen

## Wesentliche Schritte

### Variante A: Reservierung für Fertigungsauftrag (Produktion)
1. Produktion bittet Einkauf um Reservierung für einen Fertigungsauftrag
2. Einkauf prüft verfügbare Quellen in Navision
3. Reservierung wird angelegt auf: Lagerbestand, offene Bestellungen und/oder Fertigungsaufträge
4. Produktion kann mit Fertigungsauftrag planen

### Variante B: Reservierung für Verkaufsauftrag
1. Vertrieb / Projektierung bittet Einkauf um Reservierung für einen Verkaufsauftrag
2. Einkauf prüft Lagerbestand in Navision
3. Reservierung wird angelegt — ausschließlich auf Lagerbestand (keine Bestellungen oder FA)
4. Lieferung an Kunden ist gesichert

### Variante C: Reservierung löschen oder ändern
1. Einkauf erkennt fehlerhafte oder veraltete Reservierung (z. B. nach nächtlichem Lauf)
2. Oder: Anfrage einer Abteilung, Reservierung umzubuchen
3. Einkauf löscht oder ändert Reservierung in Navision
4. Bestand wird für andere Verwendung freigegeben

## Entscheidungen und Regeln
- Fertigungsauftrag: darf auf Lager, Bestellungen und Fertigungsaufträge reserviert werden
- Verkaufsauftrag: darf nur auf Lagerbestand reserviert werden
- Einkauf hat Reservierungsrecht; andere Abteilungen haben dieses Recht nicht oder nutzen es nicht selbst

## Varianten, Ausnahmen und Fehlerfälle
- Ausnahme: Bestand nicht ausreichend → Einkauf informiert anfragende Abteilung, ggf. Fehlteile-Prozess (EK-012)
- Hinweis: Nächtlicher automatischer Reservierungslauf (Navision-System) läuft parallel — Einkauf greift bei Korrekturbedarf ein

## Offene Fragen
- Nach welchen Regeln wählt Einkauf zwischen den Reservierungsquellen (Lager vs. Bestellung vs. FA)?
- Gibt es Prioritätsregeln zwischen Fertigungsaufträgen und Verkaufsaufträgen?

## Validierung
- Letzte Bestätigung durch: Thomas (Einkaufsleiter)
- Bestätigt am: 2026-05-09
- Statusbegründung: Ablauf und Regeln klar; Priorisierungslogik zwischen Auftragstypen offen
