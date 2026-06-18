---
id: EK-004
abteilung: Einkauf
ebene: L3
cluster: Anfragewesen / RFQ
prozessname: Anfragen erstellen und versenden
status: beschrieben
vollstaendigkeit_pct: 82
owner_rolle: System (automatisch) / Einkaeufer
letzte_aktualisierung: 2026-06-07
---

# Anfragen erstellen und versenden

## Kurzbild
- Zweck / Ergebnis: Preisanfragen werden fuer markierte Bedarfspositionen als geschuetzte Excel-Dateien erzeugt und an die relevanten Lieferanten versendet
- In Scope: Markierung anfragepflichtiger Teile, Erzeugung der Excel-Anfragedateien, automatischer Mailversand
- Out of Scope: Angebotsauswertung, Lieferantenentscheidung

## Einordnung
- Abteilung: Einkauf
- Ebene: L3
- Cluster: Anfragewesen / RFQ
- E2E-Kontext: Procure2Stock, Make2Stock
- Vorprozess(e): EK-003 Einkaufsmenge festlegen
- Folgeprozess(e): EK-005 Angebote auswerten und Lieferant auswaehlen
- Trigger: Voraussichtliche Einkaufsmenge ist in EK-003 definiert und der Einkaeufer setzt manuell den Haken im Feld "Anfragen"

## Input
- Input 1: Bedarfsposition mit festgelegter voraussichtlicher Einkaufsmenge
- Input 2: Haken im Feld "Anfragen"
- Input 3: Lieferantenzuordnung / Lieferantenteile
- Input 4: Herstellerteilbezug oder mehrere Herstelleroptionen

## Output
- Output 1: Versendete Excel-Anfragen per Mail an alle moeglichen Lieferantenteile
- Output 2: Flowfield "Menge in Anfrage" zeigt offene Anfragemengen

## Rollen
- Hauptrolle / Owner: System (Routine) / Einkaeufer (Ausloesung)
- Beteiligte Rollen: keine weiteren
- Externe Partner: Lieferanten (Empfaenger)

## Systeme und Daten
- Systeme / Masken / Listen: Navision - Anfrage-Routine, Excel-Anfragedateien, Mailversand (custom)
- Wichtige Datenobjekte / Felder: Feld "Anfragen", Flowfield "Menge in Anfrage", Lieferantenzuordnung, offene Rahmenmenge im Bestellvorschlag
- Relevante Stammdaten: Artikel -> Herstellerteil / Herstelleroptionen -> Lieferantenteile, Mailadresse Lieferant, Kreditor-Eigenschaft "nicht Anfragen"

## Wesentliche Schritte
1. In EK-003 werden die voraussichtlichen Einkaufsmengen definiert
2. Im Bestellvorschlag ist die offene Rahmenmenge sichtbar
3. Der Einkauf setzt den Anfragehaken manuell nur fuer Positionen, die angefragt werden sollen
4. Positionen mit voll abdeckender offener Rahmenmenge bekommen keinen Anfragehaken und laufen dadurch nicht in die Anfrageerzeugung
5. Wenn die offene Rahmenmenge den Bedarf nur teilweise abdeckt, setzt der Einkauf den Anfragehaken fuer den weiteren Anfragebedarf
6. Die Routine verarbeitet die markierten Positionen
7. Die Routine erzeugt fuer alle moeglichen Lieferantenteile eine Excel-Anfrage
8. Anfragen werden automatisch per Mail an die Lieferanten versendet
9. Flowfield "Menge in Anfrage" zaehlt offene Anfragen herunter

## Entscheidungen und Regeln
- Regel / Logik: Nur Positionen mit Haken im Feld "Anfragen" werden angefragt
- Regel / Logik: Der Anfragehaken wird manuell gesetzt
- Regel / Logik: Offene Rahmenmengen sind im Bestellvorschlag sichtbar; voll abgedeckte Zeilen bekommen keinen Anfragehaken
- Regel / Logik: Wenn die offene Rahmenmenge den Bedarf nur teilweise abdeckt, wird der Anfragehaken gesetzt
- Regel / Logik: Rahmenteile haben in der Regel Staffelmengen
- Regel / Logik: Fuer Rahmenteile wird in der Regel die Jahresverbrauchsmenge des Vorjahres herangezogen; diese Menge wird in einem weiteren Rahmen bestellt
- Ausnahme / Regel: Wenn das Geraet in absehbarer Zukunft redesignt oder abgekuendigt wird, wird die Jahresverbrauchsmenge nicht automatisch als Rahmenmenge uebernommen
- Regel / Logik: Bei neuen Rahmen wird die Entwicklung kurz gefragt, per Mail oder muendlich
- Regel / Logik: Die Routine erzeugt fuer alle moeglichen Lieferantenteile eine Anfrage
- Regel / Logik: Manuelle Einzelanfragen sind jederzeit moeglich und werden teilweise bei Brokern genutzt
- Regel / Logik: Broker bzw. Kreditoren koennen die Eigenschaft "nicht Anfragen" haben; fuer diese Kreditoren erfolgen bei Bedarf manuelle Anfragen statt automatischer Anfrage ueber die Routine
- Regel / Logik: Wenn ein Lieferantenteil fehlt, wird die Entwicklung gebeten, das Teil einzutragen
- Regel / Logik: Wenn die Mailadresse fehlt, erzeugt das System eine Fehlermeldung mit fehlender Mailadresse; der Einkaeufer traegt die Mailadresse ein
- Regel / Logik: Wenn der automatische Mailversand trotz vorhandener Mailadresse fehlschlaegt, wird sehr selten der ERP-Verantwortliche eingeschaltet
- Regel / Logik: Die Excel-Anfragedateien sind schreibgeschuetzt und erlauben nur bestimmte Eingabespalten, z. B. VPE, MOQ und Preis
- Regel / Logik: Teile verweisen normalerweise auf ein Herstellerteil
- Regel / Logik: Wenn kein eindeutiger Herstellerteilbezug vorhanden ist, werden in der Anfrage alle Herstelleroptionen angezeigt
- Regel / Logik Elektronik: Elektronische Bauteile werden grundsaetzlich nur bei Vertragsdistributoren angefragt. Eine Brokeranfrage ist eine Entscheidung des Einkaeufers, wenn das Bedarfsdatum im Bestellvorschlag stark ueberschritten wird, kein Vertragsdistributor liefern kann und Verkaufstermine dadurch nicht eingehalten bzw. stark ueberschritten werden (Schnittstelle zu EK-033).
- Indikator fuer vollstaendigen Angebotseingang: Flowfield "Menge in Anfrage" = 0

