---
id: EK-025
abteilung: Einkauf
ebene: L3
cluster: Bestaenderung / Steuerung
prozessname: Bestellmenge erhoehen
status: beschrieben
vollstaendigkeit_pct: 68
owner_rolle: Einkaufsleiter
letzte_aktualisierung: 2026-06-15
---

# Bestellmenge erhoehen

## Kurzbild
- Zweck / Ergebnis: Ein nachtraeglicher Mehrbedarf wird beschafft, nachdem bereits eine Bestellung existiert
- In Scope: Entscheidung, ob bestehende Bestellung erhoeht oder weitere Bestellung angelegt wird; Standardfall weitere Bestellung
- Out of Scope: Normale Erstbestellung ohne Bezug zu bestehender Bestellung (EK-006)
- Abgrenzung: Zusatzbestellung der eventuellen Fehlmenge aus EK-010/EK-012 fuehrt fachlich in diesen Prozess bzw. in EK-006 als Bestellausloesung.
- Rollenabgrenzung: Zusaetzliche Materialbestellungen bzw. Zusatzbestellungen werden vom Einkaufsleiter durchgefuehrt.

## Einordnung
- Abteilung: Einkauf
- Ebene: L3
- Cluster: Bestaenderung / Steuerung
- E2E-Kontext: Make2Stock, Procure2Stock, Order2Delivery
- Vorprozess(e): Mehrbedarf aus Fertigungsauftrag, Verkaufsauftrag, Fehlteileklaerung, Bestellvorschlag oder interner Bedarfsmeldung
- Folgeprozess(e): EK-006 Bestellung erzeugen und ausloesen; EK-008 Auftragsbestaetigung pflegen
- Trigger: Nach bereits ausgeloester Bestellung entsteht weiterer Bedarf fuer denselben Artikel

## Input
- Input 1: Bestehende Bestellung oder bereits bestellter Artikel
- Input 2: Neuer hoeherer Bedarf / Mehrbedarf
- Input 3: Lieferant, Lieferzeit, Preis- und Mengenstaffeln, falls relevant

## Output
- Output 1: In der Regel weitere Bestellung fuer den Mehrbedarf
- Output 2: Ggf. erhoehte Bestellmenge in bestehender Bestellung
- Output 3: Neue oder geaenderte Auftragsbestaetigung vom Lieferanten

## Rollen
- Hauptrolle / Owner: Einkaufsleiter
- Beteiligte Rollen: Bedarfstraeger, ggf. Lieferant
- Externe Partner: Lieferant

## Systeme und Daten
- Systeme / Masken / Listen: Navision - Bestellformular / Bestellung
- Wichtige Datenobjekte / Felder: Artikel, Menge, Liefertermin, Lieferant, Preisstaffel, bestehende Bestellung
- Relevante Stammdaten / Belege: Artikel, Lieferant, Bestellung, Auftragsbestaetigung

## Wesentliche Schritte
1. Mehrbedarf entsteht fuer einen Artikel, zu dem bereits eine Bestellung existiert.
2. Einkaufsleiter prueft, ob der Mehrbedarf beschafft werden muss.
3. In der Regel wird fuer den Mehrbedarf durch den Einkaufsleiter eine weitere Bestellung angelegt bzw. angestossen.
4. Nur falls sinnvoll, wird eine bestehende Bestellung durch den Einkaufsleiter in der Menge erhoeht.
5. Lieferant bestaetigt die weitere Bestellung oder geaenderte Menge.
6. Auftragsbestaetigung wird ueber EK-008 gepflegt.

## Entscheidungen und Regeln
- Standardregel: In der Regel wird eine weitere Bestellung angelegt.
- Ausnahme: Eine bestehende Bestellung kann erhoeht werden, wenn dies im Einzelfall sinnvoll ist.
- Rollenregel: Zusaetzliche Materialbestellungen bzw. Zusatzbestellungen werden vom Einkaufsleiter durchgefuehrt.
- Reservierungswirkung: Nach Neubestellung oder Zusatzbestellung kann der Reservierungslauf auf Basis der zusaetzlichen Versorgung wieder reservieren.
- Detailregeln zu Preisstaffeln / Lieferterminwirkung gehoeren spaeter in die Regeldokumentation, falls relevant.

## Varianten, Ausnahmen und Fehlerfaelle
- Variante A: Weitere Bestellung fuer Mehrbedarf -> Standardfall, Folgeprozess EK-006.
- Variante B: Bestehende Bestellung wird erhoeht -> Ausnahme / Einzelfall.
- Variante C: Lieferant kann Mehrbedarf nicht rechtzeitig liefern -> Fehlteileklaerung / EK-012 oder alternative Beschaffung.
- Variante D: Zusatzbestellung der Fehlmenge aus Fehlteilemanagement -> weitere Bestellung / EK-006; Reservierungslauf kann Zusatzmenge reservieren.

## Konkretes Beispiel
- Referenzfall / Zeitraum: noch offen
- Kurzablauf: Kein konkreter Einzelfall dokumentiert; Standardabgrenzung wurde am 2026-06-10 bestaetigt.

## Kennzahlen und Steuerung
- Genutzte Kennzahlen: Mehrbedarf, Liefertermin, Preisstaffel, Lieferzeit
- Prozessfrequenz: anlassbezogen

## Risiken, Probleme, Hinweise
- ERP-kritisch: Das neue ERP muss klar unterscheiden, ob Mehrbedarf als weitere Bestellung oder als Mengenanpassung einer bestehenden Bestellung gefuehrt wird.
- Hinweis: Da in der Regel eine weitere Bestellung angelegt wird, ist EK-025 eng mit EK-006 verbunden.

## Offene Fragen
- Frage 1 (offen, Vertiefung): Aendert sich der Preis bei Mengenerhoehung durch Preisstaffeln?
- Frage 2 (geklaert 2026-06-10): In der Regel wird eine weitere Bestellung angelegt statt die bestehende Bestellung zu erhoehen.
- Frage 3 (geklaert 2026-06-15): Zusatzbestellung aus EK-010/EK-012 fuehrt fachlich zu EK-025/EK-006; der Reservierungslauf kann die Zusatzmenge wieder reservieren.
- Frage 4 (geklaert 2026-06-15): Zusaetzliche Materialbestellungen bzw. Zusatzbestellungen werden vom Einkaufsleiter durchgefuehrt.

## Validierung
- Letzte Bestaetigung durch: Thomas (Einkaufsleiter)
- Bestaetigt am: 2026-06-15
- Statusbegruendung: Standardfall weitere Bestellung, Ausnahme Mengenanpassung, Folgeprozesse und Owner Einkaufsleiter fuer Zusatzbestellungen sind beschrieben. Preisstaffellogik bleibt Vertiefungsthema.
- Naechster Vertiefungsschritt: Bei Bedarf Preisstaffelwirkung bei echter Mengenerhoehung klaeren
