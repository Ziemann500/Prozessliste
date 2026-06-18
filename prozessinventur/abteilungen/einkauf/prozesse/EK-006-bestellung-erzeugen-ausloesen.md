---
id: EK-006
abteilung: Einkauf
ebene: L3
cluster: Bestellung / Freigabe / Auslösung
prozessname: Bestellung erzeugen und auslösen
status: beschrieben
vollstaendigkeit_pct: 75
owner_rolle: Einkäufer / Einkaufsleiter
letzte_aktualisierung: 2026-06-09
---

# Bestellung erzeugen und auslösen

## Kurzbild
- Zweck / Ergebnis: Aus dem Bestellvorschlag wird eine Bestellung erzeugt und an den Lieferanten versendet
- In Scope: Erzeugung (aus Bestellvorschlag oder manuell), Freigabe bei Bedarf, Versand per Mail
- Out of Scope: Auftragsbestätigung, Terminverfolgung

## Einordnung
- Abteilung: Einkauf
- Ebene: L3
- Cluster: Bestellung / Freigabe / Auslösung
- E2E-Kontext: Procure2Stock, Make2Stock, ETO
- Vorprozess(e): EK-005 Angebote auswerten und Lieferant auswählen
- Folgeprozess(e): EK-008 Auftragsbestätigungen pflegen (tbd)
- Trigger: Lieferant festgelegt, Menge festgelegt

## Input
- Input 1: Bestellvorschlagsposition mit festgelegtem Lieferanten und Menge
- Input 2: Ggf. GL-Freigabe (bei Bestellwert ≥ ~50.000 €)

## Output
- Output 1: Bestellung in Navision angelegt
- Output 2: Bestellung per Mail an Lieferanten versendet

## Rollen
- Hauptrolle / Owner: Einkäufer (Auslösung), Einkaufsleiter (Freigabeentscheid)
- Beteiligte Rollen: Geschäftsleitung (Freigabe bei Großbestellungen)
- Externe Partner: Lieferant (Empfänger)

## Systeme und Daten
- Systeme / Masken / Listen: Navision – Bestellvorschlag, Bestellformular; custom Mail-Routine
- Wichtige Datenobjekte / Felder: Bestellnummer, Menge, Preis, Liefertermin(e), Lieferant
- Relevante Stammdaten: Lieferant, Artikel, Preisstaffel, kritische Lieferanten-/Konditionsdaten (z. B. Zahlungsbedingungen, Lieferbedingungen, Frachtkosten, Mindestbestellwert)
- Einkaufsregel Elektronik: Elektronische Bauteile werden grundsaetzlich bei Vertragsdistributoren eingekauft; Brokerbestellungen sind Ausnahme bei hohen Lieferzeiten oder Lieferproblemen (Schnittstelle zu EK-033).

## Wesentliche Schritte
1. Im Bestellvorschlag: Positionen nach Lieferant filtern
2. Bestellung erzeugen (Schaltfläche im Bestellvorschlag) — oder manuell in Navision anlegen
3. Bei Bedarf: Bestellmenge auf mehrere Liefertermine aufteilen
4. Bei Bestellwert ≥ ~50.000 € oder Einzelfallentscheid: GL-Freigabe einholen (per Mail oder Unterschrift)
5. Bestellung per custom Mail-Routine an Lieferanten versenden (1 oder mehrere Bestellungen gleichzeitig möglich)

## Entscheidungen und Regeln
- Entscheidung 1: Bestellung aus Bestellvorschlag erzeugen oder manuell anlegen?
- Entscheidung 2: GL-Freigabe erforderlich? (Schwellenwert ~50.000 €, oder Ermessen)
- Regel: Freigabe erfolgt außerhalb Navision (Mail oder Unterschrift), kein Systemeintrag
- Manuelle Ermessensentscheidungen: Aufteilung auf Liefertermine, Freigabeentscheid unterhalb des Schwellenwerts

## Varianten, Ausnahmen und Fehlerfälle
- Variante: Manuell angelegt (überwiegend, lt. Thomas) vs. aus Bestellvorschlag erzeugt
- Variante: Bestellmenge auf mehrere Termine aufgeteilt
- Variante Elektronik: Brokerbestellung nur bei hohen Lieferzeiten oder Lieferproblemen; Brokerteile werden vor Einlagerung durch Entwicklung geprueft.
- Ausnahme: GL-Freigabe steht aus → Versand wird verzögert
- Medienbruch: GL-Freigabe außerhalb Navision, kein Systemnachweis der Genehmigung

Hinweis Stammdatenabweichung: Bei Anlage von Bestellungen beobachtet der Einkauf laufend Zahlungsbedingungen, Lieferbedingungen und Frachtkosten und verhandelt bei Bedarf mit dem Lieferanten. Wenn im Bestellprozess auffaellt, dass kritische Lieferanten-/Konditionsdaten fehlen, z. B. Mindestbestellwert, werden diese im Lieferantenstamm nachgetragen (Schnittstelle zu EK-022). Ein gepflegter Mindestbestellwert ist direkt auf der Bestellung sichtbar.

## Konkretes Beispiel
- Referenzfall / Zeitraum: tbd
- Kurzablauf: tbd

## Kennzahlen und Steuerung
- Prozessfrequenz: täglich

## Risiken, Probleme, Hinweise
- Pain Points: Kein Systemnachweis der GL-Freigabe — Freigabe nur in Mailarchiv oder als Papierdokument nachweisbar
- Vermutete Lücken: Wie oft wird der Schwellenwert tatsächlich erreicht? Gibt es eine formale Unterschriftsregelung?

## Offene Fragen
- Frage 1: Warum wird überwiegend manuell angelegt statt aus dem Bestellvorschlag erzeugt — was ist der Vorteil?
- Frage 2: Gibt es eine definierte Reaktionszeit für die GL-Freigabe?
- Frage 3: Was passiert in Navision nach dem Versand — gibt es einen Statuswechsel?

## Validierung
- Letzte Bestätigung durch: Thomas (Einkaufsleiter)
- Bestätigt am: 2026-05-08
- Statusbegründung: Hauptablauf beschrieben, Freigabelücke und manuelle Anlage noch zu vertiefen
- Nächster Vertiefungsschritt: Grund für manuelle Anlage und GL-Freigabe-Prozess klären
