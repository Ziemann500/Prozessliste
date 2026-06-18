# Einkauf - Prozessinventur

## Status
- Abteilungsstand: 82 %
- Letzter Bearbeitungsstand: 2026-06-15
- Standardanker: Bestellvorschlag

## Pflichtcluster
- [x] Bedarf und Entstehung im Bestellvorschlag
- [x] Pruefung, Priorisierung und Mengenfestlegung
- [x] Anfragewesen / RFQ
- [x] Lieferanten- und Herstellerauswahl
- [x] Bestellung / Freigabe / Ausloesung
- [x] Terminverfolgung / Engpass / Fehlteile / Eskalation
- [x] Stammdaten / Preise / Konditionen / Zuordnungslogik
- [x] Reklamationen, Sonderfaelle und Abweichungen

## Prozessliste
| ID | Ebene | Prozessname | Status | Datei |
|---|---|---|---|---|
| MW-001 | L3 | Planungslauf durchfuehren | beschrieben | MW-001-planungslauf-durchfuehren.md |
| MW-002 | L3 | Reservierungen manuell verwalten und anlegen | beschrieben | MW-002-reservierungen-manuell-verwalten.md |
| MW-003 | L3 | Naechtliche Reservierungslaeufe durchfuehren | beschrieben | MW-003-naechtliche-reservierungslaeufe-durchfuehren.md |
| MW-004 | L3 | Automatische Reservierungen tagsueber durchfuehren | beschrieben | MW-004-automatische-reservierungen-tagsueber-durchfuehren.md |
| EK-001 | L3 | Bestellvorschlag aus Planungslauf-Output erzeugen | beschrieben | EK-001-bestellvorschlag-generieren.md |
| EK-002 | L3 | Bedarfe verteilen | beschrieben | EK-002-bedarfe-verteilen.md |
| EK-003 | L3 | Einkaufsmenge festlegen | beschrieben | EK-003-einkaufsmenge-festlegen.md |
| EK-004 | L3 | Anfragen erstellen und versenden | beschrieben | EK-004-anfragen-erstellen-versenden.md |
| EK-005 | L3 | Angebote auswerten und Lieferant auswaehlen | beschrieben | EK-005-angebote-auswerten-lieferant-waehlen.md |
| EK-006 | L3 | Bestellung erzeugen und ausloesen | beschrieben | EK-006-bestellung-erzeugen-ausloesen.md |
| EK-007 | L3 | Sonderbestellung durchfuehren | beschrieben | EK-007-sonderbestellung-durchfuehren.md |
| EK-008 | L3 | Auftragsbestaetigung pflegen | beschrieben | EK-008-auftragsbestaetigung-pflegen.md |
| EK-009 | L3 | AB-Anmahnungen versenden | beschrieben | EK-009-ab-anmahnungen-versenden.md |
| EK-010 | L3 | Lieferanmahnungen versenden | beschrieben | EK-010-lieferanmahnungen-versenden.md |
| EK-011 | L3 | Angebots-Anmahnungen versenden | beschrieben | EK-011-angebots-anmahnungen.md |
| EK-012 | L3 | Fehlteileliste erstellen und Fehlteile-Meeting durchfuehren | beschrieben | EK-012-fehlteileliste-fehlteile-meeting.md |
| EK-014 | L3 | Hersteller-Lieferantenmatrix pflegen | beschrieben | EK-014-hersteller-lieferantenmatrix-pflegen.md |
| EK-015 | L3 | Angebotspreise erfassen | beschrieben | EK-015-preise-erfassen.md |
| EK-016 | L3 | Reklamation bearbeiten | beschrieben | EK-016-reklamation-bearbeiten.md |
| EK-017 | L3 | Rahmenbestellung abschliessen und verwalten | beschrieben | EK-017-rahmenbestellung-verwalten.md |
| EK-018 | L3 | Lieferantenbesuche durchfuehren | beschrieben | EK-018-lieferantenbesuche.md |
| EK-019 | L3 | Einkaufsseitige EOL-Erkennung und Meldung | beschrieben | EK-019-ltb-eol-abkuendigung.md |
| EK-020 | L3 | Lieferantenbewertung durchfuehren | kandidat | EK-020-lieferantenbewertung.md |
| EK-021 | L3 | Liefertermin vorziehen | beschrieben | EK-021-liefertermin-vorziehen.md |
| EK-022 | L3 | Neuen Lieferanten qualifizieren und anlegen | beschrieben | EK-022-lieferant-anlegen-qualifizieren.md |
| EK-023 | L3 | Teillieferung vorab abrufen | beschrieben | EK-023-teillieferung-abrufen.md |
| EK-024 | L3 | Bestellposition stornieren | beschrieben | EK-024-bestellposition-stornieren.md |
| EK-025 | L3 | Bestellmenge erhoehen | beschrieben | EK-025-mengenerhöhung-beauftragen.md |
| EK-026 | L3 | LTB-Entscheidung koordinieren | beschrieben | EK-026-ltb-entscheidung-koordinieren.md |
| EK-027 | L3 | LTB-Bestellung und Artikelsperrung | beschrieben | EK-027-ltb-bestellung-artikelsperrung.md |
| EK-028 | L3 | Materialkosten fuer neue Geraete ermitteln | beschrieben | EK-028-materialkosten-ermitteln.md |
| EK-029 | L3 | Interne Auskuenfte erteilen | beschrieben | EK-029-interne-auskuenfte-erteilen.md |
| EK-031 | L3 | Rechnungsabweichung klaeren | beschrieben | EK-031-rechnungsabweichung-klaeren.md |
| EK-032 | L3 | Sicherheitsbestand pflegen und pruefen | beschrieben | EK-032-sicherheitsbestand-pflegen.md |
| EK-033 | L3 | Broker-Beschaffung durchfuehren | beschrieben | EK-033-broker-beschaffung.md |
| EK-034 | L3 | Bevorratung Einkauf und Produktion | beschrieben | EK-034-handelsware-bevorratung-steuern.md |

