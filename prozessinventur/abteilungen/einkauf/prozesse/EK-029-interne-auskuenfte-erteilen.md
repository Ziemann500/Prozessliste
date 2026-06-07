---
id: EK-029
abteilung: Einkauf
ebene: L3
cluster: Stammdaten & Konditionen
prozessname: Interne Auskünfte erteilen
status: beschrieben
vollstaendigkeit_pct: 65
owner_rolle: Einkäufer
letzte_aktualisierung: 2026-05-09
---

# Interne Auskünfte erteilen

## Kurzbild
- Zweck / Ergebnis: Andere Abteilungen erhalten auf Anfrage zeitnah Auskunft über Lieferzeiten, Status überfälliger Teile oder Preise von Handelsware
- In Scope: Lieferzeiten-Auskunft, Status-Auskunft zu Bestellungen, Preisauskunft für angelegte und nicht angelegte Artikel
- Out of Scope: Fehlteile-Management (→ EK-012), Lieferanmahnungen (→ EK-010)

## Einordnung
- Abteilung: Einkauf
- Ebene: L3
- Cluster: Stammdaten & Konditionen
- E2E-Kontext: Alle E2E-Prozesse, die Materialinformationen benötigen (Order2Delivery, ETO, Refit)
- Vorprozess(e): Anfrage durch andere Abteilung (informell, per Mail oder mündlich)
- Folgeprozess(e): Keine feste Folge — Empfänger entscheidet über weiteres Vorgehen
- Trigger: Andere Abteilung fragt Einkauf nach Lieferzeit, Bestellstatus oder Preis eines Teils

## Input
- Input 1: Anfrage der anderen Abteilung (Artikel, Typ der gesuchten Information)
- Input 2: Navision-Bestelldaten, Auftragsbestätigungen (für Lieferzeit / Status)
- Input 3: Navision-Artikelstamm / Angebotspreise (für Preis angelegter Artikel)
- Input 4: Manuelle Recherche bei Lieferanten (für Preis nicht angelegter Artikel)

## Output
- Output 1: Auskunft an anfragende Abteilung (mündlich oder per Mail)

## Rollen
- Hauptrolle / Owner: Einkäufer
- Beteiligte Rollen: Produktion, Lager, Projektierung, Vertrieb, Entwicklung (alle als Anfragende)

## Systeme und Daten
- Systeme / Masken / Listen: Navision (Bestelldaten, Artikelstamm, Angebotspreise), Telefon / Mail
- Wichtige Datenobjekte / Felder: Bestellposition, Liefertermin, Auftragsbestätigung, Angebotspreise

## Wesentliche Schritte

### Variante A: Lieferzeiten-Auskunft / Status überfälliger Teile
1. Abteilung fragt nach Liefertermin oder Status einer Bestellung
2. Einkäufer prüft Navision (Bestellposition, bestätigter Liefertermin)
3. Falls unklar: Einkäufer kontaktiert Lieferanten
4. Auskunft wird gegeben

### Variante B: Preisauskunft für angelegte Artikel
1. Abteilung fragt nach Preis eines Artikels
2. Einkäufer prüft Navision (Angebotspreise, letzte Einkaufspreise)
3. Auskunft wird gegeben

### Variante C: Preisauskunft für nicht angelegte Artikel (Handelsware)
1. Abteilung fragt nach Preis eines Teils, das noch nicht in Navision ist
2. Einkäufer recherchiert manuell (Katalog, Lieferant, Distributor)
3. Auskunft wird gegeben

## Entscheidungen und Regeln
- Kein festes Verfahren — Reaktion je nach Anfrage und verfügbarer Information
- Priorität: so schnell wie möglich, Deadline wird erfragt wenn nicht genannt

## Varianten, Ausnahmen und Fehlerfälle
- Ausnahme: Liefertermin nicht bekannt → Lieferant wird kontaktiert
- Ausnahme: Artikel nicht in Navision, kein bekannter Lieferant → manuelle Marktrecherche

## Offene Fragen
- Gibt es eine Erwartung an Antwortzeit (intern kommuniziert oder implizit)?
- Werden Auskünfte dokumentiert (Mail-Verlauf) oder nur mündlich erteilt?

## Validierung
- Letzte Bestätigung durch: Thomas (Einkaufsleiter)
- Bestätigt am: 2026-05-09
- Statusbegründung: Ablauf und Varianten klar; Dokumentationspraxis offen
