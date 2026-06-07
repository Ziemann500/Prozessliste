---
id: EK-031
abteilung: Einkauf
ebene: L3
cluster: Schnittstelle Verwaltung / Rechnungsprüfung
prozessname: Rechnungsabweichung klären
status: beschrieben
vollstaendigkeit_pct: 70
owner_rolle: Einkäufer (zuständig für die betroffene Bestellung)
letzte_aktualisierung: 2026-05-10
---

# Rechnungsabweichung klären

## Kurzbild
- Zweck / Ergebnis: Preisabweichung zwischen Eingangsrechnung und Bestellung/AB wird geklärt und aufgelöst
- In Scope: Prüfung der Abweichungsursache, Freigabe oder Rechnungskorrektur
- Out of Scope: Rechnungsprüfung selbst (→ Verwaltung), Zahlung (→ Verwaltung)

## Einordnung
- Abteilung: Einkauf
- Ebene: L3
- Cluster: Schnittstelle Verwaltung / Rechnungsprüfung
- E2E-Kontext: Procure2Pay
- Vorprozess(e): Rechnungsprüfung durch Verwaltung (außerhalb Einkauf)
- Folgeprozess(e): Zahlung durch Verwaltung (nach Freigabe) oder Eingang Rechnungskorrektur vom Lieferanten
- Trigger: Verwaltung meldet Preisabweichung zwischen Eingangsrechnung und erfasstem Preis (AB-Prüfung oder manuelle Prüfung)

## Input
- Input 1: Meldung der Verwaltung mit Abweichungsbetrag und Rechnungsdaten
- Input 2: Bestellung in Navision (Bestellpreis)
- Input 3: Angebot oder AB (Referenzpreis)

## Output
- Output 1a: Freigabe per Mail an Verwaltung → Verwaltung zahlt Rechnung
- Output 1b: Rechnungskorrektur beim Lieferanten angefordert → Lieferant schickt korrigierte Rechnung

## Rollen
- Hauptrolle / Owner: Einkäufer (zuständig für die Bestellung)
- Beteiligte Rollen: Verwaltung (Meldung + Zahlung), Lieferant (ggf. Korrektur)

## Systeme und Daten
- Systeme / Masken / Listen: Navision (Bestellpreis, AB, Angebot), E-Mail
- Wichtige Datenobjekte / Felder: Bestellpreis, AB-Preis, Rechnungsbetrag
- Relevante Stammdaten: Lieferant, Artikel, Bestellung

## Entscheidungen und Regeln
- Wenn Angebot/Bestellung günstiger als Rechnung → Lieferant hat zu viel berechnet → Rechnungskorrektur anfordern
- Wenn Einkauf falschen Preis erfasst hat → Preis freigeben per Mail an Verwaltung
- Wenn keine AB vorhanden → Klärung mit Lieferant erforderlich (kein Standardweg)
- Freigabe erfolgt per Mail, kein Navision-Eintrag → ERP-kritische Lücke: Freigabe ist nicht systemseitig nachvollziehbar

## Varianten, Ausnahmen und Fehlerfälle
- Variante A: Preisfehler beim Lieferanten → Rechnungskorrektur
- Variante B: Erfassungsfehler im Einkauf → Freigabe per Mail
- Variante C: Keine AB vorhanden → ungeklärter Referenzpreis, manuelle Klärung

## Offene Fragen
- Frage 1: Gibt es eine Toleranzgrenze, unterhalb derer immer freigegeben wird?
- Frage 2: Wird die Freigabe irgendwo protokolliert (außer im E-Mail-Postfach)?
- Frage 3: Was passiert, wenn der Lieferant die Rechnungskorrektur verweigert?
- Frage 4: Wie häufig tritt dieser Fall auf?

## Validierung
- Letzte Bestätigung durch: Thomas (Einkaufsleiter)
- Bestätigt am: 2026-05-10
- Statusbegründung: Trigger, Entscheidungslogik und Outputs beschrieben; Toleranzgrenzen und Protokollierung offen