## Entwicklungsprozesse als Voraussetzung (nicht Einkauf-eigene Prozesse)
- Herstellerartikel anlegen und freigeben (EK-013-Datei als Referenz) - Owner: Entwicklung. Voraussetzung fuer EK-014. Regel: Nur freigegebene Herstellerartikel duerfen bestellt werden. Broker-Ausnahme: Entwicklung genehmigt vorab, Ware geht nach WE direkt zu Entwicklung.
- Schnittstellenbefund 2026-05-10: Einkauf erhaelt keine aktive Meldung, wenn Entwicklung einen neuen Herstellerartikel freigibt. Der Einkauf bemerkt neue Artikel erst beim Einkaufen.

## Wichtige Schnittstellen
- Bedarfserzeugende Bereiche: Produktion, Lager, Projektierung, alle Abteilungen (Sonderbestellungen)
- Lieferanten / Hersteller: per Mail (custom Routine), Telefon, Lieferantenbesuche
- Lager / Wareneingang: Qualitaetspruefung, Maengelmeldung, Ruecksendung
- Buchhaltung / Rechnung: Gutschriften
- Produktion: Fehlteile-Meeting, FA-Verschiebung, Maengelmeldung; Produktions-Bevorratung ueber Fertigungslose ist kein Einkaufsprozess
- Vertrieb / Projektierung: Kundentermin-Verschiebung bei Fehlteilen
- Entwicklung: Herstellerartikel-Freigabe, EOL/LTB-Entscheidung, Broker-WE-Pruefung
- CWA: Programm zur Dokumentation der Prozesse in BPMN und operativer Einkaufsworkflow fuer Sonderbestellungen

