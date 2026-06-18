---
id: EK-015
abteilung: Einkauf
ebene: L3
cluster: Stammdaten / Preise / Konditionen / Zuordnungslogik
prozessname: Angebotspreise erfassen
status: beschrieben
vollstaendigkeit_pct: 98
owner_rolle: System (Import-Routine) / Einkauf
letzte_aktualisierung: 2026-06-16
---

# Angebotspreise erfassen

## Kurzbild
- Zweck / Ergebnis: Angebotene Preise, Staffeln, VPE, MOQ und Lieferzeiten werden in die Preisdatenbank in Navision uebernommen; ungewoehnliche Zusatzbedingungen werden an den verantwortlichen Einkaeufer weitergegeben; die Erfassung ist abgeschlossen, wenn die Anfrage geschlossen ist
- In Scope: Ruecklauf der Excel-Anfragen, Ablage im Importordner, Pruefung auf Sonderregeln, automatischer Import, manuelle Erfassung von PDF-Angeboten oder Mails ohne Excel, Weiterleitung ungewoehnlicher Zusatzbedingungen
- Out of Scope: Anfrageerstellung (EK-004), Lieferantenentscheidung (EK-005)

## Einordnung
- Abteilung: Einkauf
- Ebene: L3
- Cluster: Stammdaten / Preise / Konditionen / Zuordnungslogik
- E2E-Kontext: Procure2Stock, Make2Stock
- Vorprozess(e): EK-004 Anfragen erstellen und versenden
- Folgeprozess(e): EK-005 Angebote auswerten und Lieferant auswaehlen
- Trigger: Angebotsantwort des Lieferanten geht ein. Alle Angebote kommen per Mail, ausser bei telefonischen Anfragen.

## Input
- Input 1: Ausgefuellte Excel-Anfragedatei vom Lieferanten
- Input 2: E-Mail mit Angebotsantwort
- Input 3: PDF-Angebot oder Mail ohne ausgefuellte Excel-Datei
- Input 4: Sonderregeln oder Hinweise aus der Angebots-Mail
- Input 5: Telefonische Preisangabe bei telefonischer Anfrage

## Output
- Output 1: Preisdatenbank in Navision mit VPE, MOQ, Preisen, Staffelpreisen und Lieferzeiten aktualisiert
- Output 2: Angebotsdaten stehen fuer EK-005 zur Auswertung bereit
- Output 3: Ungewoehnliche Zusatzbedingungen sind an den verantwortlichen Einkaeufer weitergeleitet
- Output 4: Anfrage ist durch Import oder durch die Angebotsbearbeitung geschlossen; damit ist die Angebotserfassung fachlich abgeschlossen
- Output 5: Erfolgreich importierte Dateien sind in einen Archivordner verschoben
- Output 6: Weiterleitung ungewoehnlicher Zusatzbedingungen ist per Mail erfolgt
- Output 7: Alte offene Anfragen werden regelmaessig geschlossen

## Rollen
- Hauptrolle / Owner: System (Import-Routine) / Einkauf
- Beteiligte Rollen: Person im Einkauf fuer Angebotsbearbeitung / manuelle Erfassung, verantwortlicher Einkaeufer, ERP-Verantwortlicher
- Externe Partner: Lieferant

## Systeme und Daten
- Systeme / Masken / Listen: Navision Preisdatenbank, Import-Routine, Excel, E-Mail-Ordner, spezieller Dateiordner fuer Importdateien
- Wichtige Datenobjekte / Felder: VPE, MOQ, Preis, Staffelpreise, Lieferzeit, Lieferant, Artikel, Lieferantenteil
- Relevante Stammdaten: Lieferant, Herstellerteil, Lieferantenteil, Preiszeilen

