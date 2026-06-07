---
id: EK-010
abteilung: Einkauf
ebene: L3
cluster: Terminverfolgung / Engpass / Fehlteile / Eskalation
prozessname: Lieferanmahnungen versenden
status: beschrieben
vollstaendigkeit_pct: 60
owner_rolle: System (Routine) / Einkäuferin (Kollegin 3)
letzte_aktualisierung: 2026-05-08
---

# Lieferanmahnungen versenden

## Kurzbild
- Zweck / Ergebnis: Lieferanten mit überfälligen Bestellungen werden automatisch per Mail angemahnt
- In Scope: Wöchentliche Routine, Mailversand bei überschrittenem Liefertermin
- Out of Scope: Fehlteile-Meeting (→ EK-012)

## Einordnung
- Abteilung: Einkauf
- Ebene: L3
- Cluster: Terminverfolgung / Engpass / Fehlteile / Eskalation
- E2E-Kontext: Procure2Stock, Make2Stock, ETO
- Vorprozess(e): EK-008 AB pflegen
- Folgeprozess(e): EK-012 Fehlteileliste und Fehlteile-Meeting
- Trigger: Wöchentliche Routine — bestätigter Liefertermin überschritten, Ware nicht eingegangen

## Input
- Input 1: Bestellungen mit überschrittenem Liefertermin in Navision

## Output
- Output 1: Lieferanmahnung per Mail an Lieferanten
- Output 2: Ggf. neuer Liefertermin vom Lieferanten (→ wird in EK-008 erfasst)

## Rollen
- Hauptrolle / Owner: Einkäuferin (Kollegin 3)
- Beteiligte Rollen: keine weiteren
- Externe Partner: Lieferant

## Systeme und Daten
- Systeme / Masken / Listen: Navision – Routine für Lieferüberwachung
- Wichtige Datenobjekte / Felder: Liefertermin (bestätigt), Wareneingangsstatus

## Wesentliche Schritte
1. Wöchentliche Routine prüft offene Bestellungen mit überschrittenem Liefertermin
2. Lieferanmahnung per Mail an Lieferanten
3. Mahnschleife läuft bis Lieferant neuen Termin nennt
4. Bei Dringlichkeit: telefonische Eskalation

## Entscheidungen und Regeln
- Regel: Routine läuft wöchentlich
- Eskalation: Telefonat, wenn Lieferung kritisch
- Manuelle Ermessensentscheidungen: Wann ist ein Telefonat notwendig? (Dringlichkeit, Auftragskritikalität)

## Varianten, Ausnahmen und Fehlerfälle
- Eskalation: Lieferant nennt keinen Termin → Telefonkontakt
- Eskalation weiter: Teil kritisch → Fehlteileliste (EK-012)

## Offene Fragen
- Frage 1: Wird die Routine manuell gestartet oder läuft sie automatisch?
- Frage 2: Gibt es eine Dokumentation der Telefonkontakte?

## Validierung
- Letzte Bestätigung durch: Thomas (Einkaufsleiter)
- Bestätigt am: 2026-05-08
- Statusbegründung: Ablauf beschrieben, manuelle Eskalation nur grob bekannt
- Nächster Vertiefungsschritt: Übergabe an Fehlteileliste genauer beschreiben
