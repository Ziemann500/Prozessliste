# Einkauf – Prozessinventur

## Status
- Abteilungsstand: 67 %
- Letzter Bearbeitungsstand: 2026-05-10
- Standardanker: Bestellvorschlag

## Pflichtcluster
- [x] Bedarf und Entstehung im Bestellvorschlag
- [x] Prüfung, Priorisierung und Mengenfestlegung
- [x] Anfragewesen / RFQ
- [x] Lieferanten- und Herstellerauswahl
- [x] Bestellung / Freigabe / Auslösung
- [x] Terminverfolgung / Engpass / Fehlteile / Eskalation
- [x] Stammdaten / Preise / Konditionen / Zuordnungslogik
- [x] Reklamationen, Sonderfälle und Abweichungen

## Prozessliste
| ID | Ebene | Prozessname | Status | Datei |
|---|---|---|---|---|
| EK-001 | L3 | Bestellvorschlag generieren | kandidat | EK-001-bestellvorschlag-generieren.md |
| EK-002 | L3 | Bedarfe verteilen | beschrieben | EK-002-bedarfe-verteilen.md |
| EK-003 | L3 | Einkaufsmenge festlegen | beschrieben | EK-003-einkaufsmenge-festlegen.md |
| EK-004 | L3 | Anfragen erstellen und versenden | kandidat | EK-004-anfragen-erstellen-versenden.md |
| EK-005 | L3 | Angebote auswerten und Lieferant auswählen | kandidat | EK-005-angebote-auswerten-lieferant-waehlen.md |
| EK-006 | L3 | Bestellung erzeugen und auslösen | beschrieben | EK-006-bestellung-erzeugen-ausloesen.md |
| EK-007 | L3 | Sonderbestellung durchführen | beschrieben | EK-007-sonderbestellung-durchfuehren.md |
| EK-008 | L3 | Auftragsbestätigung pflegen | beschrieben | EK-008-auftragsbestaetigung-pflegen.md |
| EK-009 | L3 | AB-Anmahnungen versenden | beschrieben | EK-009-ab-anmahnungen-versenden.md |
| EK-010 | L3 | Lieferanmahnungen versenden | beschrieben | EK-010-lieferanmahnungen-versenden.md |
| EK-011 | L3 | Angebots-Anmahnungen versenden | beschrieben | EK-011-angebots-anmahnungen.md |
| EK-012 | L3 | Fehlteileliste erstellen und Fehlteile-Meeting durchführen | beschrieben | EK-012-fehlteileliste-fehlteile-meeting.md |
| EK-014 | L3 | Hersteller-Lieferantenmatrix pflegen | beschrieben | EK-014-hersteller-lieferantenmatrix-pflegen.md |
| EK-015 | L3 | Angebotspreise erfassen | beschrieben | EK-015-preise-erfassen.md |
| EK-016 | L3 | Reklamation bearbeiten | beschrieben | EK-016-reklamation-bearbeiten.md |
| EK-017 | L3 | Rahmenbestellung abschließen und verwalten | beschrieben | EK-017-rahmenbestellung-verwalten.md |
| EK-018 | L3 | Lieferantenbesuche durchführen | kandidat | EK-018-lieferantenbesuche.md |
| EK-019 | L3 | Einkaufsseitige EOL-Erkennung und Meldung | beschrieben | EK-019-ltb-eol-abkuendigung.md |
| EK-020 | L3 | Lieferantenbewertung durchführen | kandidat | EK-020-lieferantenbewertung.md |
| EK-021 | L3 | Liefertermin vorziehen | beschrieben | EK-021-liefertermin-vorziehen.md |
| EK-022 | L3 | Neuen Lieferanten qualifizieren und anlegen | beschrieben | EK-022-lieferant-anlegen-qualifizieren.md |
| EK-023 | L3 | Teillieferung vorab abrufen | kandidat | EK-023-teillieferung-abrufen.md |
| EK-024 | L3 | Bestellposition stornieren | kandidat | EK-024-bestellposition-stornieren.md |
| EK-025 | L3 | Bestellmenge erhöhen | kandidat | EK-025-mengenerhöhung-beauftragen.md |
| EK-026 | L3 | LTB-Entscheidung koordinieren | beschrieben | EK-026-ltb-entscheidung-koordinieren.md |
| EK-027 | L3 | LTB-Bestellung und Artikelsperrung | beschrieben | EK-027-ltb-bestellung-artikelsperrung.md |
| EK-028 | L3 | Materialkosten für neue Geräte ermitteln | beschrieben | EK-028-materialkosten-ermitteln.md |
| EK-029 | L3 | Interne Auskünfte erteilen | beschrieben | EK-029-interne-auskuenfte-erteilen.md |
| EK-030 | L3 | Reservierungen verwalten und anlegen | beschrieben | EK-030-reservierungen-verwalten.md |
| EK-031 | L3 | Rechnungsabweichung klären | beschrieben | EK-031-rechnungsabweichung-klaeren.md |
| EK-032 | L3 | Sicherheitsbestand pflegen und prüfen | kandidat | EK-032-sicherheitsbestand-pflegen.md |
| EK-033 | L3 | Broker-Beschaffung durchführen | beschrieben | EK-033-broker-beschaffung.md |

