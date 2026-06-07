---
id: EK-012
abteilung: Einkauf
ebene: L3
cluster: Terminverfolgung / Engpass / Fehlteile / Eskalation
prozessname: Fehlteileliste erstellen und Fehlteile-Meeting durchführen
status: beschrieben
vollstaendigkeit_pct: 70
owner_rolle: Einkäufer 2 / Einkaufsleiter
letzte_aktualisierung: 2026-05-08
---

# Fehlteileliste erstellen und Fehlteile-Meeting durchführen

## Kurzbild
- Zweck / Ergebnis: Wöchentliche Identifikation kritischer Fehlteile und abteilungsübergreifende Entscheidung über Gegenmaßnahmen
- In Scope: Listenerstellung, Meeting, Entscheidung (Eilbestellung / Fertigungsauftrag verschieben / Kundentermin verschieben)
- Out of Scope: Reguläre Lieferanmahnungen (→ EK-010)

## Einordnung
- Abteilung: Einkauf (Federführung), cross-funktional
- Ebene: L3
- Cluster: Terminverfolgung / Engpass / Fehlteile / Eskalation
- E2E-Kontext: Make2Stock, Order2Delivery, ETO
- Vorprozess(e): EK-010 Lieferanmahnungen, Navision-Routine Fehlteileliste
- Folgeprozess(e): Eilbestellung (EK-006 Sonderfall), Fertigungsauftrag verschieben (Produktion), Kundentermin verschieben (Vertrieb/Projektierung)
- Trigger: Wöchentlich (fester Rhythmus)

## Input
- Input 1: Navision-Routine: nicht reservierte Teile im 8-Wochen-Horizont (weder auf Bestand noch auf Bestellung reserviert)
- Input 2: Export aus Navision → Excel (manuelle Kopie)

## Output
- Output 1: Fehlteileliste als Excel-Datei
- Output 2: Entscheidungen aus dem Meeting: Eilbestellung / FA-Verschiebung / Kundentermin-Verschiebung

## Rollen
- Hauptrolle / Owner: Einkäufer 2 (Listenerstellung), Einkaufsleiter (Meeting-Teilnahme, Eilbestellung)
- Beteiligte Rollen: Geschäftsleitung, Produktionsleitung, Projektierungsleitung
- Externe Partner: keine (Lieferanten werden ggf. telefonisch kontaktiert)
- Vertretung: Bei Urlaub Einkäufer 2 → Einkaufsleiter übernimmt Listenerstellung

## Systeme und Daten
- Systeme / Masken / Listen: Navision – Routine Fehlteileliste; Excel (Export)
- Wichtige Datenobjekte / Felder: Artikel, Fehlmenge, Reservierungsstatus, offene Bestellungen, Fertigungsauftrag
- Relevante Stammdaten: Artikel, Fertigungsaufträge, Bestellungen

## Wesentliche Schritte
1. Einkäufer 2 ruft Navision-Routine auf (8-Wochen-Horizont, nicht reservierte Teile)
2. Gefilterte Zeilen werden nach Excel kopiert
3. Wöchentliches Meeting: GL, Einkaufsleitung, Produktionsleitung, Projektierungsleitung
4. Für jedes Fehlteile-Position: Entscheidung über Maßnahme
5. Maßnahmen werden umgesetzt: Eilbestellung, FA-Verschiebung, Kundentermin-Verschiebung

## Entscheidungen und Regeln
- Entscheidung 1: Eilbestellung möglich? → Einkaufsleiter
- Entscheidung 2: Falls nein → Produktionsleitung verschiebt Fertigungsauftrag
- Entscheidung 3: Falls Verkaufsauftrag betroffen → Vertrieb/Projektierung informieren, Kundentermin verschieben
- Manuelle Ermessensentscheidungen: Priorisierung der Fehlteile im Meeting

## Varianten, Ausnahmen und Fehlerfälle
- Eskalation: Mehrere kritische Teile gleichzeitig → Priorisierung im Meeting
- Medienbruch: Navision → Excel (manuelle Kopie, fehleranfällig)
- Ausnahme: Fehlteile, die weder bestellt werden können noch verschiebbar sind → tbd

## Konkretes Beispiel
- Referenzfall / Zeitraum: tbd

## Kennzahlen und Steuerung
- Prozessfrequenz: wöchentlich
- Horizont der Routine: 8 Wochen

## Risiken, Probleme, Hinweise
- Pain Points: Medienbruch Navision → Excel; Meeting-Entscheidungen ohne Systemdokumentation
- Vermutete Lücken: Wie werden die Maßnahmen nach dem Meeting nachverfolgt?

## Offene Fragen
- Frage 1: Werden die Maßnahmen aus dem Meeting irgendwo dokumentiert oder nachverfolgt?
- Frage 2: Was passiert mit Fehlteilen, die weder eilbestellt werden können noch verschoben werden sollen?
- Frage 3: Gibt es eine Regelung, wann Vertrieb/Projektierung informiert werden müssen?

## Validierung
- Letzte Bestätigung durch: Thomas (Einkaufsleiter)
- Bestätigt am: 2026-05-08
- Statusbegründung: Ablauf und Entscheidungslogik bekannt, Nachverfolgung und Ausnahmen offen
- Nächster Vertiefungsschritt: Maßnahmenverfolgung nach Meeting klären
