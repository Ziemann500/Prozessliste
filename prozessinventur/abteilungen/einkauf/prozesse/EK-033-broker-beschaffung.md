---
id: EK-033
abteilung: Einkauf
ebene: L3
cluster: Lieferanten- und Herstellerauswahl
prozessname: Broker-Beschaffung durchfÃ¼hren
status: beschrieben
vollstaendigkeit_pct: 84
owner_rolle: EinkÃ¤ufer
letzte_aktualisierung: 2026-06-08
---

# Broker-Beschaffung durchfÃ¼hren

## Kurzbild
- Zweck / Ergebnis: Elektronikbauteile werden ausnahmsweise bei einem Broker angefragt und beschafft, wenn Vertragsdistributoren wegen hoher Lieferzeiten oder Lieferproblemen nicht ausreichen
- In Scope: Entscheidung, Bestellung, Datecode-Freigabe bei alter Ware, Entwicklung informieren, WE-Routing zur Entwicklung
- Out of Scope: Standardbeschaffung Ã¼ber Vertragsdistributoren (â†’ EK-006)

## Einordnung
- Abteilung: Einkauf
- Ebene: L3
- Cluster: Lieferanten- und Herstellerauswahl
- E2E-Kontext: Procure2Stock, Make2Stock
- Vorprozess(e): EK-005 Angebote auswerten / Lieferant auswÃ¤hlen â€” Vertragsdistributor kann nicht liefern
- Folgeprozess(e): EK-006 Bestellung auslÃ¶sen; Wareneingang (Lager, Sonderpfad â†’ Entwicklung)
- Trigger: Beschaffungsproblem bei Elektronik, insbesondere hohe Lieferzeiten oder Lieferprobleme bei Vertragsdistributoren

## Grundregel
- Elektronische Bauteile werden grundsaetzlich nur bei Vertragsdistributoren angefragt und eingekauft.
- Broker werden nur bei hohen Lieferzeiten oder Lieferproblemen angefragt.
- Broker-Kauf ist nur bei Beschaffungsproblem zulaessig.

## Input
- Input 1: Bestellvorschlagsposition oder Bedarf, bei dem Vertragsdistributoren hohe Lieferzeiten oder Lieferprobleme haben
- Input 2: Broker-Angebot
- Input 3: Ggf. Datecode-Angabe des Brokers (bei alter Ware)

## Output
- Output 1: Bestellung beim Broker in Navision â€” Einkaufszeile mit Markierung (Anforderung: WE â†’ Entwicklung)
- Output 2: Benachrichtigung der Entwicklung bei BestellauslÃ¶sung
- Output 3: Ggf. Datecode-Freigabe durch Entwicklung (vor Bestellung)
- Output 4: Ware beim WE direkt an Entwicklung zur PrÃ¼fung weitergeleitet
- Output 5: Nach Entwicklungspruefung wird Brokerware eingelagert oder reklamiert

## Rollen
- Hauptrolle / Owner: EinkÃ¤ufer â€” entscheidet selbst Ã¼ber Broker-Kauf
- Beteiligte Rollen: Entwicklung (Information bei Bestellung; Datecode-Freigabe bei alter Ware)
- Externe Partner: Broker

## Systeme und Daten
- Systeme / Masken / Listen: Navision â€“ Einkaufszeile (Anforderungsfeld fÃ¼r WE-Routing)
- Wichtige Datenobjekte / Felder: Anforderung/Markierung in der Einkaufszeile, Datecode
- Relevante Stammdaten: freigegebener Herstellerartikel (Entwicklung), Broker als Lieferant

## Wesentliche Schritte
1. EinkÃ¤ufer stellt fest: kein Vertragsdistributor lieferfÃ¤hig â†’ Broker-Kauf nÃ¶tig
1a. Broker werden nur dann angefragt, wenn hohe Lieferzeiten oder Lieferprobleme bei Vertragsdistributoren bestehen
2. (Variante: alte Ware) Datecode des Brokers prÃ¼fen â†’ Entwicklung um Freigabe bitten
3. Bestellung in Navision anlegen mit Markierung in der Einkaufszeile (WE â†’ Entwicklung)
4. Entwicklung bei BestellauslÃ¶sung informieren
5. Bei Wareneingang: Lager leitet Ware direkt an Entwicklung weiter (kein Standard-WE-Pfad)
6. Entwicklung prÃ¼ft Ware â†’ entweder Freigabe zur Einlagerung (normaler Lagerweg) oder Reklamation
7. Nach der Entwicklungspruefung wird Brokerware eingelagert oder reklamiert.

## Entscheidungen und Regeln
- Entscheidung 1: EinkÃ¤ufer â€” liegt ein Beschaffungsproblem vor? (keine Freigabe nÃ¶tig)
- Regel: Elektronische Bauteile werden im Normalfall nur bei Vertragsdistributoren angefragt und eingekauft.
- Regel: Brokeranfragen sind Ausnahme bei hohen Lieferzeiten oder Lieferproblemen.
- Entscheidung 2: Ist die Ware sehr alt (Datecode)? â†’ Entwicklung muss Datecode freigeben, bevor bestellt wird
- Regel: Einkaufszeile muss Markierung tragen, damit WE die Ware korrekt routet

## Varianten, Ausnahmen und FehlerfÃ¤lle
- Variante 1: Normale Broker-Ware â†’ EinkÃ¤ufer entscheidet, Entwicklung wird informiert
- Variante 2: Sehr alte Ware (alter Datecode) â†’ Entwicklung gibt Datecode frei, bevor Bestellung ausgelÃ¶st wird
- Nach EntwicklungsprÃ¼fung: Freigabe â†’ Einlagerung (normaler Lagerweg); oder Ablehnung â†’ Reklamation (â†’ EK-016)
- Sonderpfad Wareneingang: Brokerteile werden vor Einlagerung von der Entwicklung geprueft.

## Offene Fragen
- Ergaenzung 2026-06-08: Nach der Entwicklungspruefung wird Brokerware entweder eingelagert oder reklamiert. Reklamation laeuft ueber EK-016.
- Frage 1 (geklÃ¤rt 2026-05-14): Nach PrÃ¼fung durch Entwicklung â†’ Einlagerung oder Reklamation (EK-016)
- Frage 1a (geklaert 2026-06-09): Broker werden bei hohen Lieferzeiten oder Lieferproblemen angefragt; elektronische Bauteile werden grundsaetzlich nur bei Vertragsdistributoren angefragt und eingekauft.
- Frage 2 (offen): Wie ist der Broker in Navision gelistet â€” eigene Lieferantenzeile oder Sondereintrag?
- Frage 3 (offen): Gibt es eine Definition, ab welchem Datecode die Ware als "sehr alt" gilt?

## Validierung
- Letzte BestÃ¤tigung durch: Thomas (Einkaufsleiter)
- Bestaetigt am: 2026-06-08
- Statusbegruendung: Kernprozess beschrieben inkl. Folgepfad nach Entwicklungspruefung; kleinere Details (Navision-Lieferantenzeile, Datecode-Grenzwert) offen
- NÃ¤chster Vertiefungsschritt: Lager-Sonderpfad bei Broker-WE im Lager-Interview vertiefen
