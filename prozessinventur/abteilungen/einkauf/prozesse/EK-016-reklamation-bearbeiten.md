---
id: EK-016
abteilung: Einkauf
ebene: L3
cluster: Reklamationen, Sonderfälle und Abweichungen
prozessname: Reklamation bearbeiten
status: beschrieben
vollstaendigkeit_pct: 65
owner_rolle: Einkäufer
letzte_aktualisierung: 2026-05-08
---

# Reklamation bearbeiten

## Kurzbild
- Zweck / Ergebnis: Fehlerhafte oder falsch gelieferte Ware wird beim Lieferanten reklamiert; Ersatz, Gutschrift oder Rücksendung wird abgewickelt
- In Scope: Mängelmeldung empfangen, Reklamation anlegen, Rücksendung koordinieren, Gutschrift erfassen
- Out of Scope: Qualitätsprüfung im Wareneingang (→ Lager), Buchung der Gutschrift (→ Buchhaltung)

## Einordnung
- Abteilung: Einkauf
- Ebene: L3
- Cluster: Reklamationen, Sonderfälle und Abweichungen
- E2E-Kontext: Procure2Stock, Make2Stock, Repair&Return
- Vorprozess(e): Wareneingangs-Qualitätsprüfung (Lager) oder Mängelfeststellung in der Produktion
- Folgeprozess(e): EK-006 Bestellung erzeugen (bei Ersatzlieferung), Lager (Rücksendung)
- Trigger: Mängelmeldung aus dem Lager (Wareneingang) oder aus der Produktion

## Input
- Input 1: Mängelmeldung (von Lager oder Produktion)
- Input 2: Betroffene Bestellung und Lieferant in Navision

## Output
- Output 1: Reklamation in Navision angelegt
- Output 2: Rücksendung in Navision dokumentiert (Navision-Dokument)
- Output 3: Ersatzlieferungs-Bestellung angelegt (bei Forderung Ersatz)
- Output 4: Gutschrift in Navision auf der Reklamation erfasst

## Rollen
- Hauptrolle / Owner: Einkäufer (einer der beiden)
- Beteiligte Rollen: Lager (Rücksendung physisch), Buchhaltung (Gutschrift-Verarbeitung — tbd)
- Externe Partner: Lieferant

## Systeme und Daten
- Systeme / Masken / Listen: Navision – Reklamationsmaske, Rücksendedokument, Bestellung
- Wichtige Datenobjekte / Felder: Reklamationsnummer, Mängelart, Forderung, Rücksendestatus, Gutschriftsbetrag
- Relevante Stammdaten: Lieferant, Artikel, Bestellung

## Wesentliche Schritte
1. Mängelmeldung von Lager oder Produktion geht beim Einkäufer ein
2. Einkäufer legt Reklamation in Navision an
3. Forderung festlegen: Ersatzlieferung und/oder Gutschrift + Rücksendung
4. Bei Ersatzlieferung: neue Bestellung anlegen
5. Bei Rücksendung: Navision-Rücksendedokument erstellen, Lager wickelt physische Rücksendung ab
6. Gutschrift vom Lieferanten eingehend: in Navision auf der Reklamation erfassen

## Entscheidungen und Regeln
- Entscheidung 1: Ersatzlieferung, Gutschrift oder beides?
- Manuelle Ermessensentscheidungen: Forderungsart je nach Sachlage und Lieferantenbeziehung

## Varianten, Ausnahmen und Fehlerfälle
- Variante A: Mängelfeststellung im Wareneingang (Lager meldet)
- Variante B: Mängelfeststellung in der Produktion (Produktion meldet) — gleicher Folgeablauf
- Ausnahme: Gutschrift bleibt aus — kein bekannter Mahnprozess, offene Frage
- Ausnahme: Transportschäden — tbd, gleicher Prozess?

## Konkretes Beispiel
- Referenzfall / Zeitraum: tbd

## Kennzahlen und Steuerung
- Prozessfrequenz: anlassbezogen

## Risiken, Probleme, Hinweise
- Vermutete Lücken: Kein beschriebener Mahnprozess für ausstehende Gutschriften
- Offene Frage: Wie werden Transportschäden behandelt?

## Offene Fragen
- Frage 1: Gibt es eine Wiedervorlage oder Erinnerung, wenn eine zugesagte Gutschrift ausbleibt?
- Frage 2: Wie werden Transportschäden behandelt — gleicher Prozess oder separat?
- Frage 3: Wer prüft, ob die Gutschrift korrekt ist (Betrag, Artikel)?

## Validierung
- Letzte Bestätigung durch: Thomas (Einkaufsleiter)
- Bestätigt am: 2026-05-08
- Statusbegründung: Hauptablauf beschrieben, Gutschriften-Nachverfolgung und Transportschäden offen
- Nächster Vertiefungsschritt: Gutschriften-Monitoring und Transportschäden klären
