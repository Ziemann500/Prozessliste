---
id: EK-009
abteilung: Einkauf
ebene: L3
cluster: Terminverfolgung / Engpass / Fehlteile / Eskalation
prozessname: AB-Anmahnungen versenden
status: beschrieben
vollstaendigkeit_pct: 82
owner_rolle: Einkaeuferin (Kollegin 3)
letzte_aktualisierung: 2026-06-15
---

# AB-Anmahnungen versenden

## Kurzbild
- Zweck / Ergebnis: Lieferanten ohne bestaetigten Liefertermin bzw. ohne verwertbare AB-Information werden per AB-Anmahnung kontaktiert.
- In Scope: Manueller Start durch Einkauf, systemunterstuetztes Finden betroffener Bestellungen, systemunterstuetztes Senden der AB-Anmahnungen, weitere AB-Anmahnung, letzte Eskalation per Anruf.
- Out of Scope: Lieferterminueberwachung (-> EK-010), Pflege eingehender AB (-> EK-008).

## Einordnung
- Abteilung: Einkauf
- Ebene: L3
- Cluster: Terminverfolgung / Engpass / Fehlteile / Eskalation
- E2E-Kontext: Procure2Stock, Make2Stock
- Vorprozess(e): EK-006 Bestellung ausloesen, EK-008 AB pflegen
- Folgeprozess(e): EK-008 AB pflegen nach Eingang der Terminbestaetigung; EK-010 Lieferanmahnung nach Terminpflege
- Trigger: Einkaeuferin startet die AB-Anmahnroutine manuell im Rahmen der regelmaessigen AB-Ueberwachung.

## Input
- Input 1: Bestellungen ohne bestaetigten Liefertermin in Navision

## Output
- Output 1: AB-Anmahnung per Mail an Lieferanten
- Output 2: Weitere AB-Anmahnung, wenn keine Antwort erfolgt
- Output 3: Anruf beim Lieferanten als letzte Eskalation

## Rollen
- Hauptrolle / Owner: Einkaeuferin (Kollegin 3)
- Beteiligte Rollen: Navision als unterstuetzendes System
- Externe Partner: Lieferant

## Systeme und Daten
- Systeme / Masken / Listen: Navision - Routine fuer AB-Ueberwachung und Mailversandunterstuetzung
- Wichtige Datenobjekte / Felder: Liefertermin (bestaetigt), AB-Nummer, Bestellung, Lieferant, Mailadresse

## Wesentliche Schritte
1. Einkaeuferin startet die AB-Anmahnroutine manuell.
2. Navision unterstuetzt beim Finden der betroffenen Bestellungen ohne bestaetigten Liefertermin.
3. Einkauf initiiert das Senden der AB-Anmahnungen; Navision unterstuetzt beim Versand.
4. Wenn der Lieferant nicht antwortet, wird eine weitere AB-Anmahnung gesendet.
5. Als letzte Eskalation ruft der Einkauf den Lieferanten an.

## Entscheidungen und Regeln
- Regel: Routine wird manuell durch Einkauf gestartet.
- Regel: Navision ermittelt bzw. zeigt die anmahnfaelligen Bestellungen.
- Regel: Das Senden der AB-Anmahnungen wird vom Einkauf initiiert und durch Navision unterstuetzt.
- Regel: Bei fehlender Antwort bekommt der Lieferant eine weitere AB-Anmahnung.
- Regel: Letzte Eskalation ist ein Anruf beim Lieferanten.
- Manuelle Ermessensentscheidungen: keine bekannt.

## Varianten, Ausnahmen und Fehlerfaelle
- Variante: Keine anmahnfaelligen Bestellungen vorhanden; Prozess endet ohne Versand.
- Eskalation: Wenn der Lieferant auf die AB-Anmahnung nicht antwortet, wird eine weitere AB-Anmahnung gesendet.
- Letzte Eskalation: Wenn weiterhin keine Antwort erfolgt, ruft der Einkauf den Lieferanten an.

## Offene Fragen
- Frage 1: Nach welcher Frist wird die weitere AB-Anmahnung gesendet?
- Frage 2: Nach welcher Frist erfolgt der Anruf?
- Frage 3: Wer kontrolliert das Ergebnis der Routine bzw. Versandfehler?

## Validierung
- Letzte Bestaetigung durch: Thomas (Einkaufsleiter)
- Bestaetigt am: 2026-06-15
- Statusbegruendung: Startart, Systemunterstuetzung und Eskalationspfad beschrieben; Fristen bleiben Detailfragen.
- Naechster Vertiefungsschritt: Detailfristen und Fehlerbehandlung spaeter in der Regeldokumentation klaeren.
