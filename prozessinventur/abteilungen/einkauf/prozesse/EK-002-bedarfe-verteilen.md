---
id: EK-002
abteilung: Einkauf
ebene: L3
cluster: Bedarf und Entstehung im Bestellvorschlag
prozessname: Bedarfe verteilen
status: beschrieben
vollstaendigkeit_pct: 70
owner_rolle: Einkaufsleiter
letzte_aktualisierung: 2026-05-08
---

# Bedarfe verteilen

## Kurzbild
- Zweck / Ergebnis: Arbeitspakete aus dem Bestellvorschlag werden den Einkäufern zugewiesen
- In Scope: Zuweisung von Positionen oder Lieferanten an Einkäufer
- Out of Scope: Mengenentscheidung, Auslösung

## Einordnung
- Abteilung: Einkauf
- Ebene: L3
- Cluster: Bedarf und Entstehung im Bestellvorschlag
- E2E-Kontext: Procure2Stock, Make2Stock
- Vorprozess(e): EK-001 Bestellvorschlag generieren
- Folgeprozess(e): EK-003 Einkaufsmenge festlegen
- Trigger: Bestellvorschlag liegt vor

## Input
- Input 1: Bestellvorschlagsliste

## Output
- Output 1: Zugewiesene Bearbeitungspakete je Einkäufer

## Rollen
- Hauptrolle / Owner: Einkaufsleiter
- Beteiligte Rollen: 2 Einkäufer
- Externe Partner: keine

## Systeme und Daten
- Systeme / Masken / Listen: Navision – mehrere Bestellvorschläge parallel möglich
- Wichtige Datenobjekte / Felder: Bestellvorschlag-Name/-ID je Einkäufer
- Mechanismus: Positionen werden im Quell-Bestellvorschlag markiert, kopiert und manuell in den jeweiligen Einkäufer-Bestellvorschlag eingefügt (ERP-kritisch: manueller Copy-Paste)

## Wesentliche Schritte
1. Nächtlicher Lauf erzeugt neue Bedarfe im Quell-Bestellvorschlag (EK-001)
2. Einkaufsleiter sichtet Quell-Bestellvorschlag
3. Positionen markieren und in Einkaufsleiter-Bestellvorschlag kopieren (Elektronik + Rest-Anteil)
4. Positionen markieren und in Einkäufer-Bestellvorschlag kopieren (Mechanik + Rest-Anteil)
5. Jeder Einkäufer arbeitet danach seinen eigenen Bestellvorschlag ab

## Entscheidungen und Regeln
- Regel 1: Elektronik → Einkaufsleiter (fix)
- Regel 2: Mechanik → zweiter Einkäufer (fix)
- Regel 3: Rest → Einkaufsleiter entscheidet nach Auslastung

## Varianten, Ausnahmen und Fehlerfälle
- Offen: Was passiert, wenn ein Einkäufer krank oder abwesend ist?

## Offene Fragen
- Frage 1 (geklärt 2026-05-14): Verteilung nach Warengruppe — Elektronik: Einkaufsleiter; Mechanik: zweiter Einkäufer; Rest: nach Auslastung
- Frage 2 (geklärt 2026-05-14): Manuelles Markieren + Kopieren in separate Einkäufer-Bestellvorschläge in Navision (ERP-kritisch)
- Frage 3 (offen): Was passiert bei Abwesenheit eines Einkäufers?

## Validierung
- Letzte Bestätigung durch: Thomas (Einkaufsleiter)
- Bestätigt am: 2026-05-07
- Statusbegründung: Prozess bekannt, Mechanismus unklar
- Nächster Vertiefungsschritt: Verteilungsmechanismus klären
