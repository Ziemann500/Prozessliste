---
id: EK-011
abteilung: Einkauf
ebene: L3
cluster: Anfragewesen / RFQ
prozessname: Angebots-Anmahnungen versenden
status: beschrieben
vollstaendigkeit_pct: 99
owner_rolle: Kollegin 3 vor versendendem Einkaeufer vor anderem Einkaeufer
letzte_aktualisierung: 2026-06-16
---

# Angebots-Anmahnungen versenden

## Kurzbild
- Zweck / Ergebnis: Fehlende Angebote werden nachgehalten, bis entweder das Angebot eingetragen ist oder das Teil bestellt wurde und damit kein Angebot mehr notwendig ist
- In Scope: Erkennen fehlender Angebote, Wiederausloesung der Anfrage, ggf. Eingriff durch Einkaeufer bei Eile
- Out of Scope: Erstversand der Anfragen (EK-004), Angebotserfassung (EK-015), Lieferantenauswahl (EK-005)

## Einordnung
- Abteilung: Einkauf
- Ebene: L3
- Cluster: Anfragewesen / RFQ
- E2E-Kontext: Procure2Stock, Make2Stock
- Vorprozess(e): EK-004 Anfragen erstellen und versenden
- Folgeprozess(e): EK-015 Angebotspreise erfassen, EK-005 Angebote auswerten und Lieferant auswaehlen; bei dauerhaft nicht anbietendem Lieferanten EK-022 Lieferantensperre
- Trigger: Angebot fehlt fruehestens 5 bis 7 Tage nach Anfrageversand; es wurde noch nicht eingekauft

## Input
- Input 1: Position / Anfrage mit fehlendem Angebot
- Input 2: Datum des Anfrageversands als Fristbasis
- Input 3: Dringlichkeit / Eilfall, insbesondere dringend benoetigtes Material fuer Fertigungsauftrag
- Input 4: Anfragestatus und Information, ob bereits eingekauft wurde

## Output
- Output 1: Angebot ist eingetragen
- Output 2: Teil ist bestellt; dadurch ist kein Angebot mehr notwendig
- Output 3: Erneut versendete Anfrage, manuelle Mail oder telefonische Anmahnung als Zwischenschritt
- Output 4: Bei dauerhaft ausbleibender Angebotsabgabe wird der Lieferant gesperrt
- Output 5: Bei Bedarf wird bei einem anderen Lieferanten gekauft

## Rollen
- Hauptrolle / Owner: Einkauf
- Beteiligte Rollen: Kollegin 3 im Einkauf, versendender Einkaeufer, anderer Einkaeufer
- Externe Partner: Lieferant

## Systeme und Daten
- Systeme / Masken / Listen: Navision Anfragemaske, Anfrage-Routine, E-Mail, Telefon
- Wichtige Datenobjekte / Felder: Haken "gesendet" auf dem Angebotsdokument, Datum des Anfrageversands, Anfrageposition
- Relevante Stammdaten: Lieferant, Artikel, Lieferantenteil

## Wesentliche Schritte
1. Fehlendes Angebot wird erkannt.
2. Es wird geprueft, ob seit Anfrage fruehestens 5 bis 7 Tage vergangen sind.
3. Es wird geprueft, ob zu dem Bedarf bereits eingekauft wurde.
4. Nur wenn noch nicht eingekauft wurde, wird die Anfrage angemahnt.
5. Die Anmahnung erfolgt priorisiert: zuerst Kollegin 3, danach die Person, die die Anfrage versendet hat, danach ein anderer Einkaeufer.
6. Alternative A: Lieferant wird telefonisch angemahnt.
7. Alternative B: Es wird eine manuelle Mail an den Lieferanten verfasst.
8. Alternative C: Die urspruengliche Anfrage wird erneut versendet.
9. Fuer das erneute Versenden wird in Navision der Haken "gesendet" entfernt.
10. Anschliessend wird eine Funktion aufgerufen, die saemtliche Anfragen ohne Sendehaken versendet.
11. Nach der Anmahnung wird der Vorgang weiter beobachtet.
12. Der Prozess endet erst, wenn das Angebot eingetragen wurde oder das Teil bestellt ist und dadurch kein Angebot mehr notwendig ist.
13. Wenn der Lieferant dauerhaft kein Angebot abgibt, wird der Lieferant gesperrt.
14. Bei Bedarf wird bei einem anderen Lieferanten gekauft.