## Entwicklungsprozesse als Voraussetzung (nicht Einkauf-eigene Prozesse)
- **Herstellerartikel anlegen und freigeben** (EK-013-Datei als Referenz) — Owner: Entwicklung. Voraussetzung für EK-014. Regel: Nur freigegebene Herstellerartikel dürfen bestellt werden. Broker-Ausnahme: Entwicklung genehmigt vorab, Ware geht nach WE direkt zu Entwicklung → eigener Lager-Pfad.
- **Schnittstellenbefund (2026-05-10):** Einkauf erhält KEINE aktive Meldung, wenn Entwicklung einen neuen Herstellerartikel freigibt. Der Einkauf bemerkt neue Artikel erst beim Einkaufen (passiv). Prozesskanditat: „Neue Herstellerartikel kommunizieren" — noch nicht bestätigt.

## Wichtige Schnittstellen
- Bedarfserzeugende Bereiche: Produktion, Lager, Projektierung, alle Abteilungen (Sonderbestellungen)
- Lieferanten / Hersteller: per Mail (custom Routine), Telefon, Lieferantenbesuche
- Lager / Wareneingang: Qualitätsprüfung, Mängelmeldung, Rücksendung
- Buchhaltung / Rechnung: Gutschriften (tbd)
- Produktion: Fehlteile-Meeting, FA-Verschiebung, Mängelmeldung
- Vertrieb / Projektierung: Kundentermin-Verschiebung bei Fehlteilen
- Entwicklung: Herstellerartikel-Freigabe (EK-013), EOL/LTB-Entscheidung (EK-019)
- CWA: Workflow-Software für Sonderbestellungen und Genehmigungen

## Noch offene Inventurlücken
- EK-002: Verteilungsmechanismus unklar
- AB-Abweichungsbehandlung (EK-008): Termin-/Mengen-/Preisabweichung
- Zuständigkeit Angebots-Anmahnungen: Einkäufer oder Kollegin 3?
- Gutschriften-Monitoring: kein bekannter Mahnprozess
- Broker-Ausnahmeregelung: geklärt (EK-033 angelegt) — offen: Was passiert nach Entwicklungsprüfung?
- Rahmenbestellung: Navision-Abbildung und Tranchensteuerung unklar
- EOL-Software: Name und Abonnement-Modell unbekannt
- Bedarfsmeldungsprozess in CWA noch nicht beschrieben

## Nächste sinnvolle Einstiegsfragen (für Vertiefungsphase)
- Wie ist die Rahmenbestellung in Navision abgebildet?
- Wie läuft die zweite Challenge-Runde: Gibt es Prozesse, die nur monatlich oder jährlich laufen?
