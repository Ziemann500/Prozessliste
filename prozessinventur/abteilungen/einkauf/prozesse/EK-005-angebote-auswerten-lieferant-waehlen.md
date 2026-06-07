---
id: EK-005
abteilung: Einkauf
ebene: L3
cluster: Lieferanten- und Herstellerauswahl
prozessname: Angebote auswerten und Lieferant auswählen
status: kandidat
vollstaendigkeit_pct: 55
owner_rolle: Einkäufer
letzte_aktualisierung: 2026-05-08
---

# Angebote auswerten und Lieferant auswählen

## Kurzbild
- Zweck / Ergebnis: Aus den eingegangenen Angeboten wird der Lieferant (oder eine Aufteilung) festgelegt
- In Scope: Systemvorschlag prüfen, Entscheidung treffen, ggf. Splittung
- Out of Scope: Preisverhandlung, Bestellauslösung

## Einordnung
- Abteilung: Einkauf
- Ebene: L3
- Cluster: Lieferanten- und Herstellerauswahl
- E2E-Kontext: Procure2Stock, Make2Stock
- Vorprozess(e): EK-004 Anfragen erstellen und versenden
- Folgeprozess(e): EK-006 Bestellung aus Bestellvorschlag erzeugen
- Trigger: Alle Angebote eingegangen (Flowfield "Menge in Anfrage" = 0)

## Input
- Input 1: Eingegangene Angebote (Preise, Lieferzeiten)
- Input 2: Systemvorschlag (bester Preis mit rechtzeitiger Lieferzeit)
- Input 3: Preisstaffeln im System

## Output
- Output 1: Ausgewählter Lieferant (oder Aufteilung auf mehrere Lieferanten)
- Output 2: Festgelegte Menge je Lieferant

## Rollen
- Hauptrolle / Owner: Einkäufer
- Beteiligte Rollen: Einkaufsleiter (bei Unsicherheit oder großen Abweichungen)
- Externe Partner: keine

## Systeme und Daten
- Systeme / Masken / Listen: Navision – Bestellvorschlag, Angebotsmaske
- Wichtige Datenobjekte / Felder: Angebotspreis, Lieferzeit, Systemvorschlag, Preisstaffel
- Relevante Stammdaten: Lieferanten-Artikel, Preisstaffeln

## Wesentliche Schritte
1. Prüfen, ob alle Angebote eingegangen sind (Flowfield = 0)
2. Systemvorschlag sichten (günstigster Preis mit rechtzeitiger Lieferzeit)
3. Einkäufer trifft Entscheidung (Systemvorschlag folgen oder abweichen)
4. Ggf. Splittung: Teilmenge kurzfristig beim schnellen Lieferanten, Rest beim günstigsten

## Entscheidungen und Regeln
- Entscheidung 1: Systemvorschlag akzeptieren oder manuell abweichen?
- Entscheidung 2: Gesamtmenge bei einem Lieferanten oder aufteilen?
- Manuelle Ermessensentscheidungen: Lieferantentreue, Qualitätserfahrung, Lieferrisiko

## Varianten, Ausnahmen und Fehlerfälle
- Variante: Splittung — Teilmenge dringend beim schnellen Lieferanten, Rest günstig
- Ausnahme: Kein Angebot eingegangen → tbd (Eskalation? Mahnroutine?)
- Ausnahme: Alle Angebote zu teuer oder zu lange Lieferzeit → tbd

## Offene Fragen
- Frage 1: Was passiert, wenn kein Angebot eingegangen ist — gibt es eine automatische Erinnerung?
- Frage 2: Gibt es eine Dokumentationspflicht für Abweichungen vom Systemvorschlag?
- Frage 3: Wie wird die Splittentscheidung im System erfasst?

## Validierung
- Letzte Bestätigung durch: Thomas (Einkaufsleiter)
- Bestätigt am: 2026-05-07
- Statusbegründung: Entscheidungslogik bekannt, Ausnahmen offen
- Nächster Vertiefungsschritt: Ausnahmen bei fehlendem Angebot klären