## Entscheidungen und Regeln
- Anmahnzeitpunkt: Fruehestens 5 bis 7 Tage nach Anfrageversand.
- Anmahnkriterium: Anfragen werden nur angemahnt, wenn noch nicht eingekauft wurde.
- Zustaendigkeit: Erste Prioritaet hat Kollegin 3. Wenn sie nicht anmahnt, folgt die Person, die die Anfrage versendet hat. Danach kann ein anderer Einkaeufer anmahnen.
- Anmahnkanal: Telefonat, manuelle Mail oder erneutes Versenden der urspruenglichen Anfrage.
- Systemroutine erneuter Versand: Sendehaken entfernen; danach Funktion aufrufen, die saemtliche Anfragen ohne Sendehaken versendet.
- Eskalationsende: Wenn ein Lieferant dauerhaft kein Angebot abgibt, wird der Lieferant gesperrt.
- Sperrentscheidung: Die Entscheidung trifft der Einkauf alleine; konkret einer der Einkaeufer.
- Prozessende: Endgueltig abgeschlossen ist der Prozess, wenn das Angebot eingetragen wurde oder wenn das Teil bestellt ist und damit kein Angebot mehr notwendig ist.
- Lieferantensperre: Die Umsetzung erfolgt ueber die Kreditorenkarte / das Feld "Sperre" im Lieferantenstamm; fachlicher Querbezug zu EK-022.
- Kein starrer automatischer Rhythmus; Anmahnung erfolgt situativ, fruehestens nach 5 bis 7 Tagen.
- Regelverweis: Detailregeln zur Bewertung von Eile / Kritikalitaet gehoeren spaeter in die Regeldatenbank.

## Varianten, Ausnahmen und Fehlerfaelle
- Rollenprioritaet: Kollegin 3 mahnt vorrangig an
- Rollenprioritaet: wenn Kollegin 3 nicht anmahnt, mahnt die Person an, die die Anfrage versendet hat
- Rollenprioritaet: wenn auch das nicht erfolgt, mahnt ein anderer Einkaeufer an
- Variante: Telefonat mit Lieferanten
- Variante: manuelle Mail an Lieferanten
- Variante: erneuter Anfrageversand ueber Navision-Funktion fuer Anfragen ohne Sendehaken
- Abbruch: Wenn bereits eingekauft wurde, wird die Anfrage nicht mehr angemahnt
- Abschlussvariante: Angebot wird eingetragen
- Abschlussvariante: Teil wird bestellt; Angebot ist nicht mehr notwendig
- Ausnahme: Lieferant bietet dauerhaft nicht an -> Lieferant wird gesperrt; bei Bedarf wird bei anderem Lieferanten gekauft

## Konkretes Beispiel
- Referenzfall / Zeitraum: noch offen
- Kurzablauf: noch kein konkreter Einzelfall dokumentiert
- Was war typisch? Erneutes Versenden durch Entfernen des "gesendet"-Hakens und Aufruf der Sammelfunktion fuer alle Anfragen ohne Sendehaken
- Was war besonders? Unterschiedliche Personen im Einkauf koennen die Anmahnung ausfuehren; es gibt mehrere Anmahnalternativen

## Kennzahlen und Steuerung
- Genutzte Kennzahlen: offene Angebote / fehlende Angebotsantworten
- Fristen / SLA / Zielwerte: fruehestens nach 5 bis 7 Tagen
- Prozessfrequenz: situativ

## Risiken, Probleme, Hinweise
- Pain Points: fehlende Angebote blockieren Bestellung / Auswertung
- bekannte Qualitaetsprobleme: dauerhaft nicht antwortende Lieferanten koennen Anfragen blockieren
- Vermutete Luecken in der Beschreibung: konkretes Beispiel fuer Validierung

## Offene Fragen
- Frage 1 (geklaert 2026-06-16): Anmahnung fruehestens 5 bis 7 Tage nach Anfrageversand.
- Frage 2 (geklaert 2026-06-16): Anfragen werden nur angemahnt, wenn noch nicht eingekauft wurde.
- Frage 3 (korrigiert 2026-06-16): Wenn ein Lieferant dauerhaft kein Angebot abgibt, wird der Lieferant gesperrt.
- Frage 4 (ueberholt 2026-06-16): Die fruehere Aussage, der Lieferant bleibe grundsaetzlich weiter anfragbar, ist fuer dauerhaft nicht anbietende Lieferanten korrigiert.
- Frage 5 (geklaert 2026-06-16): Prioritaet fuer Anmahnung: zuerst Kollegin 3, dann die Person, die die Anfrage versendet hat, danach ein anderer Einkaeufer.
- Frage 6 (geklaert 2026-06-16): Anmahnalternativen sind Telefonat, manuelle Mail oder erneuter Versand der urspruenglichen Anfrage.
- Frage 7 (geklaert 2026-06-16): Der Prozess ist endgueltig abgeschlossen, wenn das Teil bestellt ist und damit kein Angebot mehr notwendig ist oder wenn das Angebot eingetragen wurde.
- Frage 8 (geklaert 2026-06-16): Die Sperrentscheidung bei dauerhaft nicht anbietendem Lieferanten trifft der Einkauf alleine; konkret einer der Einkaeufer.

## Validierung
- Letzte Bestaetigung durch: Thomas (Einkaufsleiter)
- Bestaetigt am: 2026-06-16
- Statusbegruendung: Anmahnzeitpunkt, Negativkriterium "bereits eingekauft", Rollenprioritaet, Anmahnalternativen, Navision-Mechanismus fuer erneuten Versand, fachlicher Endzustand, Lieferantensperre bei dauerhaft ausbleibender Angebotsabgabe und Sperrentscheidung durch Einkauf geklaert
- Naechster Vertiefungsschritt: Formale Optikpruefung nachholen, sobald `$bpmn-optik-pruefer` verfuegbar ist