## Wesentliche Schritte
**Weg A: strukturierter Excel-Ruecklauf**
1. Lieferant fuellt die von EK-004 erzeugte Excel-Anfrage aus.
2. Die Excel-Datei ist schreibgeschuetzt; bearbeitbar sind nur definierte Spalten wie VPE, MOQ und Preis.
3. Der Lieferant sendet die ausgefuellte Datei an einen definierten E-Mail-Ordner.
4. Wenn die Antwort an eine andere Mailadresse gesendet wird, wird sie an diesen Ordner weitergeleitet.
5. Die Dateien werden aus dem Mailordner in einen speziellen Dateiordner geschrieben.
6. In der Angebots-Mail wird kurz geprueft, ob Sonderregeln oder besondere Hinweise gelten.
7. Die Import-Routine schreibt die Angebotsdaten in die Preisdatenbank.
8. Beim Import wird die Anfrage geschlossen.
9. Erfolgreich eingelesene Dateien werden in einen Archivordner geschrieben.
10. Wenn ungewoehnliche Zusatzbedingungen genannt werden, leitet die Person, die Angebote bearbeitet, den Hinweis an den verantwortlichen Einkaeufer weiter.
11. Sobald die Anfrage geschlossen ist, ist die Erfassung abgeschlossen.

**Weg B: PDF-Angebot oder Mail ohne Excel**
1. Lieferant sendet ein PDF-Angebot oder eine Mail, ohne eine importfaehige Excel-Datei mitzusenden.
2. Das Angebot wird haendisch in die Preisdatenbank eingetragen.
3. Die Angebotsbearbeitung schliesst die Anfrage, wenn die Erfassung abgeschlossen ist.

**Weg C: telefonische Anfrage**
1. Bei einer telefonischen Anfrage kommt die Preisangabe nicht als normale Angebots-Mail herein.
2. Der Preis wird manuell in die Preisdatenbank eingetragen.
3. Sobald die Anfrage geschlossen ist, ist die Erfassung abgeschlossen.

## Entscheidungen und Regeln
- Regel / Logik: Standardweg ist der automatische Import ausgefuellter Excel-Anfragedateien.
- Regel / Logik: Vor bzw. waehrend der Verarbeitung wird die Angebots-Mail kurz auf Sonderregeln geprueft.
- Regel / Logik: Es ist nicht festgelegt, welche Zusatzbedingungen als ungewoehnlich gelten. Die Person, die Angebote eintraegt, entscheidet nach Einschaetzung, ob an den verantwortlichen Einkaeufer weitergeleitet wird.
- Regel / Logik: Die Preisdatenbank wird trotzdem gepflegt.
- Regel / Logik: PDF-Angebote und Mails ohne ausgefuellte Excel-Datei koennen nicht importiert werden und werden manuell in die Preisdatenbank eingetragen.
- Regel / Logik: Beim Import wird die Anfrage geschlossen.
- Regel / Logik: Nach erfolgreichem Import wird die eingelesene Datei in einen Archivordner geschrieben.
- Regel / Logik: Bei manueller Angebotserfassung schliesst die Angebotsbearbeitung die Anfrage, wenn die Erfassung abgeschlossen ist.
- Regel / Logik: Fachliches Prozessende ist die geschlossene Anfrage.
- Regel / Logik: Alte Anfragen werden regelmaessig durch die Angebotsbearbeitung geschlossen.
- Regel / Logik: Bei technischen Importproblemen versucht zuerst der Einkauf bzw. die Angebotsbearbeitung das Problem zu loesen; danach wird der Import aller noch nicht importierten Dateien fortgesetzt.
- Regel / Logik: Wenn der Einkauf bzw. die Angebotsbearbeitung bei Importproblemen nicht weiterkommt, behebt der ERP-Verantwortliche das Problem.
- Regel / Logik: Nach dem Import erfolgt keine Plausibilisierung von Preisen, MOQ, VPE oder Lieferzeiten.
- Regel / Logik: Weiterleitung ungewoehnlicher Zusatzbedingungen an den verantwortlichen Einkaeufer erfolgt per Mail.
- Regel / Logik: Fehlerhafte Preise werden nicht systematisch erkannt; wenn der Preis zum Nachteil des Lieferanten falsch ist, meldet sich vermutlich der Lieferant.
- Regel / Logik: Wenn ein fehlerhafter Preis zum Nachteil von Boening ist, wird er moeglicherweise nicht erkannt.
- Regel / Logik: Deutlich teurere Preise fallen in der Angebotsauswertung auf und koennen zu Nachverhandlung fuehren.
- Manuelle Ermessensentscheidungen: Die Person, die Angebote eintraegt, entscheidet, ob eine Zusatzbedingung weitergeleitet wird.
- Manuelle Ermessensentscheidungen: Bei manueller Erfassung entscheidet die erfassende Person, ob noch mit weiteren Angeboten gerechnet wird.

