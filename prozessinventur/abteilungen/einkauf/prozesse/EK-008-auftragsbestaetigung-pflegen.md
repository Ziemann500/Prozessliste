---
id: EK-008
abteilung: Einkauf
ebene: L3
cluster: Terminverfolgung / Engpass / Fehlteile / Eskalation
prozessname: Auftragsbestätigung pflegen
status: beschrieben
vollstaendigkeit_pct: 65
owner_rolle: Einkäuferin (Kollegin 3)
letzte_aktualisierung: 2026-05-08
---

# Auftragsbestätigung pflegen

## Kurzbild
- Zweck / Ergebnis: AB-Nummer und zugesagte Liefertermine werden in Navision erfasst
- In Scope: Eingang der AB per Mail, manuelle Erfassung in Navision
- Out of Scope: Anmahnung fehlender AB (→ EK-009), Lieferüberwachung (→ EK-010)

## Einordnung
- Abteilung: Einkauf
- Ebene: L3
- Cluster: Terminverfolgung / Engpass / Fehlteile / Eskalation
- E2E-Kontext: Procure2Stock, Make2Stock, ETO
- Vorprozess(e): EK-006 Bestellung erzeugen und auslösen
- Folgeprozess(e): EK-009 AB-Anmahnungen, EK-010 Lieferanmahnungen, EK-012 Fehlteileliste; bei Mengen-/Preisabweichung → EK-024 Stornierung oder EK-025 Mengenerhöhung oder EK-006 Neubestellung
- Trigger: Auftragsbestätigung des Lieferanten geht per Mail ein

## Input
- Input 1: AB-Mail des Lieferanten (AB-Nummer, Liefertermin)
- Input 2: Offene Bestellung in Navision

## Output
- Output 1: AB-Nummer auf der Bestellung in Navision eingetragen
- Output 2: Zugesagter Liefertermin auf der Bestellung erfasst
- Output 3 (bei Terminabweichung mit Reservierungsauswirkung): Benachrichtigung an Produktion und/oder Verkäufer und Einkäufer
- Output 4 (bei Mengen-/Preisabweichung): Einkäufer entscheidet über Anerkennung

## Rollen
- Hauptrolle / Owner: Einkäuferin (Kollegin 3)
- Beteiligte Rollen: keine weiteren
- Externe Partner: Lieferant

## Systeme und Daten
- Systeme / Masken / Listen: Navision – Bestellformular
- Wichtige Datenobjekte / Felder: AB-Nummer, zugesagter Liefertermin
- Relevante Stammdaten: Lieferant, Bestellung

## Wesentliche Schritte
1. AB-Mail geht ein und wird geöffnet
2. AB-Nummer und Liefertermin manuell in Navision eingetragen
3. Abgleich: Weicht AB von Bestellung ab?
   - **Terminabweichung:** Termin wird eingepflegt; bei Auswirkung auf Reservierung → Benachrichtigung
   - **Mengen- oder Preisabweichung:** Einkäufer wird informiert → entscheidet über Anerkennung

## Entscheidungen und Regeln
- Entscheidung bei Mengen-/Preisabweichung: Einkäufer — Anerkennung oder Ablehnung/Klärung mit Lieferant
- Terminabweichung: wird direkt eingepflegt (keine Freigabe nötig)
- Reservierungsregel: wenn Terminverschiebung eine bestehende Reservierung betrifft → Kollegin 3 hebt Reservierung in Navision auf und benachrichtigt Betroffene (Produktion oder Verkäufer + Einkäufer)

## Varianten, Ausnahmen und Fehlerfälle
- Variante 1: Terminabweichung ohne Reservierungsauswirkung → nur Eintrag
- Variante 2: Terminabweichung mit Reservierungsauswirkung → Benachrichtigung an Betroffene
- Variante 3: Mengen- oder Preisabweichung → Einkäufer entscheidet
- Medienbruch: AB kommt per Mail, wird manuell in Navision übertragen

## Offene Fragen
- Frage 1 (geklärt 2026-05-14): Kollegin 3 hebt Reservierung auf und informiert Betroffene
- Frage 2 (geklärt 2026-05-14): Navision zeigt direkt an, welche Reservierung einen Konflikt verursacht — kein manuelles Nachschauen nötig (ERP-kritische Funktion)
- Frage 3: Was passiert nach Einkäufer-Entscheidung bei Mengen-/Preisabweichung — wird die Bestellung angepasst oder nur eine Mail geschrieben?

## Validierung
- Letzte Bestätigung durch: Thomas (Einkaufsleiter)
- Bestätigt am: 2026-05-08
- Statusbegründung: Abweichungsbehandlung vollständig beschrieben inkl. Reservierungskonfliktanzeige durch Navision
- Nächster Vertiefungsschritt: Wer prüft/hebt Reservierung auf? Was passiert nach Einkäufer-Entscheidung bei Preis-/Mengenabweichung?
