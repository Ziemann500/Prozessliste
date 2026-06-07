---
id: EK-003
abteilung: Einkauf
ebene: L3
cluster: Prüfung, Priorisierung und Mengenfestlegung
prozessname: Einkaufsmenge festlegen
status: beschrieben
vollstaendigkeit_pct: 50
owner_rolle: Einkäufer
letzte_aktualisierung: 2026-05-08
---

# Einkaufsmenge festlegen

## Kurzbild
- Zweck / Ergebnis: Pro Bedarfsposition wird die tatsächliche Bestellmenge festgelegt
- In Scope: Mengenanpassung unter Berücksichtigung von VPE, MOQ und Historik
- Out of Scope: Lieferantenauswahl, Preisverhandlung

## Einordnung
- Abteilung: Einkauf
- Ebene: L3
- Cluster: Prüfung, Priorisierung und Mengenfestlegung
- E2E-Kontext: Procure2Stock, Make2Stock
- Vorprozess(e): EK-002 Bedarfe verteilen
- Folgeprozess(e): EK-004 Anfragen erstellen und versenden
- Trigger: Bedarfsposition im Bestellvorschlag liegt vor

## Input
- Input 1: Bestellvorschlagsposition mit voreingestellter Menge (6M-Bedarf)
- Input 2: VPE (Verpackungseinheit) und MOQ (Mindestbestellmenge) aus den Preiszeilen der jeweiligen Beschaffungsalternative — nicht am Artikel selbst
- Input 3: Verbrauchshistorik

## Output
- Output 1: Festgelegte Bestellmenge je Position

## Rollen
- Hauptrolle / Owner: Einkäufer
- Beteiligte Rollen: Einkaufsleiter (bei Abweichungen oder Unsicherheit)
- Externe Partner: keine

## Systeme und Daten
- Systeme / Masken / Listen: Navision – Bestellvorschlag, Preiszeilen-Tabelle
- Wichtige Datenobjekte / Felder: Mengenspalte, VPE, MOQ, Zeitraster-Spalten
- Relevante Stammdaten: Preiszeilen je Lieferantenzeile (VPE, MOQ, Staffelpreise); Lieferantenzeilen sind mit Herstellerbezeichnungszeilen verknüpft (Primärschlüssel)
- Datenmodell-Hierarchie: Artikel → Herstellerbezeichnungen (Owner: Entwicklung) → Lieferantenzeilen (Owner: Einkauf) → Preiszeilen (MOQ, VPE, Staffelpreise)

## Wesentliche Schritte
1. Voreingestellte Menge (6M-Bedarf) prüfen
2. Abgleich mit VPE und MOQ
3. Ggf. manuelle Anpassung der Menge
4. Ggf. Verteilung auf mehrere Liefertermine

## Entscheidungen und Regeln
- Entscheidung 1: Soll mehr als der 6M-Bedarf bestellt werden (z. B. wegen VPE, Preisstaffel)?
- Entscheidung 2: Auf einen oder mehrere Termine aufteilen?
- Manuelle Ermessensentscheidungen: Historik und Erfahrungswissen fließen ein

## Varianten, Ausnahmen und Fehlerfälle
- Variante: Mengen werden auf mehrere Liefertermine aufgeteilt
- Ausnahme: MOQ > Bedarf → Überbestellung notwendig
- Offene Frage: Was passiert, wenn VPE oder MOQ nicht gepflegt sind?

## Offene Fragen
- Frage 1 (geklärt 2026-05-14): VPE und MOQ stehen in den Preiszeilen je Beschaffungsalternative — nicht am Artikel
- Frage 2: Gibt es eine explizite Regel, wann auf mehrere Termine aufgeteilt wird?
- Frage 3: Was passiert, wenn für eine Lieferantenzeile noch keine Preiszeile gepflegt ist?

## Validierung
- Letzte Bestätigung durch: Thomas (Einkaufsleiter)
- Bestätigt am: 2026-05-07
- Statusbegründung: Kernlogik bekannt, Stammdatendetails offen
- Nächster Vertiefungsschritt: VPE/MOQ-Hinterlegung und Terminaufteilung klären