## Noch offene Inventurluecken
- Prioritaet 2026-06-10: Einkauf soll vor Lagerabschluss priorisiert abgeschlossen werden.
- CWA-Klaerung 2026-06-10: CWA ist sowohl BPMN-Prozessdokumentation als auch operativer Einkaufsworkflow fuer Sonderbestellungen. Bei EK-007 zeigt ein CWA-Status die Beendigung des Workflows an.
- EOL-Software: Name unbekannt; Bedienung und gepflegte Herstellerartikel-Felder geklaert.
- Periodische Prozesse im Einkauf: zweite Challenge-Runde ohne spontanen neuen Prozessfund; im Abschlusscheck erneut pruefen.
- EK-020 Lieferantenbewertung: jaehrliche Bewertung bleibt Kandidat und wird am 2026-06-10 bewusst nicht bearbeitet; Top-10-Beobachtung ist beschrieben.
- Abschlusscheck 2026-06-10 ohne EK-020: Keine weiteren nicht dokumentierten Einkaufsprozesse aus periodischen, seltenen, Eskalations-, Kontroll-, Stammdaten- oder Analysefaellen genannt.
- EK-033 Broker-Beschaffung: elektronische Bauteile werden grundsaetzlich nur bei Vertragsdistributoren angefragt und eingekauft. Broker werden nur bei hohen Lieferzeiten oder Lieferproblemen angefragt. Brokerteile werden vor Einlagerung von der Entwicklung geprueft.
- EK-034 Bevorratung Einkauf und Produktion: Handelswaren-Bevorratung ist beschrieben. Jedes bevorratete Teil hat eine Wiederbeschaffungszeit; der Jahresverkauf ergibt sich vollautomatisch aus ERP-Daten. Bevorratungsmenge = 2 * Wiederbeschaffungszeit in Wochen / 52 * Jahresverkauf. Die Menge wird in einen fiktiven Verkaufsauftrag mit Liefertermin 2050 eingetragen. Nach Reservierung fuer Verkaufsauftraege der naechsten 2 Monate werden freie Bestaende auf den Bevorratungsauftrag reserviert. Wenn mindestens 50 % nicht reserviert werden koennen, erkennt das System die Unterdeckung automatisch und zeigt die Wiederbeschaffungsmenge an. Die Bevorratungsmenge wird in einem naechtlichen Lauf mindestens woechentlich angepasst; Wiederbeschaffungsmengen werden woechentlich ermittelt, angefragt und beschafft. Einkauf prueft alle paar Monate die Wiederbeschaffungszeit.
- EK-023 Teillieferung / Vorabmenge: Bei Fehlteilen wird in der Regel zuerst der Liefertermin insgesamt vorgezogen. Wenn nur Teile geliefert werden koennen, wird gesplittet. Kleine Mengen werden bei Fehlteilen oft separat vorab bestellt.
- EK-024 Storno Bestellposition: Der Einkaeufer entscheidet im Normalfall ueber das Storno; die Stornierung wird in Navision durchgefuehrt.
- EK-025 Bestellmenge erhoehen: Bei Mehrbedarf wird in der Regel eine weitere Bestellung angelegt; echte Mengenerhoehung einer bestehenden Bestellung ist Ausnahme / Einzelfall.
- Lieferanten-/Konditionsdaten: FIBU pflegt offensichtliche Informationen; Einkauf bleibt verantwortlich. Kritische Konditionsdaten werden laufend bei Bestellanlage beobachtet.
- Planungslauf / Laufkontrolle: Der naechtliche Planungslauf gehoert fachlich zur Materialwirtschaft (MW-001). Beim Oeffnen des Bestellvorschlags zeigt eine Meldung, wann der Planungslauf zuletzt gelaufen ist; der Bestellvorschlag wird taeglich geoeffnet. Ein ERP-Fenster zeigt, welche naechtlichen Laeufe erfolgreich durchgelaufen sind; Einkaufsleiter und Leiter Projektierung pruefen dieses Fenster regelmaessig, mindestens woechentlich. Wenn der Planungslauf nicht gelaufen ist, wird dies taeglich festgestellt und an den ERP-Verantwortlichen eskaliert. Der ERP-Verantwortliche prueft die Ursache; in der Regel laeuft der Planungslauf in der naechsten Nacht wieder.
- Reservierung: Der manuelle Reservierungsprozess ist MW-002. Der automatische Nachtprozess ist MW-003: Input sind bereits angelegte Reservierungen, Verkaufsauftraege, Fertigungsauftraege, Bestellungen und Lagerbestaende; Output ist eine aktualisierte Reservierungsliste mit neuen und geaenderten Reservierungen. Zusaetzlich gibt es MW-004 fuer automatische Reservierungen im Laufe des Tages. Die tatsaechliche Reservierung erfolgt in MW-003 und MW-004 anhand der Reservierungsregeln. Eine manuelle Ersatzlogik bei fehlgeschlagenen Reservierungslaeufen ist nicht notwendig; es wird auf den Reservierungslauf am Folgetag gewartet. Zwischen konkurrierenden Bedarfen gibt es keine fachliche Prioritaet: Wer zuerst kommt, gewinnt.
- Seltene Sonderfaelle: Lieferkrise ueber Brokerbeschaffung; Falschlieferung ueber Reklamation; Lieferantensperre ueber Kreditorenkarte; Datenfehler ggf. ueber uebergreifenden Prozess "Abweichung vom Soll".
- Seltener Sonderfall-Check 2026-06-09: Thomas fallen aktuell keine weiteren seltenen oder impliziten Einkaufs-Sonderfaelle ausserhalb der dokumentierten Kategorien ein. Im Abschlusscheck erneut pruefen.

## Naechste sinnvolle Einstiegsfragen (fuer Vertiefungsphase)
- EK-034: Fachlich beschrieben; Validierung am konkreten Beispielartikel wurde nicht durchgefuehrt und bleibt nur fuer spaetere Validierung relevant.
- MW-003: Klaeren, wie die aktualisierte Reservierungsliste fachlich zwischen Produktion und Verkauf unterscheidet.
- MW-004: Klaeren, welche Systemereignisse tagsueber automatische Reservierungen oder Aenderungen ausloesen.
- EK-001 / MW-001 Abgrenzung: MW-001 fuehrt den naechtlichen Planungslauf durch und nutzt dabei u. a. Verkaufsauftraege, Fertigungsauftraege, Bestellungen, Lagerbestaende, Wiederbeschaffungszeiten und Preisdatenbank. MW-001 liefert die Bedarfsspalten 0M bis 6M und Allzeitbedarf. EK-001 erzeugt daraus den Bestellvorschlag und zeigt nur Bedarfe an, deren Nummer noch in keinem anderen Bestellvorschlag enthalten ist.
- Naechster Arbeitsfaden: EK-020 Lieferantenbewertung spaeter beschreiben; danach finalen Einkaufsabschluss gegen harte Abschlusskriterien pruefen.
- Abschlusscheck Einkauf ohne EK-020 am 2026-06-10 ohne neue Prozessfunde abgeschlossen.
- Spaeter: Welche Kriterien und Konsequenzen hat die jaehrliche Lieferantenbewertung in Excel?
