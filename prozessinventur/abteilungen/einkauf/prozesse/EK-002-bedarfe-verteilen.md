---
id: EK-002
abteilung: Einkauf
ebene: L3
cluster: Bedarf und Entstehung im Bestellvorschlag
prozessname: Bedarfe verteilen
status: beschrieben
vollstaendigkeit_pct: 94
owner_rolle: Einkaufsleiter
letzte_aktualisierung: 2026-06-14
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
- Vorprozess(e): EK-001 Bestellvorschlag aus Planungslauf-Output erzeugen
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
1. MW-001 fuehrt den naechtlichen Planungslauf durch; EK-001 zeigt daraus die noch nicht anderweitig enthaltenen Bedarfe im Quell-Bestellvorschlag an.
2. Einkaufsleiter sichtet Quell-Bestellvorschlag
3. Positionen markieren und in Einkaufsleiter-Bestellvorschlag kopieren (Elektronik + Rest-Anteil)
4. Positionen markieren und in Einkäufer-Bestellvorschlag kopieren (Mechanik + Rest-Anteil)
5. Jeder Einkäufer arbeitet danach seinen eigenen Bestellvorschlag ab

## Entscheidungen und Regeln
- Regel 0b (geklaert 2026-06-08): Wenn ein Einkaeufer krank oder abwesend ist, macht der andere die ganze Arbeit.
- Regel 0a (geklaert 2026-06-08): "Gerecht verteilt" bedeutet Verteilung nach Auslastung.
- Regel 0a.1 (geklaert 2026-06-14): Auslastung wird nach Einschaetzung des Einkaufsleiters beurteilt; keine separate Hilfsliste dokumentiert.
- Regel 0 (geklaert 2026-06-08): Alle mechanischen Teile gehen an den zweiten Einkaeufer; alle elektronischen Teile gehen an den Einkaufsleiter; der Rest wird vom Einkaufsleiter gerecht verteilt.
- Regel 1: Elektronik → Einkaufsleiter (fix)
- Regel 2: Mechanik → zweiter Einkäufer (fix)
- Regel 3: Rest → Einkaufsleiter entscheidet nach Auslastung

## Varianten, Ausnahmen und Fehlerfälle
- Abwesenheit (geklaert 2026-06-08): Wenn ein Einkaeufer krank oder abwesend ist, uebernimmt der andere Einkaeufer die gesamte Bearbeitung.
- Falsch verteilte Zeilen (geklaert 2026-06-14): Der Bestellvorschlag wird noch einmal aufgerufen; die falsch verteilten Zeilen werden geloescht.
- Erkennung falsch verteilter Zeilen (geklaert 2026-06-14): Der betroffene Einkaeufer merkt die falsche Zuordnung und beschwert sich bzw. meldet es an den Einkaufsleiter. Der Einkaufsleiter kann die Zeilen ggf. neu umkopieren.

## Offene Fragen
- Frage 6 (geklaert 2026-06-08): Bei Krankheit oder Abwesenheit macht der andere Einkaeufer die ganze Arbeit.
- Frage 7 (geklaert 2026-06-14): Bei falsch verteilten Zeilen wird der Bestellvorschlag noch einmal aufgerufen und die falsch verteilten Zeilen werden geloescht.
- Frage 8 (geklaert 2026-06-14): Der Einkaeufer erkennt die falsche Zuordnung und beschwert sich bzw. meldet es an den Einkaufsleiter.
- Frage 9 (geklaert 2026-06-14): Der Einkaufsleiter kann falsch verteilte Zeilen ggf. neu umkopieren.
- Frage 10 (geklaert 2026-06-14): Auslastung wird nach Einschaetzung des Einkaufsleiters beurteilt.
- Frage 5 (geklaert 2026-06-08): "Gerecht" und "nach Auslastung" meinen in diesem Prozess dasselbe.
- Frage 4 (geklaert 2026-06-08): Alle mechanischen Teile gehen an den zweiten Einkaeufer, alle elektronischen Teile an den Einkaufsleiter, der Rest wird vom Einkaufsleiter gerecht verteilt.
- Frage 1 (geklärt 2026-05-14): Verteilung nach Warengruppe — Elektronik: Einkaufsleiter; Mechanik: zweiter Einkäufer; Rest: nach Auslastung
- Frage 2 (geklärt 2026-05-14): Manuelles Markieren + Kopieren in separate Einkäufer-Bestellvorschläge in Navision (ERP-kritisch)
- Frage 3 (geklaert 2026-06-08): Bei Abwesenheit eines Einkaeufers uebernimmt der andere Einkaeufer die gesamte Bearbeitung.

## Validierung
- Letzte Bestätigung durch: Thomas (Einkaufsleiter)
- Bestätigt am: 2026-06-14
- Statusbegründung: Verteilungslogik, manueller Copy-Paste-Mechanismus, Abwesenheitsfall sowie Korrektur falsch verteilter Zeilen sind beschrieben. Thomas bestaetigt, dass der Ablauf seit Jahren praktiziert wird; ein einzelner Referenzfall ist fuer diese Inventurstufe nicht notwendig.
- Nächster Vertiefungsschritt: Optional spaeter fachliche Pruefung der BPMN-Zeichnung; fuer die Inventur ist der Ablauf ausreichend beschrieben.