## Varianten, Ausnahmen und Fehlerfaelle
- Variante: Eindeutiger Herstellerteilbezug vorhanden -> Anfrage bezieht sich auf dieses Herstellerteil
- Variante: Kein eindeutiger Herstellerteilbezug vorhanden -> Anfrage zeigt alle Herstelleroptionen
- Ausnahme: offene Rahmenmenge deckt Bedarf voll ab -> kein Anfragehaken, dadurch keine Anfrage
- Variante: offene Rahmenmenge deckt Bedarf nur teilweise ab -> Anfragehaken wird gesetzt
- Ausnahme: Geraet wird absehbar redesignt oder abgekuendigt -> Entwicklung per Mail oder muendlich kurz fragen, bevor neuer Rahmen auf Basis Vorjahresverbrauch gebildet wird
- Ausnahme: Lieferantenteil fehlt -> Entwicklung traegt Lieferantenteil ein
- Ausnahme: Mailadresse fehlt -> Fehlermeldung, Einkaeufer traegt Mailadresse ein
- Ausnahme: Mailversandfehler trotz vorhandener Mailadresse -> ERP-Verantwortlicher wird eingeschaltet (sehr selten)
- Ausnahme Elektronik: Brokeranfrage nur nach Einkaufsentscheidung, wenn Bedarfsdatum und Verkaufstermine stark ueberschritten werden und kein Vertragsdistributor liefern kann
- Variante: Kreditor/Broker steht auf "nicht Anfragen" -> manuelle Einzelanfrage durch Einkauf moeglich
- Folgeprozess-Kontext: Was passiert, wenn ein Lieferant nicht antwortet, gehoert zu EK-011 Angebots-Anmahnungen
- Folgeprozess-Kontext: Angebotserfassung und Angebotsauswertung gehoeren zu EK-005

## Konkretes Beispiel
- Referenzfall / Zeitraum: noch offen
- Kurzablauf: noch kein konkreter Einzelfall genannt
- Was war typisch? Markierung ueber Feld "Anfragen", automatische Erzeugung fuer moegliche Lieferantenteile
- Was war besonders? Herstelleroptionen werden angezeigt, wenn kein eindeutiger Herstellerteilbezug vorhanden ist

## Kennzahlen und Steuerung
- Genutzte Kennzahlen: Flowfield "Menge in Anfrage"
- Fristen / SLA / Zielwerte: noch offen
- Prozessfrequenz: bedarfsbezogen nach Festlegung der voraussichtlichen Einkaufsmenge

## Risiken, Probleme, Hinweise
- Pain Points: noch offen
- bekannte Qualitaetsprobleme: unklarer Herstellerteilbezug fuehrt zu Anzeige aller Herstelleroptionen
- Vermutete Luecken in der Beschreibung: keine zentrale EK-004-Muss-Frage offen; Folgeprozessfragen liegen bei EK-005/EK-011

## Offene Fragen
- Keine zentrale offene Muss-Frage fuer EK-004 bekannt.

## Validierung
- Letzte Bestaetigung durch: Thomas (Einkaufsleiter)
- Bestaetigt am: 2026-06-07
- Statusbegruendung: Trigger, manuelle Markierungslogik, sichtbare offene Rahmenmenge, Teilabdeckung, Jahresverbrauchsmenge des Vorjahres fuer neue Rahmen, Brokerentscheidung bei stark ueberschrittenem Bedarfsdatum/Verkaufstermin, manuelle Einzelanfragen bei Kreditoren mit Eigenschaft "nicht Anfragen", fehlende Lieferantenteile/Mailadressen, seltener Mailversandfehler mit ERP-Verantwortlichem, Excel-Anfrage und Herstelleroptionen beschrieben; Prozess- und Regel-Gate fuer EK-004 am 2026-06-14 bestanden
- Naechster Vertiefungsschritt: anzeigeunabhaengige BPMN-Modell-XML erzeugen und technisch pruefen