## Varianten, Ausnahmen und Fehlerfaelle
- Variante A: Excel-Rueckantwort an richtigen Mailordner -> Dateiablage -> automatischer Import
- Variante B: Excel-Rueckantwort an andere Mailadresse -> Weiterleitung an Mailordner -> Dateiablage -> automatischer Import
- Variante C: PDF-Angebot oder Mail ohne Excel -> manuelle Erfassung
- Variante D: Telefonische Anfrage -> Preis kommt nicht per Mail -> Preis wird in die Preisdatenbank eingetragen
- Ausnahme: Zusatzbedingungen oder besondere Hinweise in der Angebots-Mail -> Person, die Angebote eintraegt, entscheidet ueber Weiterleitung; Preisdatenbank wird trotzdem gepflegt
- Ausnahme: Technischer Importfehler -> zuerst Klaerung durch Einkauf / Angebotsbearbeitung; wenn das nicht klappt, Klaerung durch ERP-Verantwortlichen; danach Import der noch nicht importierten Dateien fortsetzen
- Kontrolle: Alte Anfragen werden regelmaessig geschlossen.
- Eskalation: Wenn der Einkauf bzw. die Angebotsbearbeitung das Importproblem nicht loesen kann, geht es an den ERP-Verantwortlichen
- Medienbruch: PDF-Angebot oder Mail ohne Excel erfordert manuelle Uebertragung

## Konkretes Beispiel
- Referenzfall / Zeitraum: noch offen
- Kurzablauf: Lieferant sendet ausgefuellte Excel-Anfrage zurueck; Datei wird in Importordner geschrieben; Mail wird auf Sonderregeln geprueft; Import schreibt in Preisdatenbank
- Was war typisch? Strukturierter Excel-Ruecklauf mit automatischem Import
- Was war besonders? PDF-Angebote und Mails ohne Excel koennen nicht importiert werden und muessen manuell eingetragen werden

## Kennzahlen und Steuerung
- Genutzte Kennzahlen: noch offen
- Fristen / SLA / Zielwerte: noch offen
- Prozessfrequenz: bedarfsbezogen nach Angebotsruecklauf

## Risiken, Probleme, Hinweise
- Pain Points: PDF-Angebote und Mails ohne Excel erzeugen manuellen Aufwand
- bekannte Qualitaetsprobleme: Zusatzbedingungen in Mails muessen erkannt und weitergegeben werden
- Vermutete Luecken in der Beschreibung: genaue Abgrenzung "ungewoehnlich", konkrete Nachverhandlung / Entscheidung in EK-005

## Offene Fragen
- Frage 1: keine feste Kriterienregel; Ermessensentscheidung der Person, die Angebote eintraegt
- Frage 2: Wie laeuft die Nachverhandlung ab, wenn ein Preis deutlich teurer ist als erwartet?
- Frage 3: Gibt es typische Importfehler, die fachlich anders behandelt werden muessen?
- Frage 4: Gibt es eine Vorgabe, wie lange die Mailweiterleitung oder der Archivordner aufbewahrt wird?
- Frage 5: Gibt es Faelle, in denen eine Anfrage nach einem Import bewusst wieder geoeffnet wird?
- Frage 6: In welchem Rhythmus werden alte Anfragen geschlossen?

## Validierung
- Letzte Bestaetigung durch: Thomas (Einkaufsleiter)
- Bestaetigt am: 2026-06-07
- Statusbegruendung: Ruecklaufwege, Mailordner, Dateiablage, Preisdatenbankpflege, manuelle Erfassung, Schliessen der Anfrage, Archivierung, Importfortsetzung, Eskalation an ERP-Verantwortlichen, fehlende Plausibilisierung, Mailweiterleitung und Risiko fehlerhafter Preise beschrieben; konkrete Nachverhandlung gehoert zu EK-005
- Naechster Vertiefungsschritt: EK-015 fuer BPMN-Gate und Zeichnung vorbereiten
