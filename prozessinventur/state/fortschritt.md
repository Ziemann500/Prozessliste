# Fortschrittsnotizen Prozessinventur

## Übergreifende Leitplanken
- Prozentwerte sind heuristische Arbeitsstände.
- Vor jeder Unterbrechung müssen Statusdatei und Notizen aktualisiert werden.
- Offene Fragen lieber explizit notieren als stillschweigend modellieren.

## Offene bereichsübergreifende Punkte
- Qualitätsprüfung Wareneingang: Schnittstelle Lager ↔ Einkauf (Mängelmeldung)
- CWA: Prozessdokumentation in BPMN und operativer Einkaufsworkflow fuer Sonderbestellungen (geklaert 2026-06-10)
- EOL-Software: Name noch unbekannt — betrifft Einkauf + Entwicklung

## Sitzungslog

### 2026-05-07 – Einkauf
- Teilnehmer: Thomas (Einkaufsleiter)
- Ausgangspunkt: Neu gestartet, Anker Bestellvorschlag
- Neu identifizierte Prozesse:
  - EK-001: Bestellvorschlag generieren (nächtlicher Lauf, custom)
  - EK-002: Bedarfe verteilen (Einkaufsleiter → 2 Einkäufer)
  - EK-003: Einkaufsmenge festlegen (VPE, MOQ, Historik)
  - EK-004: Anfragen erstellen und versenden (automatisiert per Mail)
  - EK-005: Angebote auswerten und Lieferant auswählen
- Wichtigste Erkenntnisse:
  - Bestellvorschlag ist selbst programmiert, läuft jede Nacht
  - Zeigt täglich nur neue Bedarfe (Delta-Ansicht)
  - Zeitraster: sofort, 1M, 2M, 3M, 4M, 5M, 6M, allzeit
  - Artikel → freigegebene Herstellerartikel → Lieferanten (1:n:n)
  - Flowfield "Menge in Anfrage" = 0 → alle Angebote eingegangen
  - Systemvorschlag: bester Preis mit rechtzeitiger Lieferzeit
  - Ggf. Splittung möglich

### 2026-05-08 – Einkauf (Fortsetzung)
- Teilnehmer: Thomas (Einkaufsleiter)
- Ausgangspunkt: Cluster 5 (Bestellauslösung)

**Cluster 5 — Bestellung / Freigabe / Auslösung:**
- EK-006: Bestellung aus Bestellvorschlag (Filter nach Lieferant → erzeugen) oder manuell (überwiegend)
- Custom Mail-Routine: 1 oder mehrere Bestellungen gleichzeitig versenden
- GL-Freigabe ab ~50.000 € oder Einzelfallentscheid — per Mail oder Unterschrift, kein Systemeintrag
- Menge auf mehrere Liefertermine aufteilbar
- EK-007: Sonderbestellung = Teile ohne Artikelnummer; Bedarfsmeldung und Genehmigung laufen in CWA
  - Genehmigung: Abteilungsleiter bis 500 €, GL ab 501 €
  - Kollegin 3 erhält Link per Mail → legt Bestellung in Navision an (Nummernserie Sonderxxxx)
- Dritte Kollegin im Einkauf zuständig für: Sonderbestellungen, AB-Pflege, Angebote einlesen, AB-Anmahnungen, Lieferanmahnungen, Angebots-Anmahnungen

**Cluster 6 — Terminverfolgung / Engpass / Fehlteile:**
- EK-008: AB kommt per Mail → manuelle Erfassung AB-Nummer + Liefertermin in Navision
- EK-009: Wöchentliche Routine → AB-Anmahnungen per Mail bei fehlenden Lieferterminen
- EK-010: Wöchentliche Routine → Lieferanmahnungen bei überfälligen Bestellungen; Mahnschleife bis Terminnennung; bei Dringlichkeit Telefonat
- EK-011: Angebots-Anmahnungen: "gesendet"-Haken entfernen → Anfrage-Routine sendet erneut; kein eigener Rhythmus
- EK-012: Fehlteileliste wöchentlich (Navision-Routine, 8-Wochen-Horizont, nicht reservierte Teile) → Export nach Excel → wöchentliches Meeting (GL, Einkauf, Produktion, Projektierung) → Entscheidung: Eilbestellung / FA-Verschiebung / Kundentermin-Verschiebung

**Cluster 7 — Stammdaten / Preise / Konditionen:**
- EK-013: Herstellerartikel nur von Entwicklung angelegt und freigegeben; Muster bei Fertigungsartikeln; Elektronik nur bei Vertragsdistributoren (Ausnahme: Broker)
- EK-014: Hersteller-Lieferantenmatrix in Navision, gepflegt von Einkauf; Lieferanteneinträge automatisch erzeugt; Linecard bei Lieferantenbesuchen abgeglichen
- EK-015: Navision generiert Excel-Anfragelisten → Lieferant füllt aus → Routine importiert Preise/Staffeln/Lieferzeit; schriftliche Angebote → manuelle Erfassung Kollegin 3

**Cluster 8 — Reklamationen / Sonderfälle:**
- EK-016: Mängelmeldung (Lager bei Wareneingang oder Produktion) → Einkäufer legt Reklamation in Navision an → Ersatzlieferung (neue Bestellung) und/oder Gutschrift + Rücksendung (Navision-Dokument, Lager wickelt ab); Gutschrift in Navision auf Reklamation erfasst

**Challenge-Runde ergab:**
- EK-017: Rahmenbestellungen bei Mechanik (Jahresrahmen, 50/50 Tranchen, Stornoregelung → Nachberechnung bei Storno)
- EK-018: Lieferantenbesuche (regelmäßig + anlassbezogen, Linecard-Abgleich)
- EK-019: EOL/LTB — eigene Software meldet Abkündigungen; Entwicklung entscheidet Alternative/Redesign/LTB
- EK-020: Lieferantenbewertung jährlich in Excel (automatische Kriterien: Liefertreue, Reklamationen; manuelle: Kulanz)

**Sättigungssignal:** Thomas konnte in Challenge-Runde keine weiteren monatlichen/jährlichen Prozesse nennen.

## Offene Lücken Einkauf (für nächste Vertiefungsphase)
- EK-002: Verteilungsmechanismus ungeklärt
- EK-006: Warum überwiegend manuell statt aus Bestellvorschlag?
- EK-008: Behandlung bei AB-Abweichungen (Termin, Menge, Preis)
- EK-011: Zuständigkeit Angebots-Anmahnungen (Einkäufer oder Kollegin 3?)
- EK-016: Gutschriften-Monitoring fehlt
- EK-017: Navision-Abbildung Rahmenbestellung; Tranchensteuerung
- EK-018: Dokumentation und Rhythmus Lieferantenbesuche
- EK-019: Name EOL-Software; LTB-Mengenlogik
- EK-020: Bewertungskriterien, Konsequenzen, Zuständigkeit
- Broker-Ausnahmeregelung: wer genehmigt?
- CWA-Sonderbestellungsworkflow beschrieben; ein CWA-Status zeigt die Beendigung des Workflows an

## Offene Fragen aus letzter Challenge-Runde (noch nicht beantwortet)
- Rechnungsprüfung: Macht das Einkauf, Buchhaltung oder beide? Eigenständiger Einkaufsprozess?
- Bestelländerungen: Was passiert, wenn nach Bestellauslösung Menge oder Termin geändert werden muss?
- Neue Lieferanten anlegen: Gibt es einen Qualifikations- oder Anlageprozess vor dem ersten Kauf?

## Nächster Schritt
- Einkauf: Nächste offene Frage (zuletzt gestellt, noch nicht beantwortet): Wer pflegt Dispositionsparameter (Mindestbestand, Sicherheitsbestand, WBZ, Losgröße) in Navision?
- Danach: Weitere offene Kandidaten aus Lückenjagd (Projektbeschaffung/Refit, Broker, Alternativen, Controlling)
- Lager starten (Anker: Wareneingang) — noch komplett offen
- Einkauf: Thomas liefert noch weitere Themen nach → als Interviewliste aufnehmen und abarbeiten

### 2026-05-10 – Einkauf (Lückenjagd + Korrekturen)
- EK-013 (Herstellerartikel freigeben) aus Einkauf entfernt → gehört zu Entwicklung. Alle 5 PDFs aktualisiert.
- Schnittstellenbefund: Einkauf erfährt von neuen freigegebenen Herstellerartikeln nicht aktiv — bemerkt sie erst beim Einkaufen.
- Lückenjagd-Scans durchgeführt: 6 strukturierte Scans gegen alle 30 EK-Prozesse. Offene Kandidaten identifiziert (Rechnungsprüfung, Projektbeschaffung, Dispositionsparameter, Broker, Controlling, LTB-Überwachung, Gutschriften-Monitoring).
- Rechnungsprüfung → Verwaltung (nicht Einkauf). Schnittstelle: Verwaltung meldet Preisabweichung an Einkauf.
- EK-031 (Rechnungsabweichung klären) neu angelegt und beschrieben: Einkauf prüft Ursache, gibt Preis per Mail frei oder fordert Rechnungskorrektur beim Lieferanten. Freigabe nur per Mail — kein Navision-Eintrag (ERP-kritische Lücke).
- Einkauf: 30 Prozesse (11 kandidat, 19 beschrieben).
- Zuletzt gestellte Frage (noch nicht beantwortet): Wer pflegt Dispositionsparameter in Navision?

## Ausstehende Einkauf-Nachlieferung
- Thomas kündigt weitere Einkaufsthemen an (noch nicht spezifiziert)
- Wenn geliefert: als offene Interviewfragen in Einkauf-Index eintragen und in nächster Session abarbeiten
- Einkauf darf erst als vollständig markiert werden, wenn diese Nachlieferung eingearbeitet ist

## Strukturentscheidungen
- 2026-05-10: EK-013 (Herstellerartikel anlegen und freigeben) aus Einkauf-Index entfernt. Prozessinhaber ist Entwicklung, nicht Einkauf. Verbleibt als Referenzdatei für Schnittstelle. Einkauf-relevante Regeln (Freigabepflicht, Broker-Ausnahme) in _index.md als Schnittstellennotiz gesichert. Broker-Wareneingang-Sonderpfad (Ware → Entwicklung, nicht Lager) als Lager-Kandidat vorgemerkt.

### 2026-05-14 – Einkauf (Datenmodell + Dispositionsparameter)
- Datenmodell Navision bestätigt: Artikel → Herstellerbezeichnungen (Owner: Entwicklung, freigegeben/gesperrt) → Lieferantenzeilen (Owner: Einkauf) → Preiszeilen (MOQ, VPE, Staffelpreise)
- MOQ und VPE stehen in den Preiszeilen je Beschaffungsalternative — nicht am Artikel selbst (EK-003 aktualisiert, Status → beschrieben)
- Sicherheitsbestand: reaktiv vom Einkauf eingetragen (bei hohen Lieferzeiten); alle paar Monate periodisch auf Sinnhaftigkeit geprüft
- EK-032 (Sicherheitsbestand pflegen und prüfen) neu angelegt, Status kandidat
- Glossar: VPE, MOQ, Herstellerbezeichnung, Lieferantenzeile, Preiszeile, Sicherheitsbestand, freigegebener Herstellerartikel — alle vorläufig definiert
- Kritische Begriffe: VPE, MOQ, freigegebener Herstellerartikel aus offener Liste entfernt; CWA wurde spaeter als BPMN-Dokumentation und operativer Sonderbestellungsworkflow geklaert (2026-06-10)
- Zuletzt gestellte Frage (noch offen): Gibt es außer Sicherheitsbestand weitere Dispositionsparameter am Artikel (Mindestbestand, WBZ, Losgröße)?

## Offene Prozesskandidaten — nachzufragen

### CWA-Sonderbestellungsworkflow (2026-05-14, von Thomas angekuendigt)
- Thomas erklärt den Prozess später
- Naechste Frage: Gibt es einen konkreten Referenzfall fuer EK-007 zur Validierung?

### Wiederbeschaffungszeit pflegen (2026-05-14, von Thomas angekündigt)
- Gilt für bevorratete Artikel: Fertigungsartikel und Einkaufsartikel
- Wird auf Artikelebene eingetragen
- Owner: Einkauf
- Thomas erklärt den Prozess später
- Nächste Frage: Wann und wie wird die WBZ eingetragen — bei Neuanlage, auf Zuruf, periodisch? Und was passiert, wenn sie falsch ist?

### Kanban (2026-05-14, von Thomas angekündigt)
- Thomas erklärt Kanban später
- Drei Prozesse bestätigt: einer in Produktion, einer in Einkauf, einer in Lager
- Nächste Frage: Wie funktioniert der Kanban-Prozess bei euch konkret — was ist der Auslöser, wer bestellt, wie wird der Bestand überwacht?

## Nächste offene Frage (Einkauf)
- EK-016: Was zaehlt als Abschluss einer Reklamation?

## Offene Erinnerungen (von Thomas angekündigt, noch nicht besprochen)
1. Kanban: 3 Prozesse (Produktion, Einkauf, Lager)
2. Wiederbeschaffungszeit pflegen (Einkauf, für bevorratete Artikel)
3. CWA-Sonderbestellungsworkflow

## Restliste vor Abschluss
- Einkauf: Vertiefungsphase und Validierung nach Abschluss Lager
- Lager: alle 8 Pflichtcluster noch offen
- Uebergreifend: EOL-Software-Name; EK-007 Referenzfall fuer Validierung

### 2026-06-07 - Einkauf (EK-004 Anfragen erstellen und versenden)
- EK-004 vertieft und von `kandidat` auf `beschrieben` gesetzt.
- Neue Erkenntnisse:
  - Vorprozess EK-003 definiert die voraussichtlichen Einkaufsmengen.
  - In EK-004 werden anzufragende Teile ueber einen Haken im Feld "Anfragen" markiert.
  - Teile mit noch offener Rahmenbestellung werden nicht angefragt.
  - Die Anfrage-Routine erzeugt fuer alle moeglichen Lieferantenteile eine Anfrage.
  - Teile verweisen normalerweise auf ein Herstellerteil.
  - Wenn kein eindeutiger Herstellerteilbezug vorhanden ist, werden in der Anfrage alle Herstelleroptionen angezeigt.
- Offene Punkte zu EK-004:
  - genauer Inhalt der Anfrage-Mail
  - Frist oder Erinnerung bei ausbleibenden Angeboten
  - Angebotserfassung: manuell oder automatischer Import
  - technische Erkennung offener Rahmenbestellungen
- Naechste beste Frage: Wie werden eingegangene Angebote aus EK-004 erfasst - manuell eingetragen oder automatisch eingelesen?

### 2026-06-07 - Einkauf (EK-015 Angebotspreise erfassen)
- EK-015 vertieft.
- Neue Erkenntnisse:
  - EK-004 erzeugt Excel-Anfragen.
  - Die Excel-Dateien sind schreibgeschuetzt und erlauben nur bestimmte Spalten zu bearbeiten, z. B. VPE, MOQ und Preis.
  - Ausgefuellte Dateien werden an einen E-Mail-Ordner gesendet oder dorthin weitergeleitet.
  - Die Dateien werden in einen speziellen Importordner geschrieben.
  - Vor dem Import wird in der Angebots-Mail kurz geprueft, ob Sonderregeln gelten.
  - Wenn keine Sonderregeln gelten, werden die Dateien automatisch importiert und in die Preisdatenbank geschrieben.
  - Schriftliche Angebote ohne ausgefuellte Excel-Datei werden haendisch in die Preisdatenbank eingetragen.
- Zusaetzliche Erkenntnis:
  - Alles Ungewoehnliche mit Zusatzbedingungen wird von der Person, die Angebote bearbeitet, an den verantwortlichen Einkaeufer weitergeleitet.
  - Die Preisdatenbank wird trotzdem gepflegt.
  - Nach dem Import wird die Anfrage als bearbeitet markiert.
  - Bei manueller Angebotserfassung markiert die erfassende Person die Anfrage als bearbeitet, wenn nicht mit weiteren Angeboten gerechnet wird.
  - Bei technischen Importproblemen werden zuerst die technischen Probleme geloest.
  - Danach wird der Import aller Dateien fortgesetzt, die noch nicht importiert sind.
  - Erfolgreich importierte Dateien werden in einen Archivordner geschrieben.
  - Wenn der Einkaeufer bzw. die Angebotsbearbeitung bei Importproblemen nicht weiterkommt, behebt entweder der Einkaufsleiter oder der ERP-Verantwortliche das Problem.
  - Nach dem Import erfolgt keine Plausibilisierung von Preisen, MOQ, VPE oder Lieferzeiten.
  - Weiterleitung ungewoehnlicher Zusatzbedingungen an den verantwortlichen Einkaeufer erfolgt per Mail.
- Offene Punkte zu EK-015:
  - Welche Kriterien grenzen "ungewoehnlich" genau ab?
  - Gibt es eine spaetere Pruefung in EK-005 oder EK-006?
- Naechste beste Frage: Wie laeuft eine Nachverhandlung bei deutlich zu teurem Preis konkret ab?

### 2026-06-07 - Einkauf (EK-005 Angebote auswerten und Lieferant auswaehlen)
- EK-005 von `kandidat` auf `beschrieben` gesetzt.
- Neue Erkenntnisse:
  - Nach dem Import gibt es keine systematische Plausibilisierung in EK-015.
  - Wenn ein Preis fehlerhaft zum Nachteil des Lieferanten ist, meldet sich vermutlich der Lieferant.
  - Wenn ein Preis fehlerhaft zum Nachteil von Boening ist, wird der Fehler moeglicherweise nicht erkannt.
  - Deutlich teurere Preise fallen in der Angebotsauswertung auf.
  - Bei deutlich teuren Preisen wird ggf. nachverhandelt.
  - Nachverhandlung erfolgt entweder schriftlich oder muendlich.
  - Das Ergebnis der Nachverhandlung wird in die Preisdatenbank eingetragen.
  - Muendliche Nachverhandlungen werden nicht separat dokumentiert.
  - Offene Anfragen werden durch nochmaliges Versenden der Anfrage angemahnt.
  - Das erneute Versenden offener Anfragen funktioniert in der Praxis gut.
  - Abweichungen vom Systemvorschlag werden nicht dokumentiert.
  - Bei Splittentscheidung werden zwei Bestellungen durchgefuehrt.
  - Die Person, die nachverhandelt, also der Einkaeufer, traegt das Ergebnis in die Preisdatenbank ein.
- Offene Punkte zu EK-005:
  - Konkretes Beispiel fuer Validierung noch offen.
- Naechste beste Frage: Wie ist die Rahmenbestellung in Navision abgebildet?

### 2026-06-07 - Einkauf (EK-017 Rahmenbestellung)
- EK-017 Navision-Abbildung vertieft.
- Neue Erkenntnisse:
  - Normale Bestellungen werden mit der Rahmenbestellung verbunden.
  - In der Rahmenbestellung werden die zugeordneten Bestellungen zugeordnet / sichtbar.
  - Im Bestellvorschlag sieht man die noch nicht bestellte Rahmenmenge.
  - Der Einkaeufer loest die Bestellung aus.
  - In der Einkaufszeile wird mit der Rahmenbestellposition verbunden.
  - Auf der Artikelkarte sieht man die Restmenge als Flowfield.
  - Rahmenbestellungen koennen aufgerufen werden.
  - Detailregeln zu Abnahmegarantie / Freigabe weiterer Rahmenmengen gehoeren spaeter in die Regeldatenbank, nicht in die Prozessbeschreibung.
  - Es gibt viele Rahmenbestellungen.
  - Stornierungsoption wird wenn moeglich vereinbart, besonders bei mechanischen Teilen, aber wenn moeglich auch bei anderen Teilen.
  - Bei Nutzung der Stornierungsoption wird der Lieferant ueber die Stornierung informiert.
  - Ggf. werden vereinbarte Regeln angewendet; Detailregeln gehoeren spaeter in die Regeldatenbank.
  - Die Rahmenbestellung wird reduziert.
  - Der Einkaeufer reduziert die Rahmenbestellung in Navision.
- Offene Punkte zu EK-017:
  - Konkretes Beispiel fuer Validierung noch offen.
- Naechste beste Frage: Wie werden Abweichungen in einer Auftragsbestaetigung behandelt?

### 2026-06-07 - Einkauf (EK-008 Auftragsbestaetigung pflegen)
- EK-008 vertieft.
- Neue Erkenntnisse:
  - Bei Abweichungen in der Auftragsbestaetigung wird der Einkaeufer informiert.
  - Der Einkaeufer entscheidet ueber die weitere Behandlung.
  - Detailregeln zur Akzeptanz / Ablehnung von Preis-, Mengen- oder Terminabweichungen gehoeren spaeter in die Regeldatenbank.
- Offene Punkte zu EK-008:
  - Welche Entscheidungsoptionen hat der Einkaeufer?
  - Was passiert nach der Entscheidung?
- Naechste beste Frage: Welche Entscheidungsoptionen hat der Einkaeufer bei AB-Abweichung?

## Pause 2026-06-07
- Pausenpunkt: EK-008 Auftragsbestaetigung pflegen / AB-Abweichung.
- Letzte Erkenntnis: Bei Abweichungen in der Auftragsbestaetigung wird der Einkaeufer informiert und entscheidet.
- Abgrenzung: Detailregeln zur Akzeptanz / Ablehnung von Preis-, Mengen- oder Terminabweichungen gehoeren spaeter in die Regeldatenbank, nicht in die Prozessbeschreibung.
- Naechste beste Frage beim Fortsetzen: Welche Entscheidungsoptionen hat der Einkaeufer bei AB-Abweichung?
- Zwischenstand: Einkauf 72 %, Lager 0 %, Gesamt 36 %.

### 2026-06-08 - Einkauf (EK-008 AB-Abweichung)
- EK-008 fortgesetzt.
- Neue Erkenntnis:
  - Der Einkaeufer ist bei AB-Abweichungen vollkommen frei und entscheidet.
  - Detailregeln zur Bewertung der Abweichung werden nicht im Prozess dokumentiert.
  - Der Einkaeufer entscheidet, ob storniert wird oder die Bestellung angepasst wird.
  - Der Einkaeufer entscheidet auch, ob mit dem Lieferanten geredet / geklaert wird.
  - Der verantwortliche Einkaeufer fuehrt Storno oder Bestellanpassung in Navision aus.
  - Der verantwortliche Einkaeufer klaert bei Bedarf mit dem Lieferanten.
  - Es gibt keine separate Dokumentation der Entscheidung ausser der Aenderung der Bestellung / Stornierung.
- Offene Punkte zu EK-008:
  - Konkretes Beispiel fuer Validierung noch offen.
- Naechste beste Frage: Wer ist fuer Angebots-Anmahnungen zustaendig: Einkaeufer oder Kollegin 3?

### 2026-06-08 - Einkauf (EK-011 Angebots-Anmahnungen)
- EK-011 vertieft.
- Neue Erkenntnis:
  - Angebots-Anmahnungen macht standardmaessig Kollegin 3.
  - Wenn es eilig ist, ggf. der Einkaeufer.
  - Eilig ist es, wenn Material dringend fuer einen Fertigungsauftrag benoetigt wird.
  - Wenn ein Lieferant dauerhaft nicht reagiert, wird woanders gekauft.
  - Ein Lieferant wird dauerhaft weiter angefragt, ausser er will keine Anfragen mehr.
  - Detailregeln zur Bewertung von Eile / Kritikalitaet gehoeren spaeter in die Regeldatenbank.
- Offene Punkte zu EK-011:
  - Konkretes Beispiel fuer Validierung noch offen.
- Naechste beste Frage: Gibt es ein Monitoring fuer erwartete Gutschriften aus Reklamationen?

### 2026-06-08 - Einkauf (EK-016 Reklamation bearbeiten)
- EK-016 vertieft.
- Neue Erkenntnis:
  - Gutschriften werden ueber den offenen Reklamationsstatus nachgehalten.
  - Eine Reklamation wird erst nach Abschluss beendet.
  - Eine Reklamation beginnt mit der Maengelmeldung aus Produktion oder Wareneingangspruefung.
  - Die Maengelmeldung geht an den Lieferanten mit Bitte um RMA-Nummer fuer die Ruecksendung.
  - Bei Ruecksendung kann der Lieferant die Teile nachbessern, die Reklamation ablehnen oder eine Gutschrift geben.
  - Bei Nachbesserung bzw. erwarteter Nachbesserung wird eine Bestellung fuer die Ersatzlieferung angelegt.
  - Bei Gutschrift wird eine Gutschrift mit Betrag in der Reklamation gebucht.
  - Bei Ablehnung wird die Reklamation mit Betrag 0 gebucht.
  - Technik und GL entscheiden gemeinsam, ob eine Ablehnung akzeptiert wird.
  - Bei Nachbesserung / Ersatzlieferung wird erst nach Lieferung geschlossen.
  - Grund: Dann werden Bestellung und Gutschrift gebucht; nur so geht der Artikel mit richtigem Wert ein.
  - Die Gutschrift wird mit der Eingangsrechnung verrechnet.
  - Transportschaeden laufen ueber denselben Reklamationsprozess.
  - Im besten Fall wird bei sichtbarem Transportschaden die Annahme verweigert.
  - Der Einkaeufer prueft, ob die Gutschrift korrekt ist: Betrag, Artikel und Bezug zur Reklamation.
- Offene Punkte zu EK-016:
  - Konkreter Referenzfall fuer Validierung noch offen.
- Naechste beste Frage: Was passiert nach der Entwicklungspruefung bei Brokerware?

### 2026-06-08 - Einkauf (EK-033 Broker-Beschaffung)
- EK-033 Folgepfad nach Entwicklungspruefung geklaert.
- Neue Erkenntnis:
  - Nach der Pruefung der Brokerware wird die Ware eingelagert oder reklamiert.
  - Reklamation laeuft ueber EK-016.
- Offene Punkte zu EK-033:
  - Wie ist der Broker in Navision gelistet?
  - Gibt es eine Definition, ab welchem Datecode Ware als sehr alt gilt?
- Naechste beste Frage: Wie heisst die EOL-Software und wie ist sie organisatorisch eingebunden?

### 2026-06-08 - Einkauf (EK-019 EOL/LTB-Erkennung)
- EK-019 EOL-Software organisatorisch geklaert.
- Neue Erkenntnis:
  - Name der EOL-Software ist nicht bekannt.
  - Der fuer die Anlage neuer Artikel zustaendige Mitarbeiter bedient diese Software.
  - Fuer Herstellerartikel werden LTB-Datum und Datum der letzten moeglichen Lieferung eingetragen.
  - Einkauf ruft regelmaessig mindestens monatlich neu hinzugekommene EOL-Teile auf.
  - Diese Teile werden der Entwicklung zur Entscheidung ueber LTB-Menge oder Redesign gegeben.
  - LTB-Menge oder Redesign wird von der GL genehmigt.
  - Einkauf bestellt anschliessend.
  - Kommunikation / Genehmigung erfolgt in der Regel per Mail.
  - Bei sehr kurzfristigem EOL-Datum eskaliert der Mitarbeiter, der das EOL-Datum eintraegt, sofort.
  - Dann wird sehr kurzfristig entschieden.
  - Neben der EOL-Software erhaelt diese Person alle PCN, die von Lieferanten an den Einkauf gesendet werden.
- Offene Punkte zu EK-019:
  - Name der EOL-Software bleibt unbekannt.
- Naechste beste Frage: Gibt es einen konkreten Referenzfall fuer EK-007 zur Validierung?

### 2026-06-08 - Einkauf (EK-007 Sonderbestellung / CWA)
- EK-007 CWA-Genehmigungsweg vertieft.
- Neue Erkenntnis:
  - Die Person, die einen Bedarf hat, beantragt die Bestellung beim Abteilungsleiter.
  - Der Abteilungsleiter kann bis 500 EUR freigeben.
  - Ueber 500 EUR geht die Bestellung nach der Genehmigung nicht direkt zu Kollegin 3 im Einkauf, sondern vorher zur GL.
  - Die GL muss die Bestellung freigeben.
  - Erst danach geht der Vorgang an Kollegin 3 im Einkauf.
  - Die zu bestellenden Teile gehen detailliert per CWA an den Einkauf.
  - Die Daten werden in Navision uebertragen.
  - Die Bestellung wird zum Lieferanten gesendet.
  - Sonderbestellungen haben eine eigene Nummernserie.
  - Auftragsbestaetigung und Liefertermin werden bei Sonderbestellungen genauso nachverfolgt wie bei normalen Bestellungen.
- Offene Punkte zu EK-007:
  - Konkreter Referenzfall fuer Validierung noch offen.
- Naechste beste Frage: Nach welchem Mechanismus werden Bedarfe aus dem Bestellvorschlag auf die Einkaeufer verteilt?

### 2026-06-08 - Einkauf (EK-002 Bedarfe verteilen)
- EK-002 Verteilungsmechanismus geklaert.
- Neue Erkenntnis:
  - Alle mechanischen Teile gehen an den zweiten Einkaeufer.
  - Alle elektronischen Teile gehen an den Einkaufsleiter.
  - Der Rest wird vom Einkaufsleiter gerecht verteilt.
  - Gerecht verteilt und nach Auslastung bedeutet in diesem Prozess dasselbe.
  - Wenn ein Einkaeufer krank oder abwesend ist, macht der andere die ganze Arbeit.
- Offene Punkte zu EK-002:
  - Konkreter Referenzfall fuer Validierung noch offen.
- Hinweis 2026-06-08: Die breite Frage nach weiteren periodischen Einkaufsprozessen soll spaeter erneut gestellt werden; Thomas moechte darueber nachdenken.
- Naechste beste Frage: Wie laufen Lieferantenbesuche konkret ab: regelmaessig, anlassbezogen, wer nimmt teil und was ist das Ergebnis?

### 2026-06-08 - Einkauf (EK-018 Lieferantenbesuche)
- EK-018 von `kandidat` auf `beschrieben` gesetzt.
- Neue Erkenntnis:
  - Lieferanten fragen regelmaessig nach Terminen.
  - Anschliessend besuchen sie den Einkauf.
  - Wenn es um technische Fragen geht, wird die Technik besucht.
  - Die Technik organisiert technische Lieferantentermine selbst.
  - Es gibt keine Dokumentation oder Nachbereitung im Einkauf.
  - Informationen werden im Gedaechtnis gespeichert und spaeter beruecksichtigt.
  - Beispiele: Marktentwicklung, Besonderheiten im Markt.
  - Besuche des Einkaufs bei Lieferanten vor Ort finden in der Regel nicht statt, nur sehr selten.
- Offene Punkte zu EK-018:
  - Konkreter Referenzfall fuer Validierung noch offen.
- Hinweis 2026-06-08: Die Frage zur Lieferantenbewertung wurde auf Wunsch von Thomas zurueckgestellt und soll spaeter erneut gestellt werden.
- Naechste beste Frage: Wann wird ein Sicherheitsbestand in Navision eingetragen oder geaendert?

### 2026-06-08 - Einkauf (EK-032 Sicherheitsbestand)
- EK-032 von `kandidat` auf `beschrieben` gesetzt.
- Neue Erkenntnis:
  - Sicherheitsbestaende werden insbesondere bei sehr langen Lieferzeiten definiert.
  - Sicherheitsbestaende werden insbesondere bei Teilen definiert, die keine Alternativen haben.
  - Die Hoehe des Sicherheitsbestands haengt von Lieferzeit, Verbrauch und Reichweite ab.
  - Einkaeufer und Einkaufsleiter entscheiden gemeinsam ueber die konkrete Hoehe.
  - Alle Teile mit Sicherheitsbestand werden halbjaehrlich ueberprueft.
  - Dafuer werden Artikel auf Sicherheitsbestand <> 0 gefiltert und geprueft.
  - Auch der Vertrieb traegt gelegentlich fuer Handelsware Sicherheitsbestaende ein.
  - Der Einkauf bekommt von vertriebsseitig eingetragenen Sicherheitsbestaenden keine aktive Information.
  - Diese vertriebsseitigen Sicherheitsbestaende sind in der halbjaehrlichen Pruefung sichtbar, weil nach Sicherheitsbestand <> 0 gefiltert wird.
  - Lieferzeiten werden durch Anfragen ermittelt und stehen in Lieferanten-Preiszeilen.
  - Es gibt mehrere Lieferanten und oft mehrere Hersteller, dadurch gibt es mehrere Lieferzeiten.
  - Die Beschaffungsart wird von der Person gepflegt, die den Artikel anlegt, nicht vom Einkauf.
- Offene Punkte zu EK-032:
  - Konkreter Referenzfall fuer Validierung noch offen.
- Naechste beste Frage: Zweite Challenge-Runde: Gibt es Prozesse, die nur monatlich oder jaehrlich laufen?

### 2026-06-08 - Einkauf (Challenge-Runde Periodik)
- Zweite Challenge-Runde zu monatlichen, halbjaehrlichen und jaehrlichen Einkaufsprozessen durchgefuehrt.
- Ergebnis: Thomas faellt im Moment kein weiterer Prozess ein.
- Bewertung: Saettigungshinweis, aber noch kein harter Abschluss; im Abschlusscheck erneut pruefen.
- Zwischenstand: Einkauf 74 %, Lager 0 %, Gesamt 37 %.
- Naechste beste Frage: Wie laeuft die Lieferantenbewertung ab: wann, wer macht sie, welche Kriterien werden bewertet und was passiert mit dem Ergebnis?
### 2026-06-08 - Einkauf (EK-020 zurueckgestellt)
- Lieferantenbewertung wurde erneut zurueckgestellt: nicht jetzt.
- EK-020 bleibt Kandidat und soll spaeter wieder aufgenommen werden.
- Naechste beste Frage: Gibt es im Einkauf noch offene Prozesse zu Stammdatenqualitaet oder Konditionen?
### 2026-06-08 - Einkauf (EK-022 Stammdaten / Konditionen)
- Neue Erkenntnis:
  - Lieferantenstamm- und Konditionsdaten werden teilweise von der FIBU und teilweise vom Einkauf gepflegt.
- Offener Punkt:
  - Welche Felder pflegt FIBU und welche Felder pflegt Einkauf?
- Naechste beste Frage: Welche Lieferanten- oder Konditionsfelder pflegt die FIBU und welche pflegt der Einkauf?
### 2026-06-08 - Dokumentationsregel Regeln / Masken
- Projektregel geschaerft:
  - Fachliche Regeln werden spaeter separat dokumentiert.
  - Diese Regeldokumentation ist ebenfalls keine Masken- oder Klickanleitung.
  - Masken-/Feldebene nur erfassen, wenn ein Feld oder eine Routine fachlich bzw. ERP-kritisch ist.

### 2026-06-09 - Einkauf (EK-022 Lieferantenstamm / FIBU-Abgrenzung)
- Neue Erkenntnis:
  - Die FIBU pflegt die offensichtlichen Informationen im Lieferantenstamm.
  - Der Einkauf ist aber verantwortlich.
  - Damit ist FIBU als ausfuehrende Pflege-/Unterstuetzungsrolle zu verstehen, nicht als fachlicher Owner.
- EK-022 aktualisiert:
  - Owner auf Einkauf gesetzt.
  - FIBU als ausfuehrende Rolle fuer offensichtliche Lieferanteninformationen dokumentiert.
  - Offene Frage umformuliert: Welche Daten werden einkaufs- oder ERP-kritisch, wenn sie falsch gepflegt sind?
- Zwischenstand bleibt: Einkauf 74 %, Lager 0 %, Gesamt 37 %.
- Naechste beste Frage: Welche Lieferanten-/Konditionsdaten werden kritisch, wenn sie falsch gepflegt sind?

### 2026-06-09 - Einkauf (EK-022 ERP-kritische Lieferanten-/Konditionsdaten)
- Neue Erkenntnis:
  - Zahlungsbedingungen, Waehrung, Incoterms, Lieferantensperre, Bestell-Mailadresse, Mindestbestellwert und Frachtkosten koennen kritisch sein, wenn sie falsch gepflegt sind.
  - Diese Felder werden als ERP-kritische Datenklasse dokumentiert; Detailregeln gehoeren spaeter in die Regeldokumentation.
- EK-022 aktualisiert:
  - ERP-kritische Datenfelder ergaenzt.
  - Vollstaendigkeit von 72 % auf 78 % erhoeht.
  - Offene Frage umformuliert auf Kontroll-/Rueckmeldelogik bei falschen Daten.
- Zwischenstand bleibt: Einkauf 74 %, Lager 0 %, Gesamt 37 %.
- Naechste beste Frage: Gibt es eine Kontrolle oder Rueckmeldung, wenn kritische Lieferanten-/Konditionsdaten falsch gepflegt sind?

### 2026-06-09 - Einkauf (EK-022/EK-006 reaktive Konditionsdaten-Kontrolle)
- Neue Erkenntnis:
  - Wenn im Tagesgeschaeft auffaellt, dass ein Lieferant z. B. einen Mindestbestellwert hat, wird dieser im Lieferantenstamm eingetragen.
  - Der Mindestbestellwert ist danach direkt auf der Bestellung sichtbar.
  - Die Kontrolle kritischer Lieferanten-/Konditionsdaten erfolgt damit mindestens reaktiv ueber Bestellprozess bzw. Lieferantenrueckmeldung.
- EK-022 aktualisiert:
  - Reaktive Kontrolllogik dokumentiert.
  - Vollstaendigkeit von 78 % auf 82 % erhoeht.
  - Neue offene Frage: Gibt es zusaetzlich eine periodische Pruefung?
- EK-006 aktualisiert:
  - Mindestbestellwert als relevante Lieferanten-/Konditionsstammdatenwirkung aufgenommen.
  - Schnittstelle zu EK-022 bei fehlenden Konditionsdaten ergaenzt.
- Zwischenstand bleibt: Einkauf 74 %, Lager 0 %, Gesamt 37 %.
- Naechste beste Frage: Gibt es zusaetzlich zur reaktiven Korrektur eine periodische Pruefung kritischer Lieferanten-/Konditionsdaten?

### 2026-06-09 - Einkauf (EK-022/EK-006 laufende Konditionskontrolle bei Bestellung)
- Neue Erkenntnis:
  - Bei Anlage von Bestellungen beobachtet der Einkauf laufend Zahlungsbedingungen, Lieferbedingungen und Frachtkosten.
  - Bei Bedarf wird darueber mit dem Lieferanten verhandelt.
  - Damit ist neben der reaktiven Korrektur auch eine laufende operative Kontrolle im Bestellprozess bestaetigt.
- EK-022 aktualisiert:
  - Kontrolllogik von rein reaktiv auf laufende Beobachtung bei Bestellanlage erweitert.
  - Nachverhandlung von Zahlungsbedingungen, Lieferbedingungen und Frachtkosten dokumentiert.
  - Vollstaendigkeit von 82 % auf 85 % erhoeht.
- EK-006 aktualisiert:
  - Zahlungsbedingungen, Lieferbedingungen und Frachtkosten als relevante kritische Konditionsdaten bei Bestellanlage ergaenzt.
- Zwischenstand bleibt: Einkauf 74 %, Lager 0 %, Gesamt 37 %.
- Naechste beste Frage: Gibt es zusaetzlich zur laufenden Kontrolle bei Bestellanlage eine periodische Pruefung kritischer Lieferanten-/Konditionsdaten?

### 2026-06-09 - Einkauf (EK-020/EK-022 Top-10-Lieferanten beobachten)
- Neue Erkenntnis:
  - Die 10 groessten Lieferanten werden staendig beobachtet.
  - Das ist eine fokussierte laufende Kontrolle/Steuerung der wichtigsten Lieferanten, nicht automatisch eine bestaetigte periodische Pruefung aller Lieferanten.
- EK-022 aktualisiert:
  - Fokusregel ergaenzt: Top-10-Lieferanten werden staendig beobachtet.
  - Vollstaendigkeit von 85 % auf 88 % erhoeht.
- EK-020 aktualisiert:
  - Laufende Beobachtung der 10 groessten Lieferanten als operative Lieferantensteuerung dokumentiert.
  - Vollstaendigkeit von 40 % auf 48 % erhoeht; Status bleibt kandidat, weil Kriterien, Dokumentation und Konsequenzen noch offen sind.
- Zwischenstand bleibt: Einkauf 74 %, Lager 0 %, Gesamt 37 %.
- Naechste beste Frage: Wie werden die 10 groessten Lieferanten bestimmt und wird die laufende Beobachtung dokumentiert?

### 2026-06-09 - Einkauf (EK-020 Top-10 ueber Lieferantenuebersicht)
- Neue Erkenntnis:
  - Es gibt eine Lieferantenuebersicht, in der die Umsaetze des Jahres sichtbar sind.
  - Darueber koennen die 10 groessten Lieferanten bestimmt werden.
- EK-020 aktualisiert:
  - Lieferantenuebersicht mit Jahresumsaetzen als Datenquelle ergaenzt.
  - Vollstaendigkeit von 48 % auf 55 % erhoeht.
  - Offene Frage zur Bestimmung der Top 10 teilweise geklaert.
- EK-022 aktualisiert:
  - Fokusregel Top-10-Lieferanten um Lieferantenuebersicht/Jahresumsatz ergaenzt.
- Glossar aktualisiert:
  - Begriff "Lieferantenuebersicht" neu aufgenommen.
- Zwischenstand bleibt: Einkauf 74 %, Lager 0 %, Gesamt 37 %.
- Naechste beste Frage: Wird die laufende Beobachtung der 10 groessten Lieferanten dokumentiert oder bleibt sie Arbeitswissen des Einkaufs?

### 2026-06-09 - Einkauf (EK-020 Lieferantenuebersicht jederzeit aufrufbar)
- Neue Erkenntnis:
  - Die Lieferantenuebersicht mit Jahresumsaetzen kann jederzeit aufgerufen werden.
  - Damit ist die Datenquelle fuer die Bestimmung/Beobachtung der Top-10-Lieferanten jederzeit verfuegbar.
  - Offen bleibt, ob konkrete Beobachtungen, Verhandlungen oder Massnahmen separat dokumentiert werden.
- EK-020 aktualisiert:
  - Lieferantenuebersicht als jederzeit aufrufbar dokumentiert.
  - Vollstaendigkeit von 55 % auf 58 % erhoeht.
- EK-022, Einkaufsindex und Glossar aktualisiert.
- Zwischenstand bleibt: Einkauf 74 %, Lager 0 %, Gesamt 37 %.
- Naechste beste Frage: Werden konkrete Beobachtungen, Verhandlungen oder Massnahmen zu Top-10-Lieferanten separat dokumentiert oder bleiben sie Arbeitswissen des Einkaufs?

### 2026-06-09 - Einkauf (EK-020 Top-10-Beobachtung ohne separate Dokumentation)
- Neue Erkenntnis:
  - Konkrete Beobachtungen, Verhandlungen oder Massnahmen zu Top-10-Lieferanten werden nicht separat dokumentiert.
  - Die jederzeit aufrufbare Lieferantenuebersicht bleibt die Datenbasis; operative Einschaetzungen bleiben Arbeitswissen bzw. werden nur indirekt in Bestellungen, Konditionen oder Stammdaten sichtbar.
- EK-020 aktualisiert:
  - Dokumentationsfrage geklaert.
  - Vollstaendigkeit von 58 % auf 62 % erhoeht.
- EK-022 und Einkaufsindex aktualisiert.
- Zwischenstand bleibt: Einkauf 74 %, Lager 0 %, Gesamt 37 %.
- Naechste beste Frage: Welche Konsequenzen folgen aus Auffaelligkeiten bei den Top-10-Lieferanten?

### 2026-06-09 - Einkauf (EK-020 sinkendes Einkaufsvolumen)
- Neue Erkenntnis:
  - Wenn das Einkaufsvolumen bei einem Lieferanten sinkt, werden Gespraeche mit dem Lieferanten gefuehrt.
  - Das ist eine konkrete Konsequenz aus der Lieferanten-/Top-10-Beobachtung.
- EK-020 aktualisiert:
  - Konsequenz sinkendes Einkaufsvolumen -> Lieferantengespraeche ergaenzt.
  - Vollstaendigkeit von 62 % auf 66 % erhoeht.
- EK-018 aktualisiert:
  - Sinkendes Einkaufsvolumen als anlassbezogener Trigger fuer Lieferantengespraeche ergaenzt.
- Einkaufsindex aktualisiert.
- Zwischenstand bleibt: Einkauf 74 %, Lager 0 %, Gesamt 37 %.
- Naechste beste Frage: Wer fuehrt Gespraeche bei sinkendem Einkaufsvolumen, und welches Ziel haben sie?

### 2026-06-09 - Einkauf (EK-020 Gespraechsrolle bei sinkendem Einkaufsvolumen)
- Neue Erkenntnis:
  - Gespraeche mit Lieferanten bei sinkendem Einkaufsvolumen werden von den Einkaeufern gefuehrt.
- EK-020 aktualisiert:
  - Rolle fuer diese Gespraeche geklaert.
  - Vollstaendigkeit von 66 % auf 68 % erhoeht.
- EK-018 und Einkaufsindex aktualisiert.
- Zwischenstand bleibt: Einkauf 74 %, Lager 0 %, Gesamt 37 %.
- Naechste beste Frage: Welches Ziel haben Gespraeche bei sinkendem Einkaufsvolumen?

### 2026-06-09 - Einkauf (EK-020 Ziel Lieferantengespraeche bei sinkendem Einkaufsvolumen)
- Neue Erkenntnis:
  - Ziel der Gespraeche bei sinkendem Einkaufsvolumen ist Ursachenanalyse.
  - Wichtig ist ausserdem, die Motivation der Lieferanten staendig hochzuhalten.
- EK-020 aktualisiert:
  - Ziel der Gespraeche ergaenzt.
  - Vollstaendigkeit von 68 % auf 72 % erhoeht.
- EK-018 und Einkaufsindex aktualisiert.
- Zwischenstand bleibt: Einkauf 74 %, Lager 0 %, Gesamt 37 %.
- Naechste beste Frage: Welche Kriterien und Konsequenzen hat die jaehrliche Lieferantenbewertung in Excel?

### 2026-06-09 - Einkauf (EK-020 Lieferantenbewertung zurueckgestellt)
- Entscheidung:
  - Formale jaehrliche Lieferantenbewertung wird spaeter weiter vertieft.
  - EK-020 bleibt Kandidat.
  - Bereits geklaerte Top-10-Beobachtung bleibt dokumentiert.
- Einkaufsindex aktualisiert:
  - Lieferantenbewertung als spaeterer Punkt markiert.
  - Naechster Arbeitsfaden auf seltene Einkaufs-Sonderfaelle gesetzt.
- Zwischenstand bleibt: Einkauf 74 %, Lager 0 %, Gesamt 37 %.
- Naechste beste Frage: Welche seltenen Einkaufs-Sonderfaelle fehlen noch: Falschlieferung, Datenfehler, Lieferkrise oder Lieferantensperre?

### 2026-06-09 - Einkauf (EK-033 Broker-Beschaffung / Vertragsdistributoren)
- Neue Erkenntnis:
  - Elektronische Bauteile werden grundsaetzlich nur bei Vertragsdistributoren angefragt und eingekauft.
  - Bei hohen Lieferzeiten und Lieferproblemen werden auch Broker angefragt.
  - Bei Lieferung von Brokerteilen werden die Teile vor Einlagerung von der Entwicklung geprueft.
- EK-033 aktualisiert:
  - Vertragsdistributor als Standard fuer Anfrage und Einkauf geschaerft.
  - Brokeranfrage als Ausnahme bei hohen Lieferzeiten oder Lieferproblemen dokumentiert.
  - Vollstaendigkeit von 78 % auf 84 % erhoeht.
- EK-004 aktualisiert:
  - Elektronik-Anfrageregel Vertragsdistributor/Broker ergaenzt.
  - Vollstaendigkeit von 80 % auf 82 % erhoeht.
- EK-006 aktualisiert:
  - Elektronik-Bestellregel Vertragsdistributor/Broker ergaenzt.
  - Vollstaendigkeit von 73 % auf 75 % erhoeht.
- Lagerindex aktualisiert:
  - Wareneingang-Sonderpfad Brokerteile als offene Lagerluecke erfasst.
- Zwischenstand bleibt: Einkauf 74 %, Lager 0 %, Gesamt 37 %.
- Naechste beste Frage: Welche seltenen Einkaufs-Sonderfaelle fehlen noch: Falschlieferung, Datenfehler, Lieferkrise oder Lieferantensperre?

### 2026-06-09 - Einkauf (Lieferkrise als Brokerbeschaffung abgedeckt)
- Neue Erkenntnis:
  - Lieferkrisen gab es bereits in Form von Brokerbestellungen.
  - Damit ist Lieferkrise fuer die aktuelle Inventur als Sonderfall in EK-033 Broker-Beschaffung abgedeckt.
- Einkaufsindex aktualisiert:
  - Lieferkrise aus der offenen Sonderfallfrage herausgenommen.
  - Weiter offen zur Klaerung: Falschlieferung, Datenfehler, Lieferantensperre.
- Zwischenstand bleibt: Einkauf 74 %, Lager 0 %, Gesamt 37 %.
- Naechste beste Frage: Gibt es bei euch eigene Ablaeufe fuer Falschlieferung, Datenfehler oder Lieferantensperre?

### 2026-06-09 - Einkauf (Falschlieferung und Lieferantensperre)
- Neue Erkenntnisse:
  - Falschlieferungen laufen ganz normal ueber Reklamationen.
  - Auf der Kreditorenkarte gibt es ein Feld "Sperre".
  - Lieferantensperren passieren selten, wenn notwendig.
  - Gruende koennen Unzuverlaessigkeit, mehrfach schlechte Qualitaet oder Konflikte ohne Einigung sein.
  - Die Entscheidung erfolgt im Einzelfall durch Einkauf und/oder GL.
- EK-016 aktualisiert:
  - Falschlieferung als Variante im Reklamationsprozess dokumentiert.
- EK-022 aktualisiert:
  - Lieferantensperre ueber Feld "Sperre" auf der Kreditorenkarte dokumentiert.
  - Vollstaendigkeit von 88 % auf 92 % erhoeht.
- Glossar aktualisiert:
  - Kreditorenkarte aufgenommen.
- Einkaufsindex aktualisiert:
  - Falschlieferung und Lieferantensperre als geklaert markiert.
- Zwischenstand bleibt: Einkauf 74 %, Lager 0 %, Gesamt 37 %.
- Naechste beste Frage: Gibt es bei Datenfehlern einen eigenen Ablauf, oder werden sie direkt im jeweiligen Stammdatum bzw. Vorgang korrigiert?

### 2026-06-09 - Einkauf (Lieferantensperre als Folge schlechter Lieferantenbewertung)
- Neue Erkenntnis:
  - Eine Lieferantensperre ist letztlich auch eine moegliche Konsequenz einer schlechten Lieferantenbewertung.
- EK-020 aktualisiert:
  - Lieferantensperre als moegliche Konsequenz schlechter Lieferantenbewertung aufgenommen.
  - Vollstaendigkeit von 72 % auf 74 % erhoeht.
- EK-022 und Einkaufsindex aktualisiert:
  - Schlechte Lieferantenbewertung als weiterer Grund fuer Lieferantensperre ergaenzt.
- Zwischenstand bleibt: Einkauf 74 %, Lager 0 %, Gesamt 37 %.
- Naechste beste Frage: Gibt es bei Datenfehlern einen eigenen Ablauf, oder werden sie direkt im jeweiligen Stammdatum bzw. Vorgang korrigiert?

### 2026-06-09 - Einkauf (Datenfehler / Abweichung vom Soll)
- Neue Erkenntnis:
  - Es gibt einen allgemeinen Prozess "Abweichung vom Soll", der auch im Einkauf verwendet werden kann.
  - Ueberall dort, wo Dinge schief gehen, wird die Ursache ermittelt.
  - Prozesse werden so geaendert, dass die Probleme nicht erneut auftreten.
  - Dieser Prozess ist nicht einkaufsspezifisch.
- Bewertung fuer die Inventur:
  - Datenfehler sind kein eigener spezifischer Einkaufsprozess.
  - Einzelne Datenfehler werden im jeweiligen Stammdatum oder Vorgang korrigiert.
  - Systematische oder wiederkehrende Ursachen koennen ueber "Abweichung vom Soll" behandelt werden.
- Einkaufsindex aktualisiert:
  - Datenfehler als offene Einkaufs-Sonderfallluecke geschlossen, mit Verweis auf den uebergreifenden Prozess.
- Glossar aktualisiert:
  - Begriff "Abweichung vom Soll" aufgenommen.
- Zwischenstand bleibt: Einkauf 74 %, Lager 0 %, Gesamt 37 %.
- Naechste beste Frage: Gibt es noch weitere seltene oder implizite Einkaufs-Sonderfaelle ausserhalb der genannten Kategorien?

### 2026-06-09 - Einkauf (Sonderfall-Check Saettigung)
- Neue Erkenntnis:
  - Thomas fallen aktuell keine weiteren seltenen oder impliziten Einkaufs-Sonderfaelle ausserhalb der dokumentierten Kategorien ein.
- Bewertung:
  - Saettigungssignal fuer diesen Sonderfall-Check.
  - Kein harter Abschluss Einkauf, weil EK-020 Lieferantenbewertung zurueckgestellt bleibt und Abschlusscheck/Validierung noch ausstehen.
- Einkaufsindex aktualisiert:
  - Sonderfall-Check als Saettigungssignal dokumentiert.
  - Naechster Arbeitsfaden auf Lagerstart / Wareneingang gesetzt.
- Zwischenstand bleibt: Einkauf 74 %, Lager 0 %, Gesamt 37 %.
- Naechste beste Frage: Wie laeuft ein Wareneingang von Ankunft bis Buchung?

### 2026-06-09 - Einkauf (EK-001 Bestellvorschlag Datenquellen)
- Neue Erkenntnis:
  - Fuer den naechtlichen Bestellvorschlag sind Verkaufsauftraege, bestehende Bestellungen, Sicherheitsbestaende und Fertigungsauftraege entscheidend.
- EK-001 aktualisiert:
  - Status von kandidat auf beschrieben gesetzt.
  - Vollstaendigkeit von 50 % auf 72 % erhoeht.
  - Datei wegen alter Zeichencodierung sauber neu geschrieben.
- Einkaufsindex aktualisiert:
  - EK-001 als beschrieben markiert.
- Offene Punkte EK-001:
  - Was passiert, wenn der naechtliche Lauf fehlschlaegt?
  - Werden Projektbedarfe separat beruecksichtigt oder nur ueber Verkaufs-/Fertigungsauftraege sichtbar?
- Zwischenstand vorlaeufig: Einkauf 74 %, Lager 0 %, Gesamt 37 %.
- Naechste beste Frage: Was passiert, wenn der naechtliche Bestellvorschlagslauf fehlschlaegt?

### 2026-06-09 - Einkauf (EK-001 Planungslauf Fehlerfall und Monatsraster)
- Neue Erkenntnisse:
  - Falls der naechtliche Planungslauf scheitert, wird der ERP-Verantwortliche informiert.
  - Bedarfe werden im Monatsraster angegeben: Sofortbedarf / 0M, 1M, 2M, 3M, 4M, 5M, 6M und Allzeitbedarf.
  - Der Bedarf wird stueckgenau berechnet.
- EK-001 aktualisiert:
  - Fehlerfall naechtlicher Lauf dokumentiert.
  - Monatsraster und stueckgenaue Berechnung ergaenzt.
  - Vollstaendigkeit von 72 % auf 86 % erhoeht.
- Zwischenstand bleibt vorlaeufig: Einkauf 74 %, Lager 0 %, Gesamt 37 %.
- Naechste beste Frage: Werden Projektbedarfe separat oder ueber Verkaufs-/Fertigungsauftraege im Bestellvorschlag beruecksichtigt?

### 2026-06-09 - Einkauf (EK-034 Handelsware-Bevorratung)
- Neue Erkenntnisse:
  - Neben dem Planungslauf gibt es eine Bevorratung.
  - Die Bevorratung fuer Produktion wird mit Fertigungslosen durch die Produktion gesteuert und ist kein Einkaufsprozess.
  - Einkauf nutzt denselben Bericht, um die Bevorratung der Handelsware zu steuern.
- EK-034 neu angelegt:
  - Handelsware-Bevorratung steuern, Status kandidat.
  - Klare Abgrenzung zur Produktions-Bevorratung dokumentiert.
- EK-001 aktualisiert:
  - Abgrenzung Planungslauf / Bevorratung ergaenzt.
- Einkaufsindex aktualisiert:
  - Wegen Zeichencodierung sauber neu geschrieben.
  - EK-034 aufgenommen.
- Zwischenstand vorlaeufig: Einkauf 74 %, Lager 0 %, Gesamt 37 %.
- Naechste beste Frage: Wie heisst der Bericht, und wie entscheidet der Einkauf Menge/Zeitpunkt der Handelswaren-Bevorratung?

### 2026-06-09 - Einkauf (EK-030 naechtliche Reservierungslaeufe)
- Neue Erkenntnis:
  - Es gibt einen naechtlichen Reservierungslauf fuer die Produktion.
  - Es gibt einen naechtlichen Reservierungslauf fuer den Verkauf.
  - Diese Laeufe werden im Einkauf dokumentiert.
- EK-030 aktualisiert:
  - Datei wegen alter Zeichencodierung sauber neu geschrieben.
  - Naechtliche Reservierungslaeufe fuer Produktion und Verkauf dokumentiert.
  - Vollstaendigkeit von 70 % auf 80 % erhoeht.
- Einkaufsindex aktualisiert.
- Zwischenstand vorlaeufig: Einkauf 74 %, Lager 0 %, Gesamt 37 %.
- Naechste beste Frage: Wie sieht die Dokumentation der naechtlichen Reservierungslaeufe konkret aus?

### 2026-06-09 - Einkauf (EK-001/EK-030 Laufkontrolle Nachtlaeufe)
- Neue Erkenntnisse:
  - Beim Oeffnen des Bestellvorschlags gibt es eine Meldung, wann der Planungslauf zuletzt gelaufen ist.
  - Es gibt ein ERP-Fenster, das anzeigt, welche naechtlichen Laeufe erfolgreich durchgelaufen sind.
- EK-001 aktualisiert:
  - Meldung zum letzten Planungslauf und ERP-Fenster fuer erfolgreiche Nachtlaeufe dokumentiert.
  - Vollstaendigkeit von 86 % auf 88 % erhoeht.
- EK-030 aktualisiert:
  - Dokumentationsform der naechtlichen Reservierungslaeufe als ERP-Fenster fuer erfolgreiche Laeufe dokumentiert.
  - Vollstaendigkeit von 80 % auf 84 % erhoeht.
- Einkaufsindex aktualisiert:
  - Nachtlauf-/Laufkontrolle als offene Kontrolllogik aufgenommen.
- Zwischenstand bleibt: Einkauf 74 %, Lager 0 %, Gesamt 37 %.
- Naechste beste Frage: Wer prueft das ERP-Fenster aktiv, und was passiert, wenn ein Lauf fehlt oder fehlschlaegt?

### 2026-06-09 - Einkauf (EK-001/EK-030 aktive Pruefung Nachtlaeufe)
- Neue Erkenntnisse:
  - Einkaufsleiter und Leiter Projektierung pruefen das ERP-Fenster regelmaessig, mindestens woechentlich.
  - Der Bestellvorschlag wird taeglich geoeffnet.
  - Wenn der Planungslauf nicht gelaufen ist, wird das taeglich festgestellt und an den ERP-Verantwortlichen eskaliert.
- EK-001 aktualisiert:
  - Aktive Pruefverantwortung und Eskalation an ERP-Verantwortlichen dokumentiert.
  - Vollstaendigkeit von 88 % auf 91 % erhoeht.
- EK-030 aktualisiert:
  - Regelmaessige Pruefung des ERP-Fensters und Eskalation bei fehlenden/fehlerhaften Nachtlaeufen dokumentiert.
  - Vollstaendigkeit von 84 % auf 86 % erhoeht.
- Einkaufsindex aktualisiert.
- Zwischenstand bleibt: Einkauf 74 %, Lager 0 %, Gesamt 37 %.
- Naechste beste Frage: Wie heisst der Bericht fuer die Handelswaren-Bevorratung, und wie entscheidet der Einkauf Menge/Zeitpunkt?

### 2026-06-09 - Einkauf (EK-034 Prozessname Bevorratung)
- Neue Erkenntnis:
  - Der Prozess / Bericht heisst "Bevorratung Einkauf und Produktion".
- EK-034 aktualisiert:
  - Prozessname erfasst und in der Prozessdatei uebernommen.
  - Vollstaendigkeit von 35 % auf 45 % erhoeht.
  - Status bleibt kandidat, weil Berichtsinhalte sowie Entscheidung ueber Menge und Zeitpunkt noch offen sind.
- Einkaufsindex aktualisiert:
  - EK-034 mit echtem Prozessnamen aufgenommen und doppelte naechste Frage bereinigt.
- Zwischenstand bleibt: Einkauf 74 %, Lager 0 %, Gesamt 37 %.
- Naechste beste Frage: Welche Daten zeigt der Bericht "Bevorratung Einkauf und Produktion" fuer Handelsware, und wie entscheidet der Einkauf Menge/Zeitpunkt?

### 2026-06-10 - Einkauf (EK-034 Handelswaren-Bevorratung / Reservierungslogik)
- Neue Erkenntnisse:
  - Jedes bevorratete Teil hat eine Wiederbeschaffungszeit.
  - Bevorratungsmenge = 2 * Wiederbeschaffungszeit in Wochen / 52 * Jahresverkauf.
  - Die Bevorratungsmenge wird in einen fiktiven Verkaufsauftrag mit Liefertermin 2050 eingetragen.
  - Bestaende werden soweit moeglich zuerst fuer die Bereitstellungstermine der Verkaufsauftraege der naechsten 2 Monate reserviert.
  - Anschliessend freie Bestaende werden auf dem Bevorratungsauftrag reserviert.
  - Sobald mindestens 50 % der Bevorratungsmenge nicht reserviert werden koennen, wird eine Bestellung mit Liefertermin gemaess Wiederbeschaffungszeit angelegt.
- EK-034 aktualisiert:
  - Status von `kandidat` auf `beschrieben` gesetzt.
  - Vollstaendigkeit von 45 % auf 82 % erhoeht.
  - Rechenregel, Reservierungsprioritaet, Ausloeseschwelle und Folgeprozess dokumentiert.
- Glossar aktualisiert:
  - Wiederbeschaffungszeit, Bevorratungsmenge und Bevorratungsauftrag aufgenommen.
- Zwischenstand: Einkauf 75 %, Lager 0 %, Gesamt 38 %.
- Naechste beste Frage: Wird die 50-%-Unterdeckung automatisch erkannt oder manuell im Bericht geprueft?

### 2026-06-10 - Einkauf (EK-034 automatische Unterdeckungserkennung)
- Neue Erkenntnisse:
  - Die 50-%-Unterdeckung wird automatisch erkannt.
  - Die Hoehe der Wiederbeschaffungsmenge wird angezeigt.
- EK-034 aktualisiert:
  - Vollstaendigkeit von 82 % auf 88 % erhoeht.
  - Automatische Unterdeckungserkennung und Anzeige der Wiederbeschaffungsmenge dokumentiert.
- Glossar aktualisiert:
  - Wiederbeschaffungsmenge aufgenommen.
- Zwischenstand: Einkauf 75 %, Lager 0 %, Gesamt 38 %.
- Naechste beste Frage: Wer pflegt oder korrigiert Wiederbeschaffungszeit und Jahresverkauf, wenn die Daten nicht stimmen?

### 2026-06-10 - Einkauf (EK-034 Taktung und Datenpflege)
- Neue Erkenntnisse:
  - Einkauf ueberprueft alle paar Monate die Wiederbeschaffungszeit.
  - Die Bevorratungsmenge wird in einem naechtlichen Lauf mindestens woechentlich angepasst.
  - Wiederbeschaffungsmengen werden woechentlich ermittelt, angefragt und beschafft.
- EK-034 aktualisiert:
  - Vollstaendigkeit von 88 % auf 94 % erhoeht.
  - Taktung, Pflegeverantwortung fuer Wiederbeschaffungszeit und woechentliche Beschaffung dokumentiert.
- Glossar aktualisiert:
  - Wiederbeschaffungszeit um Prueftakt durch Einkauf ergaenzt.
- Zwischenstand: Einkauf 75 %, Lager 0 %, Gesamt 38 %.
- Naechste beste Frage: Wie wird der Jahresverkauf als Datenbasis geprueft oder korrigiert, wenn er nicht plausibel ist?

### 2026-06-10 - Einkauf (EK-034 Jahresverkauf aus ERP-Daten)
- Neue Erkenntnis:
  - Der Jahresverkauf ergibt sich vollautomatisch aus den ERP-Daten.
- EK-034 aktualisiert:
  - Vollstaendigkeit von 94 % auf 96 % erhoeht.
  - Automatische Jahresverkaufsermittlung als Input und ERP-kritische Logik dokumentiert.
- Glossar aktualisiert:
  - Jahresverkauf aufgenommen.
- Zwischenstand: Einkauf 75 %, Lager 0 %, Gesamt 38 %.
- Naechste beste Frage: Gibt es Klaerfaelle, wenn automatisch ermittelte ERP-Daten fuer den Jahresverkauf fachlich unplausibel wirken?

### 2026-06-10 - Einkauf (EK-034 keine Klaerfaelle Jahresverkauf)
- Neue Erkenntnis:
  - Es gibt keine eigenen Klaerfaelle, wenn automatisch ermittelte ERP-Daten fuer den Jahresverkauf fachlich unplausibel wirken.
- EK-034 aktualisiert:
  - Vollstaendigkeit von 96 % auf 98 % erhoeht.
  - Offene Frage zur Jahresverkaufs-Datenbasis geschlossen.
- Zwischenstand: Einkauf 75 %, Lager 0 %, Gesamt 38 %.
- Naechste beste Frage: Koennen wir einen konkreten Beispielartikel fuer EK-034 durchgehen, um den Prozess zu validieren?

### 2026-06-10 - Einkauf (EK-034 keine Beispielvalidierung)
- Entscheidung:
  - Es wird aktuell kein konkreter Beispielartikel fuer EK-034 durchgegangen.
- Bewertung:
  - EK-034 bleibt `beschrieben`, aber nicht `validiert`.
  - Die Validierung am Beispiel ist fuer spaetere Vertiefung/Validierung vorgemerkt, nicht als offene Inventurluecke fuer die Beschreibung.
- Zwischenstand: Einkauf 75 %, Lager 0 %, Gesamt 38 %.
- Naechste beste Frage: Gibt es bei fehlgeschlagenen Reservierungslaeufen eine manuelle Ersatzlogik oder wird auf Wiederanlauf durch den ERP-Verantwortlichen gewartet?

### 2026-06-10 - Einkauf (EK-030 keine Ersatzlogik Reservierungslauf)
- Neue Erkenntnis:
  - Eine manuelle Ersatzlogik bei fehlgeschlagenen Reservierungslaeufen ist nicht notwendig.
- EK-030 aktualisiert:
  - Vollstaendigkeit von 86 % auf 88 % erhoeht.
  - Offene Frage zur Ersatzlogik geschlossen.
- Zwischenstand: Einkauf 75 %, Lager 0 %, Gesamt 38 %.
- Naechste beste Frage: Gibt es Prioritaetsregeln zwischen Fertigungsauftraegen und Verkaufsauftraegen?

### 2026-06-10 - Einkauf (EK-030 Folgetagslauf bei Fehler)
- Neue Erkenntnis:
  - Bei fehlgeschlagenem Reservierungslauf wird auf den Reservierungslauf am Folgetag gewartet.
- EK-030 aktualisiert:
  - Fehlerfall praezisiert: keine manuelle Ersatzlogik, sondern Warten auf Folgetagslauf.
- Zwischenstand: Einkauf 75 %, Lager 0 %, Gesamt 38 %.
- Naechste beste Frage: Gibt es Prioritaetsregeln zwischen Fertigungsauftraegen und Verkaufsauftraegen?

### 2026-06-10 - Einkauf (EK-030 Priorisierung Reservierungen)
- Neue Erkenntnis:
  - Es gibt keine fachliche Prioritaetsregel zwischen konkurrierenden Bedarfen.
  - Wer zuerst kommt, gewinnt.
- EK-030 aktualisiert:
  - Vollstaendigkeit von 88 % auf 94 % erhoeht.
  - Priorisierungsfrage geschlossen.
- Zwischenstand: Einkauf 75 %, Lager 0 %, Gesamt 38 %.
- Naechste beste Frage: Sollen wir die Kandidaten EK-023 Teillieferung, EK-024 Storno und EK-025 Mengenerhoehung klaeren oder mit Lager starten?

### 2026-06-10 - Einkauf (Abschluss hat Prioritaet)
- Entscheidung:
  - Einkauf abschliessen hat Prioritaet vor Lagerstart.
- Bewertung:
  - Naechster Arbeitsfaden sind die offenen Einkaufskandidaten EK-023 Teillieferung, EK-024 Storno und EK-025 Mengenerhoehung.
  - Danach bleibt insbesondere EK-020 Lieferantenbewertung als bewusst zurueckgestellter Kandidat fuer den Einkaufsabschluss relevant.
- Zwischenstand: Einkauf 75 %, Lager 0 %, Gesamt 38 %.
- Naechste beste Frage: Bei EK-023 Teillieferung vorab abrufen: Wird die Bestellung in Navision in zwei Zeilen/Termine aufgeteilt oder nur beim Lieferanten abgestimmt und kommentiert?

### 2026-06-10 - Einkauf (EK-023 Teillieferung / Vorabmenge)
- Neue Erkenntnisse:
  - In der Regel wird bei Fehlteilen der Liefertermin insgesamt vorgezogen.
  - Wenn nur Teile geliefert werden koennen, wird die Bestellung gesplittet.
  - Oft werden bei Fehlteilen kleine Mengen separat vorab bestellt.
- EK-023 aktualisiert:
  - Datei wegen alter Zeichencodierung sauber neu geschrieben.
  - Status von `kandidat` auf `beschrieben` gesetzt.
  - Vollstaendigkeit von 35 % auf 76 % erhoeht.
  - Abgrenzung zu EK-021 Liefertermin vorziehen und EK-006 Bestellung erzeugen dokumentiert.
- Zwischenstand: Einkauf 76 %, Lager 0 %, Gesamt 38 %.
- Naechste beste Frage: Bei EK-024 Bestellposition stornieren: Wird die Bestellposition in Navision geloescht/storniert, und wer entscheidet im Normalfall ueber das Storno?

### 2026-06-10 - Einkauf (EK-024 Bestellposition stornieren)
- Neue Erkenntnisse:
  - Der Einkaeufer entscheidet im Normalfall, ob eine Bestellposition storniert wird.
  - Die Stornierung wird in Navision durchgefuehrt.
- EK-024 aktualisiert:
  - Datei wegen alter Zeichencodierung sauber neu geschrieben.
  - Status von `kandidat` auf `beschrieben` gesetzt.
  - Vollstaendigkeit von 30 % auf 72 % erhoeht.
  - Entscheidungsrolle und Systemabbildung dokumentiert.
- Zwischenstand: Einkauf 77 %, Lager 0 %, Gesamt 39 %.
- Naechste beste Frage: Bei EK-025 Bestellmenge erhoehen: Wann wird die bestehende Bestellung erhoeht und wann wird eine neue Bestellung angelegt?

### 2026-06-10 - Einkauf (EK-025 Bestellmenge erhoehen)
- Neue Erkenntnis:
  - In der Regel wird bei Mehrbedarf eine weitere Bestellung angelegt.
- EK-025 aktualisiert:
  - Datei wegen alter Zeichencodierung sauber neu geschrieben.
  - Status von `kandidat` auf `beschrieben` gesetzt.
  - Vollstaendigkeit von 30 % auf 68 % erhoeht.
  - Standardfall weitere Bestellung und Ausnahme echte Mengenerhoehung dokumentiert.
- Zwischenstand: Einkauf 78 %, Lager 0 %, Gesamt 39 %.
- Naechste beste Frage: Soll EK-020 Lieferantenbewertung jetzt noch fuer den Einkaufsabschluss beschrieben werden, oder bleibt sie bewusst als spaeterer Restpunkt markiert?

### 2026-06-10 - Einkauf (EK-020 heute ausgeklammert)
- Entscheidung:
  - Lieferantenbewertung (EK-020) wird heute nicht bearbeitet.
  - Der restliche Einkauf hat Prioritaet.
- Bewertung:
  - EK-020 bleibt bewusst als Kandidat / spaeterer Restpunkt bestehen.
  - Fuer den heutigen Abschlussfokus werden die uebrigen Einkaufsluecken geklaert.
- Zwischenstand: Einkauf 78 %, Lager 0 %, Gesamt 39 %.
- Naechste beste Frage: Werden Projektbedarfe im Bestellvorschlag separat beruecksichtigt oder nur ueber Verkaufsauftraege und Fertigungsauftraege sichtbar?

### 2026-06-10 - Einkauf (EK-001 Projektbedarfe)
- Neue Erkenntnis:
  - Projektbedarfe werden im Bestellvorschlag ueber Verkaufsauftraege, Fertigungsauftraege oder Sonderbestellungen sichtbar.
  - Es wurde keine separate Projektbedarfslogik im Bestellvorschlag dokumentiert.
- EK-001 aktualisiert:
  - Vollstaendigkeit von 91 % auf 94 % erhoeht.
  - Offene Frage zu Projektbedarfen geschlossen.
- Zwischenstand: Einkauf 79 %, Lager 0 %, Gesamt 40 %.
- Naechste beste Frage: Abschlusscheck Einkauf ohne EK-020: Gibt es noch einen nicht dokumentierten Einkaufsprozess aus periodischen, seltenen, Eskalations-, Kontroll-, Stammdaten- oder Analysefaellen?

### 2026-06-10 - Einkauf (Abschlusscheck ohne EK-020)
- Neue Erkenntnis:
  - Im Abschlusscheck ohne EK-020 wurden keine weiteren nicht dokumentierten Einkaufsprozesse aus periodischen, seltenen, Eskalations-, Kontroll-, Stammdaten- oder Analysefaellen genannt.
- Bewertung:
  - Das ist ein Saettigungssignal fuer den restlichen Einkauf.
  - Einkauf wird noch nicht als abgeschlossen gemeldet, weil EK-020 Lieferantenbewertung bewusst offen bleibt und spaeter beschrieben werden muss.
- Einkaufsindex aktualisiert:
  - Abschlusscheck-Ergebnis dokumentiert.
  - Naechster Arbeitsfaden auf EK-020 und finalen Abschlusscheck gesetzt.
- Zwischenstand: Einkauf 82 %, Lager 0 %, Gesamt 41 %.
- Naechste beste Frage spaeter: Wie laeuft die jaehrliche Lieferantenbewertung konkret ab?

### 2026-06-10 - Einkauf (CWA-Klaerung)
- Neue Erkenntnis:
  - CWA ist das Programm zur Dokumentation der Prozesse in BPMN.
  - In CWA werden tatsaechlich auch die Einkaufsworkflows fuer Sonderbestellungen abgewickelt.
- Aktualisiert:
  - EK-007 Sonderbestellung durchfuehren bereinigt: CWA als operativer Sonderbestellungsworkflow und BPMN-Dokumentation dokumentiert.
  - Einkaufsindex bereinigt: CWA als Prozessdokumentationswerkzeug und operativer Einkaufsworkflow fuer Sonderbestellungen markiert.
  - Glossar ergaenzt.
  - Statusdatei aktualisiert; CWA aus kritischen ungeklarten Begriffen entfernt und als geklaerter Begriff ergaenzt.
- Bewertung:
  - EK-007 bleibt beschrieben; die Vollstaendigkeit wurde wieder auf 92 % gesetzt, weil das operative System CWA geklaert ist.
- Zwischenstand: Einkauf 82 %, Lager 0 %, Gesamt 41 %.
- Naechste beste Frage: Gibt es einen konkreten Referenzfall fuer EK-007 zur Validierung?

### 2026-06-10 - Einkauf (EK-007 CWA-Beendigungsstatus)
- Neue Erkenntnis:
  - In CWA gibt es einen Status, der die Beendigung des Sonderbestellungsworkflows anzeigt.
- EK-007 aktualisiert:
  - Beendigungsstatus als Datenfeld, Kontrollregel und Output dokumentiert.
  - Offene Frage zum Kontrollmechanismus geschlossen.
  - Vollstaendigkeit von 92 % auf 96 % erhoeht.
- Zwischenstand: Einkauf 82 %, Lager 0 %, Gesamt 41 %.
- Naechste beste Frage: Gibt es einen konkreten Referenzfall fuer EK-007 zur Validierung?

### 2026-06-10 - Teiltransformation Prozessdefinition / Regeln / BPMN
- Entscheidung:
  - Thomas hat die Transformation ausdruecklich freigegeben.
  - Die Freigabe gilt als Teiltransformation, weil EK-020 Lieferantenbewertung
    offen bleibt und spaeter fachlich zu Ende gefuehrt wird.
- Durchgefuehrt:
  - Zielstruktur fuer Prozessdefinitionen, Regeldateien, Interviews und BPMN
    aus `Zusammenfassung_prozessdefinition_bpmn.zip` uebernommen.
  - `AGENTS.md` und `CLAUDE.md` um Teiltransformationsregel ergaenzt.
  - `prozessinventur/referenz/phasenmodell.md` und
    `prozessinventur/state/phase_status.json` aktualisiert.
  - Einkaufs-Prozessdefinitionsindex auf Stand 2026-06-10 nachgezogen.
  - Transformationsbericht angelegt:
    `reports/prozessdefinition_transformation_report.md`.
- Validierung:
  - `python scripts/validate_process_definition_phase.py --department einkauf`
    erfolgreich.
  - `python scripts/bpmn_from_process_md.py --self-test` erfolgreich.
- Bewertung:
  - Einkauf ist teilfreigegeben fuer die vorbereitende Prozessdefinitionsphase.
  - Einkauf ist nicht abgeschlossen und nicht 100 %.
  - Lager bleibt nicht transformiert.
- Zwischenstand: Einkauf 82 %, Lager 0 %, Gesamt 41 %.
- Naechste beste Frage: Soll die Prozessdefinition mit EK-001 Bestellvorschlag
  generieren beginnen oder zuerst EK-020 Lieferantenbewertung fachlich
  abgeschlossen werden?

### 2026-06-13 - Einkauf / Materialwirtschaft (EK-001 aufgespalten)
- Neue Erkenntnisse:
  - Der naechtliche Planungslauf gehoert fachlich zur Materialwirtschaft.
  - Einkauf und Materialwirtschaft gehoeren organisatorisch zusammen.
  - MW-001 Planungslauf durchfuehren erzeugt die Bedarfsergebnisse mit den Spalten 0M bis 6M und Allzeitbedarf.
  - EK-001 erzeugt aus dem Output von MW-001 den Bestellvorschlag.
  - In Navision koennen beliebig viele Bestellvorschlaege geoeffnet werden.
  - EK-001 zeigt nur Bedarfe an, deren Nummer noch in keinem anderen Bestellvorschlag enthalten ist.
- Aktualisiert:
  - MW-001 neu angelegt und als Materialwirtschaftsprozess im Einkaufsbereich dokumentiert.
  - EK-001 fachlich neu abgegrenzt: nicht mehr Planungslauf selbst, sondern Bestellvorschlag aus Planungslauf-Output erzeugen.
  - EK-002, Einkaufsindex und Glossar an die neue Abgrenzung angepasst.
- Bewertung:
  - Die Aufspaltung schafft eine klarere Prozessgrenze: MW-001 = Bedarfsermittlung / Planungslauf, EK-001 = Anzeige und Abgrenzung der Bedarfe im Bestellvorschlag.
  - Einkauf bleibt nicht abgeschlossen, weil EK-020 Lieferantenbewertung weiterhin offen ist und Lager noch nicht gestartet wurde.
- Zwischenstand: Einkauf 82 %, Lager 0 %, Gesamt 41 %.
- Naechste beste Frage: Was passiert, wenn ein Bedarf faelschlich in einem anderen Bestellvorschlag liegt oder dort geloescht wurde?

### 2026-06-13 - Materialwirtschaft (Reservierung aufgespalten)
- Neue Erkenntnisse:
  - Der bisherige EK-030 ist kein Einkaufsprozess, sondern ein manueller Materialwirtschaftsprozess.
  - Der manuelle Prozess wird als MW-002 Reservierungen manuell verwalten und anlegen gefuehrt.
  - Zusaetzlich muss es einen eigenen automatischen Nachtprozess geben, der Reservierungen fuer Produktion und Verkauf anlegt.
  - Dieser Nachtprozess wird als MW-003 Naechtliche Reservierungslaeufe durchfuehren dokumentiert.
- Aktualisiert:
  - EK-030-Datei in MW-002 umbenannt und inhaltlich auf manuelle Reservierungen/Korrekturen begrenzt.
  - MW-003 neu angelegt: getrennte naechtliche Reservierungslaeufe fuer Produktion und Verkauf, Laufkontrolle, Eskalation und Folgetagslauf bei Fehler.
  - Einkaufsindex und EK-034-Verweis aktualisiert.
- Bewertung:
  - Die Reservierungslogik ist jetzt sauber getrennt: MW-002 = manuell/anlassbezogen, MW-003 = automatisch/nachts.
  - Offene Vertiefung: genaue technische Quellen- und Reihenfolgelogik der beiden Nachtlaeufe.
- Zwischenstand: Einkauf 82 %, Lager 0 %, Gesamt 41 %.
- Naechste beste Frage: Welche genaue Reihenfolge und Quellenlogik nutzt der naechtliche Reservierungslauf fuer Produktion und fuer Verkauf?

### 2026-06-13 - Materialwirtschaft (MW-003 Input / Output)
- Neue Erkenntnisse:
  - Input des naechtlichen Reservierungslaufs sind die bereits angelegten Reservierungen.
  - Output des naechtlichen Reservierungslaufs ist eine neue Reservierungsliste.
- Aktualisiert:
  - MW-003 entsprechend korrigiert: nicht primaer offene Auftraege als Input, sondern bereits angelegte Reservierungen.
  - Einkaufsindex und Glossar angepasst.
- Bewertung:
  - MW-003 ist damit fachlich schaerfer abgegrenzt: bestehende Reservierungen rein, neue Reservierungsliste raus.
- Zwischenstand: Einkauf 82 %, Lager 0 %, Gesamt 41 %.
- Naechste beste Frage: Wie unterscheidet die neue Reservierungsliste fachlich zwischen Produktion und Verkauf?

### 2026-06-13 - Materialwirtschaft (MW-003 weitere Inputs)
- Neue Erkenntnis:
  - Input des naechtlichen Reservierungslaufs sind neben den bereits angelegten Reservierungen auch Verkaufsauftraege und Fertigungsauftraege.
- Aktualisiert:
  - MW-003, Einkaufsindex und Glossar entsprechend angepasst.
- Bewertung:
  - MW-003 hat damit drei zentrale Inputgruppen: bestehende Reservierungen, Verkaufsauftraege und Fertigungsauftraege.
- Zwischenstand: Einkauf 82 %, Lager 0 %, Gesamt 41 %.
- Naechste beste Frage: Wie verarbeitet MW-003 diese drei Inputs zur neuen Reservierungsliste?

### 2026-06-13 - Materialwirtschaft (MW-003 Bestellungen und Lagerbestaende)
- Neue Erkenntnis:
  - Input des naechtlichen Reservierungslaufs sind zusaetzlich auch Bestellungen und Lagerbestaende.
- Aktualisiert:
  - MW-003, Einkaufsindex und Glossar entsprechend angepasst.
- Bewertung:
  - MW-003 hat damit fuenf zentrale Inputgruppen: bestehende Reservierungen, Verkaufsauftraege, Fertigungsauftraege, Bestellungen und Lagerbestaende.
- Zwischenstand: Einkauf 82 %, Lager 0 %, Gesamt 41 %.
- Naechste beste Frage: Wie verarbeitet MW-003 diese fuenf Inputs zur neuen Reservierungsliste?

### 2026-06-13 - Materialwirtschaft (MW-003 Output aktualisiert)
- Neue Erkenntnis:
  - Output des naechtlichen Reservierungslaufs ist eine aktualisierte Reservierungsliste mit neuen und geaenderten Reservierungen.
- Aktualisiert:
  - MW-003, Einkaufsindex und Glossar entsprechend angepasst.
- Bewertung:
  - MW-003 erzeugt keine rein neue Liste, sondern aktualisiert die Reservierungsliste um neue und geaenderte Reservierungen.
- Zwischenstand: Einkauf 82 %, Lager 0 %, Gesamt 41 %.
- Naechste beste Frage: Nach welcher Logik entscheidet MW-003, ob eine Reservierung neu angelegt oder geaendert wird?

### 2026-06-13 - Materialwirtschaft (MW-003 Reservierungsregeln)
- Neue Erkenntnis:
  - Die tatsaechliche Reservierung im naechtlichen Reservierungslauf erfolgt anhand der Reservierungsregeln.
- Aktualisiert:
  - MW-003 um Regelverweis ergaenzt.
  - Glossar um Begriff Reservierungsregeln ergaenzt.
- Bewertung:
  - Die Prozessbeschreibung nennt die Entscheidungsstelle und den Regelverweis. Die Detailregeln gehoeren spaeter in die Regeldokumentation.
- Zwischenstand: Einkauf 82 %, Lager 0 %, Gesamt 41 %.
- Naechste beste Frage: Wo werden die Reservierungsregeln fachlich dokumentiert, und welche Regeltypen gibt es?

### 2026-06-13 - Materialwirtschaft (MW-004 automatische Tagesreservierungen)
- Neue Erkenntnis:
  - Es gibt auch automatische Reservierungen im Laufe des Tages.
  - Dieser Tagesprozess muss ebenfalls mit Regelverweis auf die Reservierungsregeln dokumentiert werden.
- Aktualisiert:
  - MW-004 Automatische Reservierungen tagsueber durchfuehren neu angelegt.
  - Einkaufsindex und Glossar ergaenzt.
- Bewertung:
  - Die Reservierungsprozesse sind jetzt dreigeteilt: MW-002 manuell, MW-003 naechtlicher Lauf, MW-004 automatische Reservierungen tagsueber.
  - Die Detailregeln der automatischen Reservierung bleiben in der Regeldokumentation, nicht in der Prozessbeschreibung.
- Zwischenstand: Einkauf 82 %, Lager 0 %, Gesamt 41 %.
- Naechste beste Frage: Welche Systemereignisse loesen tagsueber automatische Reservierungen oder Aenderungen aus?

### 2026-06-13 - Materialwirtschaft (MW-001 Inputs ergaenzt)
- Neue Erkenntnis:
  - Fuer MW-001 Planungslauf sind Wiederbeschaffungszeiten und Preisdatenbank sinnvolle relevante Inputs / Datenbasen.
- Aktualisiert:
  - MW-001 um Wiederbeschaffungszeiten und Preisdatenbank ergaenzt.
  - Einkaufsindex und Glossar angepasst.
- Bewertung:
  - MW-001 ist damit als Materialwirtschaftslauf staerker als Datenverarbeitungsprozess beschrieben.
- Zwischenstand: Einkauf 82 %, Lager 0 %, Gesamt 41 %.
- Naechste beste Frage: Welche Informationen aus der Preisdatenbank nutzt MW-001 konkret?

### 2026-06-13 - Materialwirtschaft (MW-001 Output und Regellogik abgegrenzt)
- Neue Erkenntnisse:
  - Der Output von MW-001 ist fuer die Inventur ausreichend definiert: 0M bis 6M und Allzeitbedarf.
  - Die detaillierte Berechnungslogik wird spaeter in der Regeldatenbank definiert.
- Aktualisiert:
  - MW-001 um Regelverweis und Abgrenzung zur spaeteren Regeldatenbank ergaenzt.
- Bewertung:
  - Fuer die Prozessinventur ist MW-001 in Bezug auf Input und Output ausreichend beschrieben.
  - Die Berechnungslogik wird nicht in der Prozessdatei ausformuliert.
- Zwischenstand: Einkauf 82 %, Lager 0 %, Gesamt 41 %.
- Naechste beste Frage: Wie erfolgt der technische Wiederanlauf, wenn der Planungslauf fehlschlaegt?

### 2026-06-14 - Materialwirtschaft / BPMN-Arbeitsstand MW-001
- Aufgabe:
  - Fuer MW-001 Planungslauf durchfuehren sollte eine vorlaeufige BPMN-XML erzeugt werden.
- Durchgefuehrt:
  - Prozessdefinitionsdatei fuer MW-001 angelegt:
    `prozessinventur/prozessdefinitionen/einkauf/MW-001-planungslauf-durchfuehren.md`
  - Regeldatei fuer MW-001 angelegt:
    `prozessinventur/regeln/prozessregeln/einkauf/MW-001-regeln.md`
  - Einkaufs-Prozessdefinitionsindex um MW-001 ergaenzt.
  - BPMN-MD-Notation fuer MW-001 validiert.
  - BPMN-XML erzeugt:
    `prozessinventur/bpmn/xml/einkauf/MW-001-planungslauf-durchfuehren.bpmn`
  - PDF aus der BPMN-XML erzeugt:
    `prozessinventur/bpmn/zeichnungen/einkauf/MW-001-planungslauf-durchfuehren-aus-xml.pdf`
  - Lesbare PDF-Fassung mit bereinigtem Layout erzeugt:
    `prozessinventur/bpmn/zeichnungen/einkauf/MW-001-planungslauf-durchfuehren-lesbar.pdf`
  - Lane-Verantwortungen nachgeschaerft:
    Lanes sind jetzt verantwortliche Rollen: Materialwirtschaft, Einkaufsleiter / Leiter Projektierung, ERP-Verantwortlicher.
- Bewertung:
  - Die XML ist ein vorlaeufiger Arbeitsstand aus der Inventurquelle.
  - Sie ist technisch generiert, strukturell validiert und als PDF gerendert, aber noch nicht fachlich als Diagramm geprueft.
  - Die erste PDF aus den XML-Koordinaten war visuell unuebersichtlich; fuer die fachliche Besprechung ist die lesbare PDF-Fassung zu verwenden.
  - Lanes duerfen nicht nur technische Bereiche sein, sondern muessen Verantwortlichkeiten sichtbar machen.
  - Der Fehlerpfad endet vorlaeufig bei "Stoerung ist eskaliert", weil die Wiederanlauflogik noch offen ist.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %


### 2026-06-14 - BPMN-Regel Modell-XML vor Anzeige
- Entscheidung:
  - BPMN-XML soll zuerst als anzeigeunabhaengiges fachliches Modell erzeugt werden.
  - Diagramm-Layout, PDF-Export und optische Anordnung sind nachgelagerte Darstellungen.
- Aktualisiert:
  - `AGENTS.md` und `CLAUDE.md` um die Projektregel ergaenzt.
  - `prozessinventur/referenz/bpmn_konventionen.md` um Modell-XML-vor-Anzeige, Lane-Verantwortung und `--with-di`-Ausnahme ergaenzt.
  - `prozessinventur/referenz/phasenmodell.md` entsprechend nachgezogen.
  - `scripts/bpmn_from_process_md.py` erzeugt standardmaessig Modell-XML ohne BPMN-DI; Diagramm-Koordinaten nur noch bewusst mit `--with-di`.
  - MW-001-XML neu als anzeigeunabhaengige Modell-XML erzeugt.
- Validierung:
  - `python scripts/bpmn_from_process_md.py --self-test` erfolgreich.
  - MW-001 BPMN-MD validiert erfolgreich.
  - MW-001 XML enthaelt keine `BPMNDiagram`, `BPMNShape`, `BPMNEdge`, `Bounds` oder `waypoint`-Elemente.
- Bewertung:
  - Die BPMN-XML ist kuenftig die fachliche Wahrheit.
  - PDFs und BPMN-Tool-Layouts sind Ansichten auf dieses Modell, nicht die fuehrende Quelle.

### 2026-06-14 - BPMN-XML-Konformitaetsregel
- Entscheidung:
  - Jede erzeugte BPMN-XML muss technisch validiert werden.
  - Mindestpflicht ist die Projektpruefung mit `scripts/validate_bpmn_xml.py`.
  - Vor finaler BPMN-Freigabe ist zusaetzlich eine BPMN-2.0-XSD-Pruefung oder ein erfolgreicher Import in ein BPMN-Werkzeug erforderlich.
- Aktualisiert:
  - Projektregel in `AGENTS.md` und `CLAUDE.md` ergaenzt.
  - `prozessinventur/referenz/bpmn_konventionen.md` und `prozessinventur/referenz/phasenmodell.md` ergaenzt.
  - `prozessinventur/state/phase_status.json` um Pflichtbefehle erweitert.
  - `scripts/validate_bpmn_xml.py` neu angelegt.
- Validierung:
  - MW-001 BPMN-XML besteht die Projekt-BPMN-Basispruefung.
  - Offizielle BPMN-2.0-XSD-/Tool-Konformitaet fuer MW-001 ist noch offen.

### 2026-06-14 - Einkauf / BPMN-Arbeitsstand EK-001
- Aufgabe:
  - Naechsten Prozess nach MW-001 dokumentieren: EK-001 Bestellvorschlag aus Planungslauf-Output erzeugen.
- Durchgefuehrt:
  - Prozessdefinitionsdatei EK-001 aus der Inventurquelle vorlaeufig fachlich ausgefuellt.
  - Regeldatei EK-001 mit vorlaeufigen Regelverweisen ergaenzt.
  - BPMN-MD-Notation fuer EK-001 erstellt und validiert.
  - Anzeigeunabhaengige BPMN-Modell-XML erzeugt:
    `prozessinventur/bpmn/xml/einkauf/EK-001-bestellvorschlag-generieren.bpmn`
  - XML gegen Projekt-BPMN-Basisregeln validiert.
  - Lesbare PDF-Ansicht erzeugt:
    `prozessinventur/bpmn/zeichnungen/einkauf/EK-001-bestellvorschlag-generieren-lesbar.pdf`
- Bewertung:
  - EK-001 ist als vorlaeufiger BPMN-Arbeitsstand dokumentiert, aber noch nicht fachlich final validiert.
  - Der bestaetigte Kern ist die Erzeugung/Anzeige des Bestellvorschlags aus MW-001 und der Ausschluss von Bedarfen, die bereits in anderen Bestellvorschlaegen enthalten sind.
  - Der Fehlerfall "Bedarf liegt faelschlich in anderem Bestellvorschlag oder wurde dort geloescht" bleibt offen und wurde nicht als bestaetigter BPMN-Pfad modelliert.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Wie wird erkannt und korrigiert, wenn ein Bedarf wegen eines anderen Bestellvorschlags nicht mehr sichtbar ist?

### 2026-06-14 - Einkauf / BPMN-Arbeitsstand EK-002
- Aufgabe:
  - Naechsten Prozess dokumentieren: EK-002 Bedarfe verteilen.
- Durchgefuehrt:
  - Prozessdefinitionsdatei EK-002 aus der Inventurquelle vorlaeufig fachlich ausgefuellt.
  - Regeldatei EK-002 mit vorlaeufigen Regelverweisen ergaenzt.
  - BPMN-MD-Notation fuer EK-002 erstellt und validiert.
  - Anzeigeunabhaengige BPMN-Modell-XML erzeugt:
    `prozessinventur/bpmn/xml/einkauf/EK-002-bedarfe-verteilen.bpmn`
  - XML gegen Projekt-BPMN-Basisregeln validiert.
  - Lesbare PDF-Ansicht erzeugt:
    `prozessinventur/bpmn/zeichnungen/einkauf/EK-002-bedarfe-verteilen-lesbar.pdf`
- Bewertung:
  - EK-002 ist als vorlaeufiger BPMN-Arbeitsstand dokumentiert, aber noch nicht fachlich final validiert.
  - Der bestaetigte Kern ist die Verteilung durch den Einkaufsleiter nach Elektronik, Mechanik und Rest nach Auslastung.
  - Die Abwesenheitsregel ist als bestaetigte Variante aufgenommen.
  - Copy-Paste-Fehler beim manuellen Verteilen bleiben als offene ERP-kritische Frage dokumentiert.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Gibt es eine Kontrolle gegen Copy-Paste-Fehler beim manuellen Verteilen?

### 2026-06-14 - Einkauf / EK-002 Korrektur falsch verteilter Zeilen
- Neue Erkenntnis:
  - Wenn Zeilen falsch verteilt wurden, wird der Bestellvorschlag noch einmal aufgerufen.
  - Die falsch verteilten Zeilen werden geloescht.
- Aktualisiert:
  - EK-002 Inventurdatei, Prozessdefinition und Regeldatei ergaenzt.
  - Keine neue BPMN-XML/PDF erzeugt, weil die Erkennung des Fehlers noch offen ist.
- Bewertung:
  - Die Korrekturhandlung ist beschrieben.
  - Der Ausloeser bzw. die Erkennung des Fehlers ist noch nicht beschrieben.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Wie wird erkannt, dass Zeilen falsch verteilt wurden?

### 2026-06-14 - Einkauf / EK-002 Erkennung falsch verteilter Zeilen
- Neue Erkenntnis:
  - Falsch verteilte Zeilen werden vom betroffenen Einkaeufer bemerkt.
  - Der Einkaeufer beschwert sich bzw. meldet die falsche Zuordnung an den Einkaufsleiter.
  - Der Einkaufsleiter kann die Zeilen ggf. neu umkopieren.
- Aktualisiert:
  - EK-002 Inventurdatei, Prozessdefinition und Regeldatei ergaenzt.
  - Keine neue BPMN-XML/PDF erzeugt; erst soll ein konkreter Referenzfall fuer die Validierung geklaert werden.
- Bewertung:
  - Erkennung und Korrekturlogik sind fuer die Inventur beschrieben.
  - Es ist keine systematische technische Fehlererkennung dokumentiert.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Gibt es einen konkreten Tagesfall, an dem die Verteilung und eine moegliche Korrektur nachvollzogen werden koennen?

### 2026-06-14 - Einkauf / EK-002 Validierungsbegruendung
- Entscheidung / Bestaetigung:
  - Ein konkreter Tagesfall fuer EK-002 ist nicht notwendig.
  - Der Ablauf wird seit Jahren praktiziert.
- Aktualisiert:
  - EK-002 Inventurdatei, Prozessdefinition und Regeldatei entsprechend nachgezogen.
- Bewertung:
  - EK-002 ist fuer die aktuelle Prozessdefinitions-Arbeitsstufe fachlich ausreichend bestaetigt.
  - Die BPMN-Zeichnung ist weiterhin nicht final fachlich geprueft.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Wird die Auslastung rein nach Einschaetzung entschieden oder gibt es eine sichtbare Hilfsliste?

### 2026-06-14 - Einkauf / EK-002 Auslastung
- Neue Erkenntnis:
  - Auslastung wird nach Einschaetzung des Einkaufsleiters beurteilt.
  - Keine separate Hilfsliste dokumentiert.
- Aktualisiert:
  - EK-002 Inventurdatei, Prozessdefinition und Regeldatei ergaenzt.
- Bewertung:
  - EK-002 ist fuer die aktuelle Arbeitsstufe ausreichend beschrieben.
  - Offen bleibt nur die fachliche Pruefung der BPMN-Zeichnung bzw. die Entscheidung, mit EK-003 fortzufahren.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Soll die EK-002 BPMN-Zeichnung fachlich geprueft werden oder mit EK-003 fortfahren?

### 2026-06-14 - Einkauf / EK-002 fachliche Zeichnungspruefung
- Entscheidung:
  - Der Korrekturfall "falsch verteilte Zeilen" muss nicht als eigener BPMN-Pfad sichtbar sein.
  - Eine dokumentierte Ausnahme reicht fuer diese Arbeitsstufe.
- Aktualisiert:
  - EK-002 Prozessdefinition und Prozessdefinitionsindex auf `zeichnung_geprueft_vorlaeufig` gesetzt.
- Bewertung:
  - EK-002 ist fuer den aktuellen Arbeitsstand fachlich ausreichend geprueft.
  - Offizielle BPMN-2.0-XSD-/Tool-Konformitaet bleibt weiterhin offen.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Sollen wir mit EK-003 Einkaufsmenge festlegen fortfahren?

### 2026-06-14 - Projektregel Regeldokumentation spaeter
- Entscheidung:
  - Detaillierte Regeln muessen nicht vor oder waehrend jeder Prozessdefinition vollstaendig dokumentiert werden.
  - Fuer Prozessdefinition und BPMN reichen Entscheidungsstelle, Regelkandidat, Regel-ID und offene Regelfrage.
  - Die vollstaendige Regeldokumentation erfolgt gesammelt spaeter, wenn der Prozessfluss stabil ist.
- Aktualisiert:
  - `AGENTS.md`, `CLAUDE.md`, `prozessinventur/referenz/phasenmodell.md` und `prozessinventur/referenz/bpmn_konventionen.md` ergaenzt.
- Bewertung:
  - Das verhindert, dass die Prozessaufnahme durch Detailregeln aufgehalten wird.
  - Offene Regelfragen bleiben trotzdem sichtbar und gehen nicht verloren.

### 2026-06-14 - BPMN-Tool-Konformitaet bestehender XMLs
- Durchgefuehrt:
  - BPMN-Tool-Importpruefung mit `bpmn-moddle` fuer alle vorhandenen XML-Dateien:
    - `MW-001-planungslauf-durchfuehren.bpmn`
    - `EK-001-bestellvorschlag-generieren.bpmn`
    - `EK-002-bedarfe-verteilen.bpmn`
- Ergebnis:
  - Alle drei Dateien importieren erfolgreich.
  - Je Datei: 1 Prozess, 0 Warnungen.
- Aktualisiert:
  - Prozessdefinitionen MW-001, EK-001 und EK-002 entsprechend markiert.
- Bewertung:
  - Der Schritt "BPMN-2.0-XSD-/Tool-Konformitaet" ist fuer diese drei vorhandenen Arbeitsstand-XMLs durch Tool-Import erledigt.
  - Detailregeln bleiben wie vereinbart fuer spaeter offen.

### 2026-06-14 - Einkauf / BPMN-Arbeitsstand EK-003
- Aufgabe:
  - Naechsten Prozess nach EK-002 dokumentieren: EK-003 Einkaufsmenge festlegen.
- Durchgefuehrt:
  - Prozessdefinitionsdatei EK-003 aus der Inventurquelle vorlaeufig fachlich ausgefuellt.
  - Regeldatei EK-003 mit vorlaeufigen Regelkandidaten ergaenzt.
  - BPMN-MD-Notation fuer EK-003 erstellt und validiert.
  - Anzeigeunabhaengige BPMN-Modell-XML erzeugt:
    `prozessinventur/bpmn/xml/einkauf/EK-003-einkaufsmenge-festlegen.bpmn`
  - XML gegen Projekt-BPMN-Basisregeln validiert.
  - BPMN-Tool-Importpruefung mit `bpmn-moddle` bestanden: 1 Prozess, 0 Warnungen.
  - Lesbare PDF-Ansicht erzeugt:
    `prozessinventur/bpmn/zeichnungen/einkauf/EK-003-einkaufsmenge-festlegen-lesbar.pdf`
  - Prozessdefinitionsindex und Phasenstatus auf Arbeitsstand bis EK-003 aktualisiert.
- Bewertung:
  - EK-003 ist als vorlaeufiger BPMN-Arbeitsstand dokumentiert, aber noch nicht fachlich final validiert.
  - Der bestaetigte Kern ist die Mengenfestlegung durch den Einkaeufer anhand vorgeschlagener Menge, VPE, MOQ, Preiszeilen und Verbrauchshistorik.
  - Detailregeln zur Terminaufteilung, fehlender Preiszeile, fehlender/falscher VPE oder MOQ und Rueckfrage an den Einkaufsleiter bleiben fuer die Regelphase bzw. fachliche Pruefung offen.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Soll die EK-003 BPMN-Zeichnung fachlich geprueft werden oder mit EK-004 Anfragen erstellen und versenden fortfahren?

### 2026-06-14 - BPMN-Optikpruefung Skillpflicht
- Entscheidung:
  - Bei jeder Pruefung oder Verbesserung von BPMN-Diagrammen ist zwingend der Skill `$bpmn-optik-pruefer` zu verwenden.
  - Wenn der Skill in der aktuellen Arbeitsumgebung nicht verfuegbar ist, ist die optische Diagrammpruefung blockiert und darf nicht durch eine freie Sichtpruefung ersetzt werden.
- Aktualisiert:
  - `AGENTS.md`, `CLAUDE.md`, `prozessinventur/referenz/bpmn_konventionen.md` und `prozessinventur/referenz/phasenmodell.md` ergaenzt.
- Hinweis:
  - Der Skill liegt im Projekt unter `.agents/skills/bpmn-optik-pruefer/SKILL.md`. Kuenftige optische BPMN-Pruefungen muessen diesen Skill verwenden.

### 2026-06-14 - BPMN-Optikpruefung bestehender Diagramme
- Aufgabe:
  - Bereits vorhandene BPMN-Diagramm-Renderings nach `$bpmn-optik-pruefer` pruefen.
- Geprueft:
  - MW-001 Planungslauf durchfuehren
  - EK-001 Bestellvorschlag aus Planungslauf-Output erzeugen
  - EK-002 Bedarfe verteilen
  - EK-003 Einkaufsmenge festlegen
- Durchgefuehrt:
  - Statische DI-Pruefung mit `bpmn_visual_static_check.py` fuer alle vier BPMN-XMLs.
  - PDF-Renderings in PNG-Vorschauen unter `reports/bpmn-optik/` erzeugt.
  - Visuelle Bildpruefung nach Scorecard durchgefuehrt.
  - Gesamtbericht erstellt:
    `reports/bpmn-optik/optikpruefung-bestehende-diagramme-2026-06-14.md`
  - EK-002-Status von `zeichnung_geprueft_vorlaeufig` auf `optikpruefung_nicht_bestanden` korrigiert.
- Ergebnis:
  - Kein Diagramm erreicht das Qualitaets-Gate 8/10.
  - MW-001: 5.5/10
  - EK-001: 5.8/10
  - EK-002: 6.2/10
  - EK-003: 6.6/10
- Hauptgruende:
  - Modell-XMLs enthalten bewusst keine BPMN-DI-Layoutinformationen.
  - Vorhandene PDF-Ansichten sind separate Renderings, aber keine importierbare Layoutquelle.
  - In den Renderings gibt es zu kleine/enge Beschriftungen, teilweise Ueberdeckungen und unguenstige Linien-/Labelnaehe.
- Bewertung:
  - Die bisherige fachliche Zeichnungspruefung von EK-002 bleibt als fachlicher Arbeitsstand nachvollziehbar, ist aber keine bestandene Optikpruefung nach Skill-Gate.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Soll EK-002 als Pilot fuer BPMN-Optik verbessert werden oder mit EK-004 Anfragen erstellen und versenden fachlich fortfahren?

### 2026-06-14 - BPMN-Optikverbesserung bestehender Diagramme
- Aufgabe:
  - Alle bereits erzeugten Diagramme mit `$bpmn-optik-pruefer` verbessern.
- Durchgefuehrt:
  - Neues Rendering-Skript erstellt:
    `scripts/render_existing_bpmn_optimized_pdfs.py`
  - Lesbare PDF-Darstellungen fuer MW-001, EK-001, EK-002 und EK-003 neu erzeugt.
  - Optimierte PNG-Vorschauen unter `reports/bpmn-optik/*-optimized.png` erzeugt.
  - Technische BPMN-XML-Projektpruefung erneut fuer alle vier XMLs erfolgreich durchgefuehrt.
  - Verbesserungsbericht erstellt:
    `reports/bpmn-optik/optikverbesserung-bestehende-diagramme-2026-06-14.md`
- Ergebnis PDF/PNG-Lesedarstellung:
  - MW-001: 8.3/10, bestanden
  - EK-001: 8.1/10, bestanden
  - EK-002: 8.5/10, bestanden
  - EK-003: 8.2/10, bestanden
- Wichtige Abgrenzung:
  - Die fachliche BPMN-Modell-XML blieb unveraendert.
  - Die statische BPMN-DI-Pruefung bleibt offen, weil die Modell-XMLs bewusst keine BPMN-DI enthalten.
  - Der bestandene Status gilt fuer die PDF/PNG-Lesedarstellungen, nicht fuer eine importierbare BPMN-DI-Layout-XML.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Soll zusaetzlich eine separate BPMN-DI-Layout-XML fuer die geprueften Diagramme erzeugt werden oder mit EK-004 Anfragen erstellen und versenden fachlich fortfahren?

### 2026-06-14 - BPMN-Projektumstellung Optikgate 9,5
- Entscheidung:
  - Der Skill `$bpmn-optik-pruefer` darf erst enden, wenn eine Optikguete von mindestens 9,5/10 erreicht ist oder ein harter Blocker dokumentiert wurde.
  - BPMN wird zweistufig gefuehrt: zuerst anzeigeunabhaengige Modell-XML, danach separate BPMN-DI-Layout-XML.
  - Die Layout-XML ist die einzige Grundlage fuer eine optische Freigabe nach 9,5/10.
- Aktualisiert:
  - `AGENTS.md` und `CLAUDE.md` um die 9,5-Regel und die zweistufige BPMN-Artefaktlogik ergaenzt.
  - `prozessinventur/referenz/bpmn_konventionen.md` und `prozessinventur/referenz/phasenmodell.md` auf Modell-XML plus separate Layout-XML umgestellt.
  - `$bpmn-optik-pruefer` inklusive Scorecard, Berichtsvorlage, OpenAI-Agent-Metadaten, Installationshinweisen und statischem Pruefskript auf Gate 9,5 aktualisiert.
  - Prozessdefinitionen MW-001, EK-001, EK-002 und EK-003: alte 8,x-PDF/PNG-Bewertungen als historische Zwischenstaende markiert; neue Layout-XML-Freigabe offen.
  - `prozessinventur/state/phase_status.json` auf `arbeitsstand_modell_xml_generiert_bis_ek003_layout_xml_95_offen` gesetzt.
  - Umstellungsbericht erstellt: `reports/bpmn-optik/projektumstellung-optikgate-95-2026-06-14.md`
- Bewertung:
  - Die vorhandenen Modell-XMLs bleiben als fachliche, anzeigeunabhaengige Quellen gueltig.
  - Die bisherigen PDF/PNG-Lesedarstellungen sind nicht verloren, aber nach neuer Regel nicht freigegeben.
  - Fuer MW-001, EK-001, EK-002 und EK-003 fehlen separate BPMN-DI-Layout-XMLs mit Optikscore mindestens 9,5/10.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Soll ich als Naechstes fuer MW-001, EK-001, EK-002 und EK-003 separate BPMN-DI-Layout-XMLs erzeugen und auf 9,5 optimieren oder mit EK-004 fachlich fortfahren?

### 2026-06-14 - BPMN-Optikpruefung Layout-XML 9,5
- Aufgabe:
  - Vier vorhandene Diagramme nach neuer 9,5-Regel mit `$bpmn-optik-pruefer` pruefen.
- Geprueft:
  - MW-001 Planungslauf durchfuehren
  - EK-001 Bestellvorschlag aus Planungslauf-Output erzeugen
  - EK-002 Bedarfe verteilen
  - EK-003 Einkaufsmenge festlegen
- Durchgefuehrt:
  - Separate BPMN-DI-Layout-XMLs unter `prozessinventur/bpmn/layout_xml/einkauf/` erzeugt.
  - Layout-XMLs technisch mit `scripts/validate_bpmn_xml.py` geprueft.
  - DI-Layout mit `scripts/optimize_bpmn_layout_xml_95.py` verbessert.
  - SVG-Vorschauen und PDF-Ansichten erzeugt.
  - Statische DI-Pruefung mit `$bpmn-optik-pruefer` und `--min-score 9.5` durchgefuehrt.
- Ergebnis:
  - MW-001: 9.6/10, bestanden, Warnung `large_canvas`
  - EK-001: 10.0/10, bestanden, keine statischen Layoutprobleme
  - EK-002: 10.0/10, bestanden, keine statischen Layoutprobleme
  - EK-003: 9.6/10, bestanden, Warnung `large_canvas`
- Bericht:
  - `reports/bpmn-optik/optikpruefung-layout-xml-95-2026-06-14.md`
- Bewertung:
  - Das neue 9,5-Optikgate ist fuer alle vier Layout-XMLs erreicht.
  - Externer BPMN-Werkzeugimport bzw. offizielle BPMN-2.0-XSD-Pruefung bleibt noch offen.
  - Browser-Screenshot der lokalen SVG-Dateien war durch die Browser-Sicherheitsrichtlinie fuer `file://` blockiert; keine Umgehung verwendet.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Soll ich als Naechstes den externen BPMN-Werkzeugimport fuer die vier Layout-XMLs nachholen oder mit EK-004 Anfragen erstellen und versenden fachlich fortfahren?

### 2026-06-14 - EK-004 Prozessdefinition und BPMN-Layout 9,5
- Aufgabe:
  - Nach Abschluss der vier bisherigen Diagramme mit EK-004 `Anfragen erstellen und versenden` fortfahren.
- Durchgefuehrt:
  - Prozessdefinition `prozessinventur/prozessdefinitionen/einkauf/EK-004-anfragen-erstellen-und-versenden.md` aus Inventurquelle zu einem vorlaeufigen BPMN-faehigen Arbeitsstand ausgearbeitet.
  - Regel-Startdatei `prozessinventur/regeln/prozessregeln/einkauf/EK-004-regeln.md` mit vorlaeufigen Regelkandidaten REG-EK-004-001 bis REG-EK-004-008 ergaenzt.
  - BPMN-MD-Notation validiert.
  - Anzeigeunabhaengige Modell-XML erzeugt: `prozessinventur/bpmn/xml/einkauf/EK-004-anfragen-erstellen-und-versenden.bpmn`.
  - Separate Layout-XML erzeugt und nur optisch optimiert: `prozessinventur/bpmn/layout_xml/einkauf/EK-004-anfragen-erstellen-und-versenden-layout.bpmn`.
  - Optikpruefung mit `$bpmn-optik-pruefer` gegen 9,5-Gate durchgefuehrt.
  - PDF-Ansicht und SVG-Vorschau erzeugt.
- Ergebnis:
  - BPMN-MD: bestanden.
  - Modell-XML: Projektvalidierung bestanden.
  - Layout-XML: Projektvalidierung bestanden.
  - Optikpruefung EK-004: 9.6/10, bestanden; eine Warnung `large_canvas`, keine Fehler.
- Erzeugte Dateien:
  - `prozessinventur/bpmn/zeichnungen/einkauf/EK-004-anfragen-erstellen-und-versenden-layout-95.pdf`
  - `reports/bpmn-optik/EK-004-anfragen-erstellen-und-versenden-layout.no-gap.svg`
  - `reports/bpmn-optik/EK-004-anfragen-erstellen-und-versenden-layout.no-gap.visual.md`
- Offene fachliche Punkte:
  - konkrete Erkennungslogik offener Rahmenbestellungen
  - Umgang mit fehlendem Lieferantenteil oder fehlender Mailadresse
  - genaue Schwelle fuer Broker-Ausnahme bei Elektronikteilen
  - Angebotserfassung nach Ruecklauf
  - Frist / Erinnerung bei ausbleibender Lieferantenantwort
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Soll ich als Naechstes den externen BPMN-Werkzeugimport fuer MW-001 bis EK-004 nachholen oder mit EK-005 Angebote auswerten und Lieferant auswaehlen fachlich fortfahren?

### 2026-06-14 - Freigaberegel BPMN erst nach vollstaendigem Prozess und Regeln
- Anlass:
  - Thomas hat festgelegt, dass BPMN-XML und Zeichnung erst erstellt werden sollen, wenn der Prozess vollstaendig ist und die Regeln ausreichend geklaert sind.
- Entscheidung:
  - Neue BPMN-XML, Layout-XML, PDF-Exporte und Zeichnungen duerfen erst nach bestandenem Prozess- und Regel-Gate erzeugt werden.
  - Prozess-Gate: keine zentralen offenen Muss-Fragen zu Trigger, Ende, Rollen, Aktivitaeten, Gateways, Varianten/Ausnahmen oder Folgeprozess.
  - Regel-Gate: alle fuer BPMN-Gateways und entscheidungsrelevante Aktivitaeten benoetigten Regeln sind mindestens mit Regel-ID, Bedingung, Datenbasis, Owner, Ergebnis und Restfragen dokumentiert.
  - Reine Regelkandidaten oder Platzhalter reichen nicht mehr fuer BPMN-Erzeugung.
- Aktualisiert:
  - `AGENTS.md` und `CLAUDE.md`
  - `prozessinventur/referenz/bpmn_konventionen.md`
  - `prozessinventur/referenz/phasenmodell.md`
  - `prozessinventur/state/phase_status.json`
  - EK-004 Prozessdefinition und Regeldatei
- Wirkung auf EK-004:
  - Bereits erzeugte Modell-XML, Layout-XML, PDF und SVG bleiben als historischer Arbeitsstand erhalten.
  - EK-004 ist nach neuer Regel nicht freigegeben und wurde auf `zurueckgestellt_bis_prozess_und_regeln_vollstaendig` gesetzt.
  - Vor neuer BPMN-Arbeit muessen vor allem Rahmenbestellungspruefung, Lieferantendatenfehler, Brokerausnahme, Mailversandfehler und Angebotserfassung geklaert werden.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Wie erkennt die Routine bei EK-004 konkret eine offene Rahmenbestellung, und wird die Position dann vollstaendig ausgeschlossen oder nur mengenmaessig reduziert?

### 2026-06-14 - EK-004 offene Rahmenmenge und Anfragehaken geklaert
- Erkenntnis von Thomas:
  - Im Bestellvorschlag ist die offene Rahmenmenge sichtbar.
  - Der Anfragehaken wird manuell gesetzt.
  - Eine Zeile mit offener Rahmenmenge bekommt keinen Anfragehaken und wird dadurch nicht angefragt.
- Konsequenz:
  - Offene Rahmenbestellung ist kein eigener System-Gateway innerhalb der Anfrage-Routine.
  - Die Entscheidung liegt vorgelagert beim Einkaeufer beim manuellen Setzen des Anfragehakens.
  - Die vorhandene EK-004-BPMN/Zeichnung enthaelt hierzu noch einen veralteten Gateway und bleibt als historischer Arbeitsstand zurueckgestellt.
  - Keine neue BPMN-Erzeugung, bis Prozess und Regeln nach neuer Regel vollstaendig genug sind.
- Aktualisiert:
  - Inventurdatei EK-004
  - Prozessdefinition EK-004
  - Regeldatei EK-004
  - `phase_status.json`
- Noch offen:
  - Teilabdeckung: Was passiert, wenn die offene Rahmenmenge nur einen Teil des Bedarfs abdeckt?
  - fehlende Lieferantenteile oder Mailadressen
  - Brokerausnahme bei Elektronikteilen
  - Angebotserfassung nach Ruecklauf
  - Erinnerung bei ausbleibender Lieferantenantwort
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Was passiert, wenn eine offene Rahmenmenge nur einen Teil des Bedarfs abdeckt?

### 2026-06-14 - EK-004 Teilabdeckung durch Rahmenmenge geklaert
- Erkenntnis von Thomas:
  - Wenn eine offene Rahmenmenge nur einen Teil des Bedarfs abdeckt, wird der Anfragehaken gesetzt.
  - Rahmenteile haben in der Regel Staffelmengen.
- Konsequenz:
  - Voll abgedeckte Rahmenzeile: kein Anfragehaken, keine Anfrage.
  - Nur teilweise abgedeckte Rahmenzeile: Anfragehaken wird gesetzt, Anfrageprozess startet.
  - Staffelmengen bei Rahmenteilen sind als regelrelevante Information fuer EK-004/EK-003 sichtbar zu halten.
- Aktualisiert:
  - Inventurdatei EK-004
  - Prozessdefinition EK-004
  - Regeldatei EK-004 mit REG-EK-004-009 fuer Staffelmengen bei Rahmenteilen
  - `phase_status.json`
- Noch offen:
  - Welche Staffelmenge wird bei Rahmenteilen fuer die Anfrage- bzw. Bestellentscheidung herangezogen?
  - fehlende Lieferantenteile oder Mailadressen
  - Brokerausnahme bei Elektronikteilen
  - Angebotserfassung nach Ruecklauf
  - Erinnerung bei ausbleibender Lieferantenantwort
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Welche Staffelmenge wird bei Rahmenteilen fuer die Anfrage- bzw. Bestellentscheidung herangezogen?

### 2026-06-14 - EK-004 Rahmenmenge bei Rahmenteilen geklaert
- Erkenntnis von Thomas:
  - Bei Rahmenteilen wird in der Regel die Jahresverbrauchsmenge des Vorjahres herangezogen.
  - Diese Menge wird in einem weiteren Rahmen bestellt.
- Konsequenz:
  - REG-EK-004-009 ist nicht mehr nur ein Staffel-Hinweis, sondern eine konkrete Rahmenmengenregel.
  - Jahresverbrauch Vorjahr ist als relevante Datenbasis fuer Rahmenteile zu dokumentieren.
  - Neue BPMN bleibt weiterhin gesperrt, bis die restlichen Prozess- und Regel-Mussfragen geklaert sind.
- Aktualisiert:
  - Inventurdatei EK-004
  - Prozessdefinition EK-004
  - Regeldatei EK-004
  - `phase_status.json`
- Noch offen:
  - Gibt es Ausnahmen, in denen nicht die Jahresverbrauchsmenge des Vorjahres als Rahmenmenge verwendet wird?
  - fehlende Lieferantenteile oder Mailadressen
  - Brokerausnahme bei Elektronikteilen
  - Angebotserfassung nach Ruecklauf
  - Erinnerung bei ausbleibender Lieferantenantwort
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Gibt es Ausnahmen, in denen nicht die Jahresverbrauchsmenge des Vorjahres als Rahmenmenge verwendet wird?

### 2026-06-14 - EK-004 Ausnahme Redesign/Abkuendigung bei neuen Rahmen
- Erkenntnis von Thomas:
  - Ausnahme zur Jahresverbrauchsmenge: Wenn das Geraet in absehbarer Zukunft redesignt oder abgekuendigt wird.
  - Bei neuen Rahmen wird die Entwicklung kurz gefragt.
- Konsequenz:
  - Jahresverbrauch Vorjahr bleibt die Regelmenge fuer neue Rahmen bei Rahmenteilen.
  - Redesign-/Abkuendigungsrisiko ist eine Ausnahme und muss vor neuem Rahmen fachlich kurz mit Entwicklung abgeglichen werden.
  - Neue Regel `REG-EK-004-010` fuer die kurze Entwicklungsrueckfrage angelegt.
  - Neue BPMN bleibt weiterhin gesperrt, bis die restlichen Prozess- und Regel-Mussfragen geklaert sind.
- Aktualisiert:
  - Inventurdatei EK-004
  - Prozessdefinition EK-004
  - Regeldatei EK-004
  - `phase_status.json`
- Noch offen:
  - Wie erfolgt die kurze Rueckfrage bei der Entwicklung konkret - Mail, Gespraech oder definierter Freigabeschritt?
  - fehlende Lieferantenteile oder Mailadressen
  - Brokerausnahme bei Elektronikteilen
  - Angebotserfassung nach Ruecklauf
  - Erinnerung bei ausbleibender Lieferantenantwort
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Wie erfolgt die kurze Rueckfrage bei der Entwicklung bei neuen Rahmen konkret?

### 2026-06-14 - EK-004 Entwicklungsrueckfrage bei neuen Rahmen geklaert
- Erkenntnis von Thomas:
  - Die kurze Rueckfrage bei der Entwicklung erfolgt per Mail oder muendlich.
- Konsequenz:
  - Es gibt keinen formal definierten Freigabeschritt fuer diese Rueckfrage.
  - `REG-EK-004-010` wurde entsprechend auf bestaetigt gesetzt.
  - Neue BPMN bleibt weiterhin gesperrt, bis die restlichen Prozess- und Regel-Mussfragen geklaert sind.
- Aktualisiert:
  - Inventurdatei EK-004
  - Prozessdefinition EK-004
  - Regeldatei EK-004
  - `phase_status.json`
- Noch offen:
  - Was passiert, wenn Lieferantenteil oder Mailadresse fuer die Anfrage fehlt?
  - Brokerausnahme bei Elektronikteilen
  - Angebotserfassung nach Ruecklauf
  - Erinnerung bei ausbleibender Lieferantenantwort
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Was passiert, wenn Lieferantenteil oder Mailadresse fuer die Anfrage fehlt?

### 2026-06-14 - MW-001 visuelle No-Gap-Nachkorrektur
- Anlass:
  - Thomas hat gemeldet, dass MW-001 weiterhin beide Probleme zeigt: Pfeile treffen den Kreis nicht sauber und es bleibt eine Luecke zwischen Kreis und Pfeil.
- Korrektur:
  - `scripts/optimize_bpmn_layout_xml_95.py` berechnet Anschlusspunkte nun getrennt fuer Ereigniskreise, Gateway-Rauten und Aufgabenrechtecke.
  - Gateway-Anschluesse werden nicht mehr wie Kreise oder Rechtecke behandelt, sondern auf den sichtbaren Rautenrand gesetzt.
  - `scripts/render_bpmn_xml_to_pdf.py` zeichnet Kantenlinien unter den Symbolen und Pfeilspitzen anschliessend darueber. Dadurch liegt die Pfeilspitze sichtbar am Symbolrand an, ohne dass die Linie optisch in den Kreis hineinlaeuft.
  - `$bpmn-optik-pruefer` prueft Gateway-Rauten nun ebenfalls gegen den sichtbaren Rautenrand.
- Ergebnis nach erneuter Pruefung:
  - MW-001: 10.0/10, bestanden, keine statischen Layoutprobleme
  - EK-001: 10.0/10, bestanden, keine statischen Layoutprobleme
  - EK-002: 10.0/10, bestanden, keine statischen Layoutprobleme
  - EK-003: 9.6/10, bestanden, Warnung `large_canvas`
- Aktualisiert:
  - Alle vier Layout-XMLs, SVG-Vorschauen und PDFs wurden neu erzeugt.
  - Bericht `reports/bpmn-optik/optikpruefung-layout-xml-95-2026-06-14.md` wurde ergaenzt.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Soll ich als Naechstes den externen BPMN-Werkzeugimport fuer die vier Layout-XMLs nachholen oder mit EK-004 Anfragen erstellen und versenden fachlich fortfahren?

### 2026-06-14 - BPMN-Optikregel Pfeilanschluesse
- Anlass:
  - Thomas hat erkannt, dass Pfeile haeufig nicht den Kreis treffen.
- Entscheidung:
  - Pfeilanfang und Pfeilende muessen kuenftig den sichtbaren Symbolrand treffen.
  - Ereignisse duerfen nicht fuer lange Texte verbreitert werden; sie bleiben kreisfoermig/quadratisch.
  - Gateways bleiben rautenfoermig/quadratisch.
  - Lange Ereignis- und Gateway-Namen werden ueber `bpmndi:BPMNLabel` mit eigenen Label-Bounds positioniert.
- Aktualisiert:
  - `$bpmn-optik-pruefer` um Pruefung auf Pfeilanschluss am sichtbaren Symbolrand erweitert.
  - Scorecard des Skills um Pfeilanschluss als eigenes Kriterium und Sperrkriterium erweitert.
  - `prozessinventur/referenz/bpmn_konventionen.md`, `AGENTS.md` und `CLAUDE.md` entsprechend nachgezogen.
  - Layout-XMLs fuer MW-001, EK-001, EK-002 und EK-003 korrigiert.
  - PDF-Ansichten aus den korrigierten Layout-XMLs neu erzeugt.
- Ergebnis nach erneuter Pruefung:
  - MW-001: 10.0/10, bestanden, keine statischen Layoutprobleme
  - EK-001: 10.0/10, bestanden, keine statischen Layoutprobleme
  - EK-002: 10.0/10, bestanden, keine statischen Layoutprobleme
  - EK-003: 9.6/10, bestanden, Warnung `large_canvas`
- Bewertung:
  - Das 9,5-Gate bleibt fuer alle vier Diagramme erreicht.
  - Die neue Pfeilanschluss-Pruefung wuerde breite Ereignis-Bounds und Pfeile neben dem Kreis kuenftig blockieren.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Soll ich als Naechstes den externen BPMN-Werkzeugimport fuer die vier Layout-XMLs nachholen oder mit EK-004 Anfragen erstellen und versenden fachlich fortfahren?

### 2026-06-14 - BPMN-No-Gap-Korrektur Ereigniskreis / Pfeil
- Anlass:
  - Thomas hat bei MW-001 weiterhin eine Luecke zwischen Ereigniskreis und Pfeil gesehen.
- Korrektur:
  - DI-Waypoints werden bei Ereignissen und kleinen Symbolen minimal in das Symbol hinein gesetzt, statt nur exakt auf den mathematischen Rand.
  - PDF-Renderer zeichnet Pfeilspitzen jetzt als gefuellte Dreiecke.
  - `$bpmn-optik-pruefer` prueft explizit, ob Pfeile ausserhalb eines Ereigniskreises enden bzw. ein sichtbarer Spalt entstehen kann.
- Ergebnis nach erneuter Pruefung:
  - MW-001: 10.0/10, bestanden, keine statischen Layoutprobleme
  - EK-001: 10.0/10, bestanden, keine statischen Layoutprobleme
  - EK-002: 10.0/10, bestanden, keine statischen Layoutprobleme
  - EK-003: 9.6/10, bestanden, Warnung `large_canvas`
- Aktualisiert:
  - Layout-XMLs und PDFs fuer alle vier Diagramme neu erzeugt.
  - Skill, Scorecard, Projektkonventionen, `AGENTS.md` und `CLAUDE.md` um No-Gap-Regel ergaenzt.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Soll ich als Naechstes den externen BPMN-Werkzeugimport fuer die vier Layout-XMLs nachholen oder mit EK-004 Anfragen erstellen und versenden fachlich fortfahren?

### 2026-06-14 - EK-004 fehlendes Lieferantenteil und fehlende Mailadresse geklaert
- Neu bestaetigt:
  - Wenn fuer eine Anfrage das Lieferantenteil fehlt, wird die Entwicklung darum gebeten, das Teil einzutragen.
  - Wenn die Mailadresse fehlt, gibt es beim Anfrageversand eine Fehlermeldung mit Hinweis auf die fehlende Mailadresse.
  - Die fehlende Mailadresse wird anschliessend vom Einkaeufer eingetragen.
- Aktualisiert:
  - `prozessinventur/abteilungen/einkauf/prozesse/EK-004-anfragen-erstellen-versenden.md`
  - `prozessinventur/prozessdefinitionen/einkauf/EK-004-anfragen-erstellen-und-versenden.md`
  - `prozessinventur/regeln/prozessregeln/einkauf/EK-004-regeln.md`
  - `prozessinventur/state/phase_status.json`
- Bewertung:
  - Die Datenluecken Lieferantenteil und Mailadresse sind fuer EK-004 jetzt fachlich beschrieben.
  - Die Prozessdefinition bleibt noch Interview-Startpunkt, nicht final freigegeben.
  - Es wurde keine neue BPMN-XML, Layout-XML oder Zeichnung erzeugt, weil das Prozess- und Regel-Gate noch nicht vollstaendig erreicht ist.
- Offene Luecken:
  - Ab welcher Lieferzeit oder welchem Lieferproblem wird bei Elektronikteilen ein Broker angefragt?
  - Was passiert bei einem Mailversandfehler, obwohl eine Mailadresse vorhanden ist?
  - Wie wird der Angebotsruecklauf erfasst und weiterverarbeitet?
  - Wann werden Lieferanten erinnert, wenn keine Antwort kommt?
  - Welche manuellen Einzelanfragen laufen ausserhalb des normalen Anfragehaken-Ablaufs?
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Ab welcher Lieferzeit oder welchem Lieferproblem wird bei Elektronikteilen ein Broker angefragt?

### 2026-06-14 - EK-004 Brokerentscheidung bei stark ueberschrittenen Terminen geklaert
- Neu bestaetigt:
  - Im Bestellvorschlag steht ein Bedarfsdatum.
  - Wenn dieses Bedarfsdatum stark ueberschritten wird, kein Vertragsdistributor liefern kann und Verkaufstermine nicht eingehalten bzw. stark ueberschritten werden, entscheidet der Einkaeufer, ob bei Brokern angefragt werden muss.
- Aktualisiert:
  - `prozessinventur/abteilungen/einkauf/prozesse/EK-004-anfragen-erstellen-versenden.md`
  - `prozessinventur/prozessdefinitionen/einkauf/EK-004-anfragen-erstellen-und-versenden.md`
  - `prozessinventur/regeln/prozessregeln/einkauf/EK-004-regeln.md`
  - `prozessinventur/state/phase_status.json`
- Bewertung:
  - Die Brokerausnahme ist fuer EK-004 als fachliche Einkaufsentscheidung beschrieben.
  - "Stark ueberschritten" bleibt bewusst als fachliche Bewertung ohne feste Zahlenschwelle dokumentiert.
  - Es wurde keine neue BPMN-XML, Layout-XML oder Zeichnung erzeugt, weil weitere Muss-Fragen offen sind.
- Offene Luecken:
  - Wie wird der Angebotsruecklauf erfasst und weiterverarbeitet?
  - Was passiert bei einem Mailversandfehler, obwohl eine Mailadresse vorhanden ist?
  - Wann werden Lieferanten erinnert, wenn keine Antwort kommt?
  - Welche manuellen Einzelanfragen laufen ausserhalb des normalen Anfragehaken-Ablaufs?
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Wie werden eingegangene Angebote erfasst - manuell, importiert oder teilautomatisch?

### 2026-06-14 - EK-004 Prozessgrenze und seltener Mailversandfehler geklaert
- Korrektur der Prozessgrenze:
  - Angebotserfassung, Angebotsauswertung und Angebotsanmahnung gehoeren nicht als Muss-Fragen zu EK-004.
  - EK-004 endet beim Erstellen und Versenden der Anfrage bzw. bei der aktualisierten offenen Anfragemenge.
- Neu bestaetigt:
  - Wenn der automatische Mailversand trotz vorhandener Mailadresse fehlschlaegt, wird sehr selten der ERP-Verantwortliche eingeschaltet.
- Aktualisiert:
  - `prozessinventur/abteilungen/einkauf/prozesse/EK-004-anfragen-erstellen-versenden.md`
  - `prozessinventur/prozessdefinitionen/einkauf/EK-004-anfragen-erstellen-und-versenden.md`
  - `prozessinventur/regeln/prozessregeln/einkauf/EK-004-regeln.md`
  - `prozessinventur/state/phase_status.json`
- Bewertung:
  - Mailadresse fehlt -> Einkaeufer pflegt Mailadresse.
  - Mailversandfehler trotz vorhandener Mailadresse -> ERP-Verantwortlicher wird eingeschaltet.
  - Es wurde keine neue BPMN-XML, Layout-XML oder Zeichnung erzeugt.
- Offene Luecken:
  - Gibt es manuelle Einzelanfragen ausserhalb der Anfrage-Routine?
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Koennen auch manuelle Einzelanfragen ausserhalb der Routine erstellt werden?

### 2026-06-14 - EK-004 manuelle Einzelanfragen bei "nicht Anfragen" geklaert
- Neu bestaetigt:
  - Manuelle Einzelanfragen sind jederzeit moeglich.
  - Sie werden teilweise bei Brokern genutzt.
  - Broker/Kreditoren koennen die Eigenschaft "nicht Anfragen" haben.
  - Fuer diese Kreditoren koennen manuelle Anfragen erfolgen, statt ueber die automatische Anfrage-Routine zu laufen.
- Aktualisiert:
  - `prozessinventur/abteilungen/einkauf/prozesse/EK-004-anfragen-erstellen-versenden.md`
  - `prozessinventur/prozessdefinitionen/einkauf/EK-004-anfragen-erstellen-und-versenden.md`
  - `prozessinventur/regeln/prozessregeln/einkauf/EK-004-regeln.md`
  - `prozessinventur/referenz/glossar.md`
  - `prozessinventur/state/phase_status.json`
- Bewertung:
  - Die bisher offene EK-004-Muss-Frage zu manuellen Einzelanfragen ist beantwortet.
  - Nach aktuellem Stand ist keine zentrale offene EK-004-Muss-Frage mehr bekannt.
  - Es wurde keine neue BPMN-XML, Layout-XML oder Zeichnung erzeugt.
- Offene Luecken:
  - EK-004 muss vor neuer BPMN-Erzeugung gegen Prozess- und Regel-Gate geprueft werden.
  - Folgeprozessfragen zu Angebotserfassung und Angebotsanmahnung liegen bei EK-005/EK-011, nicht in EK-004.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Soll EK-004 jetzt gegen das Prozess- und Regel-Gate fuer eine spaetere BPMN-Erzeugung geprueft werden?

### 2026-06-14 - EK-004 Prozess- und Regel-Gate bestanden
- Geprueft:
  - Prozessdefinition EK-004 gegen Prozess-Gate: Start, Ende, Rollen, Aktivitaeten, Gateways, Varianten/Ausnahmen und Folgeprozesse.
  - Regeldatei EK-004 gegen Regel-Gate: alle entscheidungsrelevanten Regeln mit Regel-ID, Bedingung, Datenbasis, Owner, Ergebnis und Restfragen.
  - BPMN-MD-Notation technisch mit `scripts/bpmn_from_process_md.py --validate-only`.
- Korrektur:
  - Die BPMN-MD-Notation enthielt noch den alten historischen Rahmenbestellungs-Gateway. Dieser wurde entfernt bzw. durch die geklaerte Logik "Anfrage erforderlich?" ersetzt.
  - Die Rolle `ERP-Verantwortlicher` wurde als Lane/Rolle ergaenzt.
  - Manuelle Einzelanfragen bei Kreditoren mit Eigenschaft "nicht Anfragen" wurden als Variante und Regelpfad aufgenommen.
- Ergebnis:
  - Prozess-Gate EK-004: bestanden fuer den aktuellen Arbeitsstand.
  - Regel-Gate EK-004: bestanden fuer entscheidungsrelevante Regeln.
  - BPMN-MD-Notation EK-004: technisch valide.
  - Keine zentrale offene EK-004-Muss-Frage bekannt.
- Wichtig:
  - Es wurde keine neue BPMN-XML, Layout-XML, PDF oder Zeichnung erzeugt.
  - Die vorhandenen EK-004-BPMN-Artefakte bleiben historisch/fachlich ueberholt.
  - Neue BPMN-Erzeugung bleibt freigabepflichtig.
- Aktualisiert:
  - `prozessinventur/abteilungen/einkauf/prozesse/EK-004-anfragen-erstellen-versenden.md`
  - `prozessinventur/prozessdefinitionen/einkauf/EK-004-anfragen-erstellen-und-versenden.md`
  - `prozessinventur/regeln/prozessregeln/einkauf/EK-004-regeln.md`
  - `prozessinventur/state/phase_status.json`
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Soll ich fuer EK-004 jetzt die neue anzeigeunabhaengige BPMN-Modell-XML erzeugen?

### 2026-06-14 - EK-004 BPMN-Modell-XML und Layout-XML 9,5 erzeugt
- Regelklarstellung:
  - Thomas hat klargestellt, dass nach bestandenem Prozess- und Regel-Gate keine zusaetzliche ausdrueckliche Freigabe fuer BPMN-Erzeugung erforderlich ist.
  - Entscheidend ist, dass der Prozess wirklich fertig und geprueft ist.
- Erzeugt:
  - Anzeigeunabhaengige BPMN-Modell-XML: `prozessinventur/bpmn/xml/einkauf/EK-004-anfragen-erstellen-und-versenden.bpmn`
  - Separate BPMN-Layout-XML: `prozessinventur/bpmn/layout_xml/einkauf/EK-004-anfragen-erstellen-und-versenden-layout.bpmn`
  - SVG-Vorschau: `reports/bpmn-optik/EK-004-anfragen-erstellen-und-versenden-layout.gate95.svg`
  - PDF-Ansicht: `prozessinventur/bpmn/zeichnungen/einkauf/EK-004-anfragen-erstellen-und-versenden-layout-95.pdf`
- Geprueft:
  - BPMN-MD-Notation validiert.
  - Modell-XML mit `scripts/validate_bpmn_xml.py` bestanden.
  - Layout-XML mit `scripts/validate_bpmn_xml.py` bestanden.
  - Optikpruefung mit `$bpmn-optik-pruefer` bestanden: 9.6/10, Gate 9,5 erreicht.
- Korrektur:
  - `scripts/optimize_bpmn_layout_xml_95.py` fuer die aktuelle EK-004-Struktur angepasst.
  - Historische Rahmen-Gateway-Logik nicht mehr in der aktuellen XML enthalten.
  - Rollen/Lanes fuer Einkaeufer, Systemroutine und ERP-Verantwortlicher beruecksichtigt.
- Restpunkt:
  - Externer BPMN-Werkzeugimport oder offizielle XSD-Pruefung der aktuellen Layout-XML steht noch aus.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Soll ich als Naechstes den externen BPMN-Werkzeugimport bzw. eine XSD-Konformitaetspruefung fuer EK-004 vorbereiten?

### 2026-06-14 - Projektablauf als BPMN-Zeichnung erstellt
- Anlass:
  - Thomas wollte eine Zeichnung, wie dieses Projekt funktioniert.
- Erzeugt:
  - Prozessdefinition: `prozessinventur/prozessdefinitionen/projekt/PRJ-001-projektablauf-bpmn.md`
  - BPMN-Modell-XML: `prozessinventur/bpmn/xml/projekt/PRJ-001-projektablauf-bpmn.bpmn`
  - BPMN-Layout-XML: `prozessinventur/bpmn/layout_xml/projekt/PRJ-001-projektablauf-bpmn-layout.bpmn`
  - SVG-Vorschau: `reports/bpmn-optik/PRJ-001-projektablauf-bpmn-layout.svg`
  - PDF: `prozessinventur/bpmn/zeichnungen/projekt/PRJ-001-projektablauf-bpmn-layout-95.pdf`
  - Optik-Abschlussbericht: `reports/bpmn-optik/PRJ-001-projektablauf-bpmn-layout.abschluss.md`
- Geprueft:
  - BPMN-MD-Notation validiert.
  - Modell-XML und Layout-XML mit `scripts/validate_bpmn_xml.py` bestanden.
  - Optikpruefung mit `$bpmn-optik-pruefer` bestanden: 9.6/10, Gate 9,5 erreicht.
- Inhalt:
  - Prozessinventur
  - Prozessdefinition und Regelklaerung
  - Prozess- und Regel-Gate
  - anzeigeunabhaengige BPMN-Modell-XML
  - technische XML-Pruefung
  - separate Layout-XML
  - Optikpruefung mit 9,5-Gate
  - PDF/SVG/Berichte
  - Restpunkt Toolimport/XSD
- Restpunkt:
  - Externer BPMN-Werkzeugimport oder offizielle XSD-Pruefung steht aus.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %

### 2026-06-14 - PRJ-001 PDF-Optik nach intensiver Pruefung verbessert
- Anlass:
  - Thomas hat die PDF-Optik kritisch pruefen lassen; Hauptkritik war die schlechte Seitenwirkung als sehr breiter, niedriger Streifen.
- Geaendert:
  - `prozessinventur/bpmn/layout_xml/projekt/PRJ-001-projektablauf-bpmn-layout.bpmn`
  - `scripts/optimize_bpmn_layout_xml_95.py`
  - `scripts/render_bpmn_xml_to_pdf.py`
  - `prozessinventur/bpmn/zeichnungen/projekt/PRJ-001-projektablauf-bpmn-layout-95.pdf`
  - `reports/bpmn-optik/PRJ-001-projektablauf-bpmn-layout.svg`
  - `reports/bpmn-optik/PRJ-001-projektablauf-bpmn-layout.abschluss.md`
- Verbesserung:
  - PRJ-001 auf kompaktere Zwei-Zeilen-Anordnung umgestellt.
  - Diagrammbreite in der statischen Pruefung von ca. 5614 px auf ca. 3494 px reduziert.
  - PDF-Rendering zentriert die Zeichnung jetzt im nutzbaren Seitenbereich.
  - Linker Einstieg und rechter Optikbereich wurden entzerrt.
- Geprueft:
  - Layout-XML mit `scripts/validate_bpmn_xml.py` bestanden.
  - Optikpruefung mit `$bpmn-optik-pruefer` bestanden: 9.6/10, Gate 9,5 erreicht.
- Restpunkt:
  - Einzige Warnung bleibt `large_canvas`; die Zeichnung ist weiterhin breit, aber deutlich besser lesbar als vorher.
- Naechste beste Frage:
  - Was genau tut der ERP-Verantwortliche, wenn der naechtliche Planungslauf fehlgeschlagen ist?

### 2026-06-14 - Alle aktuellen BPMN-Diagramme mit angepasstem Optik-Skill geprueft
- Anlass:
  - Thomas wollte alle Diagramme mit dem angepassten `$bpmn-optik-pruefer` erneut pruefen lassen.
- Geprueft:
  - MW-001 Planungslauf durchfuehren
  - EK-001 Bestellvorschlag generieren
  - EK-002 Bedarfe verteilen
  - EK-003 Einkaufsmenge festlegen
  - EK-004 Anfragen erstellen und versenden
  - PRJ-001 Projektablauf bis BPMN-Zeichnung
- Neue Skill-Wirkung:
  - Die erste Nachpruefung hat gezeigt, dass MW-001, EK-001, EK-002, EK-003 und EK-004 zwar DI-geometrisch bestanden, aber als PDF-Seite zu breite/niedrige Prozessleisten waren.
  - Diese fuenf Diagramme wurden deshalb auf kompaktere Zwei-Zeilen- bzw. hoehenwirksamere Layouts umgestellt.
- Aktualisiert:
  - Layout-XMLs fuer MW-001, EK-001, EK-002, EK-003 und EK-004
  - PDFs und SVG-Vorschauen fuer alle sechs aktuellen Diagramme
  - Gesamtbericht: `reports/bpmn-optik/optikpruefung-alle-diagramme-current-skill-2026-06-14.md`
  - Kontaktvorschau: `reports/bpmn-optik/alle-diagramme-current-skill-contactsheet.png`
- Ergebnis:
  - MW-001: 9.8/10, bestanden
  - EK-001: 9.8/10, bestanden
  - EK-002: 9.8/10, bestanden
  - EK-003: 9.8/10, bestanden
  - EK-004: 10.0/10, bestanden
  - PRJ-001: 9.6/10, bestanden
- Resthinweise:
  - EK-003 hat noch eine leichte Warnung `tight_spacing`.
  - PRJ-001 bleibt mit `large_canvas` breit, erreicht aber weiterhin das Gate.

### 2026-06-14 - Regelabgrenzung Prozess/BPMN vs. Regeldatenbank geschaerft
- Erkenntnis von Thomas:
  - Zu einem Prozess koennen unzaehlige Regeln existieren.
  - Wenn alle Regeln im Prozess oder in BPMN abgebildet wuerden, waeren die Prozesse nicht mehr direkt verstaendlich.
  - In der spaeteren Regeldatenbank darf die Dokumentation bewusst extrem detailliert sein.
- Festlegung:
  - Prozessdefinition und BPMN zeigen Entscheidungspunkte, Rollen, Ablaufwirkung und ggf. Regel-IDs.
  - Die vollstaendige fachliche Detaillogik, Grenzwerte, Ausnahmen, Prioritaeten und Berechnungen gehoeren in die spaetere Regeldatenbank.
  - Das Regel-Gate vor BPMN bedeutet nur, dass die im BPMN sichtbaren Entscheidungen tragfaehig referenziert sind; es bedeutet nicht, dass alle spaeteren Detailregeln vollstaendig erhoben sind.
- Aktualisiert:
  - `AGENTS.md`
  - `CLAUDE.md`
  - `prozessinventur/referenz/phasenmodell.md`
  - `prozessinventur/referenz/bpmn_konventionen.md`

### 2026-06-15 - MW-001 Fehlerfall Planungslauf geklaert
- Neu bestaetigt:
  - Wenn der naechtliche Planungslauf fehlgeschlagen ist, prueft der ERP-Verantwortliche die Ursache.
  - In der Regel laeuft der Planungslauf in der naechsten Nacht wieder.
  - Eine manuelle Ersatzplanung oder ein zwingender manueller Ersatzlauf ist nicht als Regelablauf dokumentiert.
- Aktualisiert:
  - `prozessinventur/abteilungen/einkauf/prozesse/MW-001-planungslauf-durchfuehren.md`
  - `prozessinventur/prozessdefinitionen/einkauf/MW-001-planungslauf-durchfuehren.md`
  - `prozessinventur/regeln/prozessregeln/einkauf/MW-001-regeln.md`
  - `prozessinventur/abteilungen/einkauf/_index.md`
  - `prozessinventur/state/phase_status.json`
  - `prozessinventur/state/inventur_status.json`
- Geprueft:
  - BPMN-MD-Notation MW-001 mit `scripts/bpmn_from_process_md.py --validate-only` bestanden.
  - `phase_status.json` ist gueltiges JSON.
- Bewertung:
  - Die offene MW-001-Frage zum technischen Wiederanlauf ist fuer die Prozessinventur geklaert.
  - Es wurde keine neue BPMN-XML, Layout-XML oder Zeichnung erzeugt.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %

### 2026-06-16 - EK-015 Angebotspreise erfassen BPMN-Zeichnung erzeugt
- Erkenntnis:
  - EK-015 ist fuer das BPMN-Grundmodell ausreichend geklaert.
  - Alle Angebotsruecklaeufe kommen per Mail herein, ausser telefonische Anfragen.
  - Beim Import wird die Anfrage geschlossen; bei manueller Erfassung schliesst die Angebotsbearbeitung die Anfrage.
  - Zusatzbedingungen werden nach Einschaetzung der erfassenden Person weitergegeben; es gibt keine feste Kriterienregel.
  - Bei Importfehlern klaert zuerst der Einkauf bzw. die Angebotsbearbeitung; wenn das nicht klappt, uebernimmt der ERP-Verantwortliche.
- Geaendert / erzeugt:
  - EK-015-Prozessdefinition und EK-015-Regeldatei auf BPMN-Gate-Niveau aktualisiert.
  - Modell-XML erzeugt: `prozessinventur/bpmn/xml/einkauf/EK-015-angebotspreise-erfassen.bpmn`
  - Layout-XML erzeugt und optisch optimiert: `prozessinventur/bpmn/layout_xml/einkauf/EK-015-angebotspreise-erfassen-layout.bpmn`
  - Zeichnungs-PDF erzeugt: `prozessinventur/bpmn/zeichnungen/einkauf/EK-015-angebotspreise-erfassen-layout-95.pdf`
  - Beschreibungs-PDF erzeugt: `prozessinventur/bpmn/beschreibungen/einkauf/EK-015-angebotspreise-erfassen-beschreibung.pdf`
  - Pruefberichte erzeugt unter `reports/md-bpmn-faehigkeitspruefung/`, `reports/regel-gateway-pruefung/` und `reports/bpmn-optik/`.
- Pruefung:
  - MD-BPMN-Faehigkeitspruefung: 9,4/10, freigegeben.
  - Regel- und Gateway-Pruefung: 9,3/10, freigegeben.
  - Modell-XML und Layout-XML mit `scripts/validate_bpmn_xml.py` bestanden.
  - BPMN-Optikpruefung: 9,57/10, Gate 9,5 bestanden.
- Offene Restfrage:
  - In welchem Rhythmus werden alte Anfragen geschlossen?
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Welcher noch nicht fertig gezeichnete Einkaufsprozess soll als Naechstes abgeschlossen werden?

### 2026-06-16 - EK-015 manueller Angebotspfad geschaerft
- Erkenntnis:
  - Angebote koennen auch als PDF-Angebot oder als Mail ohne Excel kommen.
  - Diese Ruecklaeufe koennen nicht importiert werden.
  - PDF-Angebote und Mails ohne Excel laufen direkt in die manuelle Erfassung, nicht in den Importfehlerpfad.
- Geaendert:
  - EK-015-Inventurquelle, Prozessdefinition und Regeldatei aktualisiert.
  - BPMN-Modell-XML, Layout-XML, Zeichnungs-PDF und Beschreibungs-PDF neu erzeugt.
  - Gate-Berichte auf die neue Formulierung `PDF/Mail ohne Excel` angepasst.
- Pruefung:
  - BPMN-MD-Notation validiert.
  - Modell-XML und Layout-XML mit `scripts/validate_bpmn_xml.py` bestanden.
  - BPMN-Optikpruefung bleibt bestanden: 9,57/10.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %

### 2026-06-16 - EK-015 Angebotspreise erfassen weiter geklaert
- Erkenntnis:
  - Alle Angebote kommen per Mail herein, ausser bei telefonischen Anfragen.
  - Sobald die Anfrage geschlossen ist, ist die Angebotspreis-Erfassung fachlich abgeschlossen.
  - Die Anfrage wird durch die Angebotsbearbeitung geschlossen.
  - Alte Anfragen werden regelmaessig geschlossen.
  - Bei telefonischen Anfragen wird der Preis in die Preisdatenbank eingetragen.
  - Bei Importfehlern versucht zuerst der Einkauf bzw. die Angebotsbearbeitung das Problem zu loesen; wenn das nicht klappt, uebernimmt der ERP-Verantwortliche.
  - Beim Import wird die Anfrage geschlossen.
  - Fuer Zusatzbedingungen gibt es keine festen Kriterien; die Person, die Angebote eintraegt, entscheidet nach Einschaetzung ueber Weiterleitung.
- Geaendert:
  - EK-015-Inventurquelle aktualisiert.
  - EK-015-Prozessdefinition vom Platzhalter in einen fachlichen Zwischenstand ueberfuehrt.
  - EK-015-Regeldatei mit bestaetigten und vorlaeufigen Regeln ergaenzt.
- Noch nicht BPMN-bereit:
  - EK-015 fuer BPMN-Gate und Zeichnung vorbereiten.
  - Welche Zusatzbedingungen gelten als ungewoehnlich?
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %

### 2026-06-16 - EK-011 Angebots-Anmahnungen Optikfreigabe nachgeholt
- Erkenntnis:
  - EK-011 war fachlich BPMN-bereit, aber im alten Stand wegen fehlendem Optik-Skill als blockiert dokumentiert.
  - Die vorhandene Zeichnung war zu breit und wurde kompakter angeordnet.
- Geaendert / erzeugt:
  - Layoutvorlage in `scripts/optimize_bpmn_layout_xml_95.py` fuer EK-011 aktualisiert.
  - Layout-XML, SVG-Vorschau und Zeichnungs-PDF fuer EK-011 neu erzeugt.
  - Optik-Abschlussbericht erzeugt: `reports/bpmn-optik/EK-011-angebots-anmahnungen-versenden.abschluss.md`
  - Prozessdefinitionsindex fuer EK-008, EK-009 und EK-011 an die vorhandenen bestandenen Artefakte angepasst.
- Pruefung:
  - EK-011 Layout-XML mit `scripts/validate_bpmn_xml.py` bestanden.
  - BPMN-Optikpruefung nach `$bpmn-optik-pruefer`: 9,75/10, Gate 9,5 bestanden.
  - Resthinweis: leichter Ruecksprung f16, nicht sperrend.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Welche Detailregeln nutzt der Planungslauf fuer die stueckgenaue Berechnung?

### 2026-06-15 - Detailregeldatenbank nach allen Zeichnungen
- Erkenntnis von Thomas:
  - Die Regeln sollen nach Erstellung aller vorgesehenen Zeichnungen detailliert in die Regeldatenbank eingetragen werden.
- Festlegung:
  - Vor BPMN/Zeichnung reicht das Mindestniveau fuer sichtbare Entscheidungen: Regel-ID, Bedingung, Datenbasis, Owner, Ergebnis im Prozess und offene Restfragen.
  - Detailregeln, Grenzwerte, Berechnungsformeln, Prioritaetslogiken und seltene Spezialfaelle werden gesammelt, aber erst nach den Zeichnungen detailliert in der Regeldatenbank ausgearbeitet.
  - Prozessdefinition und BPMN bleiben dadurch verstaendlich und werden nicht durch Regeldetailtiefe blockiert.
- Aktualisiert:
  - `AGENTS.md`
  - `CLAUDE.md`
  - `prozessinventur/referenz/phasenmodell.md`
  - `prozessinventur/referenz/bpmn_konventionen.md`
  - `prozessinventur/state/phase_status.json`
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Welche Zeichnung soll als Naechstes nach Prozess- und Regel-Gate erstellt oder technisch nachgeprueft werden?

### 2026-06-15 - BPMN-Toolimport fuer aktuelle Modell- und Layout-XMLs bestanden
- Anlass:
  - Der offene technische Restpunkt "externer BPMN-Werkzeugimport oder XSD-Pruefung" sollte fuer die aktuellen Zeichnungen nachgeholt werden.
- Geprueft mit:
  - `bpmn-moddle`, temporaer unter `%TEMP%/prozessliste-bpmn-moddle-check`
- Gepruefte Modell-XMLs:
  - MW-001
  - EK-001
  - EK-002
  - EK-003
  - EK-004
  - PRJ-001
- Gepruefte Layout-XMLs:
  - MW-001
  - EK-001
  - EK-002
  - EK-003
  - EK-004
  - PRJ-001
- Ergebnis:
  - Alle 12 XML-Dateien importieren erfolgreich.
  - 0 Warnungen in allen Importen.
  - Modell-XMLs enthalten je 1 Prozess und kein Diagramm.
  - Layout-XMLs enthalten je 1 Prozess und 1 Diagramm.
- Aktualisiert:
  - `reports/bpmn-optik/toolimport-bpmn-moddle-2026-06-15.md`
  - Prozessdefinitionsstatus fuer MW-001, EK-001, EK-002, EK-003, EK-004 und PRJ-001
  - `prozessinventur/prozessdefinitionen/einkauf/_index.md`
  - `prozessinventur/state/phase_status.json`
- Bewertung:
  - Der technische Toolimport-Restpunkt ist fuer die aktuellen Modell- und Layout-XMLs erledigt.
  - Fachliche Pruefungen bleiben dort offen, wo sie in den Prozessdefinitionen als fachlich offen markiert sind.
  - Die Detailregeldatenbank wird weiterhin erst nach Erstellung aller vorgesehenen Zeichnungen ausgearbeitet.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Soll als naechstes EK-005 "Angebote auswerten und Lieferant auswaehlen" zur naechsten Zeichnung vorbereitet werden?

### 2026-06-15 - EK-005 Prozessdefinition und Modell-XML vorbereitet
- Bearbeitet:
  - EK-005 "Angebote auswerten und Lieferant auswaehlen" aus der Inventurquelle in eine BPMN-faehige Prozessdefinition ueberfuehrt.
  - Regeldatei EK-005 auf Mindestniveau fuer sichtbare BPMN-Entscheidungen gefuellt.
- Inhaltliche Abgrenzung:
  - Start: Angebote sind auswertbar bzw. in der Preisdatenbank verfuegbar.
  - Ende: Lieferant und Menge sind festgelegt; EK-006 kann starten.
  - Ausserhalb: Anfrageerstellung, Angebotspreisimport, Bestellung, Detailregeldatenbank.
- Geprueft:
  - BPMN-MD-Notation EK-005 bestanden.
  - Modell-XML erzeugt: `prozessinventur/bpmn/xml/einkauf/EK-005-angebote-auswerten-und-lieferant-auswaehlen.bpmn`
  - Projekt-BPMN-Pruefung mit `scripts/validate_bpmn_xml.py` bestanden.
  - BPMN-Toolimport Modell-XML mit `bpmn-moddle` bestanden: 0 Warnungen, 1 Prozess, 0 Diagramme.
- Noch offen:
  - Layout-XML, Optikpruefung und PDF-Zeichnung fuer EK-005.
  - Konkretes Validierungsbeispiel fuer EK-005.
  - Detailregeldatenbank nach Erstellung aller vorgesehenen Zeichnungen.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Soll EK-005 als naechstes als Layout-XML/PDF-Zeichnung ausgearbeitet werden oder soll zuerst EK-006 "Bestellung erzeugen und ausloesen" vorbereitet werden?

### 2026-06-15 - EK-005 Zeichnung erstellt und Optik-Gate bestanden
- Erzeugt:
  - Layout-XML: `prozessinventur/bpmn/layout_xml/einkauf/EK-005-angebote-auswerten-und-lieferant-auswaehlen-layout.bpmn`
  - SVG-Vorschau: `reports/bpmn-optik/EK-005-angebote-auswerten-und-lieferant-auswaehlen-layout.svg`
  - PDF-Zeichnung: `prozessinventur/bpmn/zeichnungen/einkauf/EK-005-angebote-auswerten-und-lieferant-auswaehlen-layout-95.pdf`
  - Optikbericht: `reports/bpmn-optik/EK-005-angebote-auswerten-und-lieferant-auswaehlen-layout.visual.md`
  - Optik-Abschlussbericht: `reports/bpmn-optik/EK-005-angebote-auswerten-und-lieferant-auswaehlen-layout.abschluss.md`
- Geprueft:
  - Layout-XML mit `scripts/validate_bpmn_xml.py` bestanden.
  - Optikpruefung mit `$bpmn-optik-pruefer` bestanden: 9.6/10, Gate 9,5 erreicht.
  - BPMN-Toolimport mit `bpmn-moddle` bestanden: Modell-XML 0 Warnungen, Layout-XML 0 Warnungen.
- Korrekturen:
  - `scripts/optimize_bpmn_layout_xml_95.py` um EK-005-Layout erweitert.
  - Kanten f3, f7, f10 und f18 nachkorrigiert, damit Pfeile den sichtbaren Symbolrand treffen und Linien nicht durch Aufgaben laufen.
- Resthinweise:
  - Warnung `large_canvas` bleibt, Score liegt trotzdem ueber Gate.
  - Fachliche Beispielvalidierung fuer EK-005 bleibt offen.
  - Detailregeldatenbank bleibt nachgelagert.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Soll ich mit EK-006 "Bestellung erzeugen und ausloesen" als naechster Prozessdefinition weitermachen?

### 2026-06-15 - EK-006 Prozessdefinition und Modell-XML vorbereitet
- Bearbeitet:
  - EK-006 "Bestellung erzeugen und ausloesen" aus der Inventurquelle in eine BPMN-faehige Prozessdefinition ueberfuehrt.
  - Regeldatei EK-006 auf Mindestniveau fuer sichtbare BPMN-Entscheidungen gefuellt.
- Inhaltliche Abgrenzung:
  - Start: Lieferant und Menge sind aus EK-005 festgelegt.
  - Ende: Bestellung ist per Mail an Lieferant versendet oder wartet auf GL-Freigabe.
  - Ausserhalb: Auftragsbestaetigung, Terminverfolgung, Detailregeldatenbank.
- Geprueft:
  - BPMN-MD-Notation EK-006 bestanden.
  - Modell-XML erzeugt: `prozessinventur/bpmn/xml/einkauf/EK-006-bestellung-erzeugen-und-ausloesen.bpmn`
  - Projekt-BPMN-Pruefung mit `scripts/validate_bpmn_xml.py` bestanden.
  - BPMN-Toolimport Modell-XML mit `bpmn-moddle` bestanden: 0 Warnungen, 1 Prozess, 0 Diagramme.
- Noch offen:
  - Layout-XML, Optikpruefung und PDF-Zeichnung fuer EK-006.
  - Grund fuer ueberwiegend manuelle Anlage statt Erzeugung aus Bestellvorschlag bleibt vertiefungsrelevant.
  - Konkretes Validierungsbeispiel fuer EK-006.
  - Detailregeldatenbank nach Erstellung aller vorgesehenen Zeichnungen.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Soll EK-006 als naechstes als Layout-XML/PDF-Zeichnung ausgearbeitet werden oder soll zuerst EK-007 "Sonderbestellung durchfuehren" vorbereitet werden?

### 2026-06-15 - EK-006 Zeichnung erstellt und Optik-Gate bestanden
- Erzeugt:
  - Layout-XML: `prozessinventur/bpmn/layout_xml/einkauf/EK-006-bestellung-erzeugen-und-ausloesen-layout.bpmn`
  - SVG-Vorschau: `reports/bpmn-optik/EK-006-bestellung-erzeugen-und-ausloesen-layout.svg`
  - PDF-Zeichnung: `prozessinventur/bpmn/zeichnungen/einkauf/EK-006-bestellung-erzeugen-und-ausloesen-layout-95.pdf`
  - Optikbericht: `reports/bpmn-optik/EK-006-bestellung-erzeugen-und-ausloesen-layout.visual.md`
  - Optik-Abschlussbericht: `reports/bpmn-optik/EK-006-bestellung-erzeugen-und-ausloesen-layout.abschluss.md`
- Geprueft:
  - Layout-XML mit `scripts/validate_bpmn_xml.py` bestanden.
  - Optikpruefung mit `$bpmn-optik-pruefer` bestanden: 9.6/10, Gate 9,5 erreicht.
  - BPMN-Toolimport mit `bpmn-moddle` bestanden: Modell-XML 0 Warnungen, Layout-XML 0 Warnungen.
- Korrekturen:
  - `scripts/optimize_bpmn_layout_xml_95.py` um EK-006-Layout erweitert.
  - GL-Freigabepfad separat angeordnet.
  - Kanten f4, f5 und f18 nachkorrigiert, damit Pfeile den sichtbaren Symbolrand treffen und nicht durch Ereignisse laufen.
- Resthinweise:
  - Warnung `large_canvas` bleibt, Score liegt trotzdem ueber Gate.
  - Fachliche Beispielvalidierung fuer EK-006 bleibt offen.
  - Detailregeldatenbank bleibt nachgelagert.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Soll ich mit EK-007 "Sonderbestellung durchfuehren" als naechster Prozessdefinition weitermachen?

### 2026-06-15 - Beschreibungs-PDF je Zeichnung als Pflichtartefakt festgelegt
- Erkenntnis von Thomas:
  - Jede Zeichnung soll mithilfe der Prozessdefinitions-MD ein separates PDF mit sorgfaeltiger Prozessbeschreibung inklusive Zeichnung erhalten.
- Festlegung:
  - Fuer jede freizugebende Zeichnung wird zusaetzlich ein Beschreibungs-PDF erzeugt.
  - Quelle ist die jeweilige Prozessdefinitions-MD; die gepruefte Zeichnungs-PDF wird im Beschreibungs-PDF mitgefuehrt.
  - Mindestinhalt: Prozess-ID/name, Zweck, Start/Ende, Vor-/Folgeprozess, Rollen/Lanes, wesentliche Aktivitaeten, Gateways/Entscheidungen mit Regelverweisen, Varianten/Ausnahmen, offene Restfragen, technische Pruefstaende und Zeichnung.
  - Ablage: `prozessinventur/bpmn/beschreibungen/<abteilung>/`.
  - Das Beschreibungs-PDF ersetzt nicht die spaetere Detailregeldatenbank.
- Nachgeholt fuer bestehende Zeichnungen:
  - `prozessinventur/bpmn/beschreibungen/einkauf/MW-001-planungslauf-durchfuehren-beschreibung.pdf`
  - `prozessinventur/bpmn/beschreibungen/einkauf/EK-001-bestellvorschlag-generieren-beschreibung.pdf`
  - `prozessinventur/bpmn/beschreibungen/einkauf/EK-002-bedarfe-verteilen-beschreibung.pdf`
  - `prozessinventur/bpmn/beschreibungen/einkauf/EK-003-einkaufsmenge-festlegen-beschreibung.pdf`
  - `prozessinventur/bpmn/beschreibungen/einkauf/EK-004-anfragen-erstellen-und-versenden-beschreibung.pdf`
  - `prozessinventur/bpmn/beschreibungen/einkauf/EK-005-angebote-auswerten-und-lieferant-auswaehlen-beschreibung.pdf`
  - `prozessinventur/bpmn/beschreibungen/einkauf/EK-006-bestellung-erzeugen-und-ausloesen-beschreibung.pdf`
  - `prozessinventur/bpmn/beschreibungen/projekt/PRJ-001-projektablauf-bpmn-beschreibung.pdf`
- Aktualisiert:
  - `AGENTS.md`
  - `CLAUDE.md`
  - `prozessinventur/referenz/phasenmodell.md`
  - `prozessinventur/referenz/bpmn_konventionen.md`
  - `prozessinventur/state/phase_status.json`
  - `scripts/generate_bpmn_description_pdf.py`
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Soll ich mit EK-007 "Sonderbestellung durchfuehren" als naechster Prozessdefinition weitermachen?

### 2026-06-15 - Beschreibungs-PDFs fachlich als Schritt-fuer-Schritt-Dokumentation geschaerft
- Anlass:
  - Thomas hat die erste PDF-Fassung abgelehnt, weil sie den Prozess nicht ausreichend fuer Dritte erklaert hat.
- Festlegung:
  - Ein Beschreibungs-PDF darf keine reine MD- oder Tabellenzusammenfassung sein.
  - Pflicht ist eine fachliche Schritt-fuer-Schritt-Beschreibung in normaler Sprache.
  - Je Schritt muss erkennbar sein: wer handelt, was fachlich passiert, welche Eingabe genutzt wird, welches Ergebnis entsteht und welcher Folgeschritt oder welche Entscheidung daraus entsteht.
  - Entscheidungen muessen mit ihren moeglichen Ausgaengen und Regelverweisen so beschrieben werden, dass ein fachkundiger Dritter den Ablauf ohne Interviewkontext versteht.
- Umgesetzt:
  - `scripts/generate_bpmn_description_pdf.py` erzeugt jetzt aus der BPMN-MD-Notation einen Abschnitt `Schritt-fuer-Schritt-Ablauf`.
  - Interne BPMN-Ziel-IDs in Entscheidungsausgaengen werden durch lesbare Zielnamen ersetzt.
  - Aktivitaeten zeigen Input, Output, Rolle und Regelverweise deutlicher.
  - Alle bisher vorhandenen Beschreibungs-PDFs wurden neu erzeugt.
- Aktualisiert:
  - `AGENTS.md`
  - `CLAUDE.md`
  - `prozessinventur/referenz/phasenmodell.md`
  - `prozessinventur/referenz/bpmn_konventionen.md`
  - `prozessinventur/state/phase_status.json`
  - `scripts/generate_bpmn_description_pdf.py`
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Soll ich mit EK-007 "Sonderbestellung durchfuehren" als naechster Prozessdefinition weitermachen?

### 2026-06-15 - EK-005 Feld "Menge in Anfrage" und Drilldown geklaert
- Neu bestaetigt:
  - Im Bestellvorschlag gibt es das Feld "Menge in Anfrage".
  - Ueber dieses Feld gibt es einen Drilldown auf alle offenen Anfragen.
  - Der Einkaeufer schaut im Drilldown, fuer welche Lieferanten Angebote fehlen.
  - Danach entscheidet der Einkaeufer, ob er auf fehlende Angebote warten muss oder ob angemahnt werden muss.
- Fachliche Auswirkung:
  - Der Anfang von EK-005 ist nicht nur "Angebote sind auswertbar".
  - Vor der eigentlichen Angebotsauswertung steht die Pruefung des Feldes "Menge in Anfrage" und der offenen Anfragen je Lieferant.
  - Die vorhandene EK-005-Zeichnung bildet diesen fachlich wichtigen Einstieg noch nicht ab und gilt daher als fachlich ueberholt.
- Aktualisiert:
  - `prozessinventur/abteilungen/einkauf/prozesse/EK-005-angebote-auswerten-lieferant-waehlen.md`
  - `prozessinventur/prozessdefinitionen/einkauf/EK-005-angebote-auswerten-und-lieferant-auswaehlen.md`
  - `prozessinventur/regeln/prozessregeln/einkauf/EK-005-regeln.md`
  - `prozessinventur/prozessdefinitionen/einkauf/_index.md`
  - `prozessinventur/referenz/glossar.md`
  - `prozessinventur/state/phase_status.json`
- Geprueft:
  - BPMN-MD-Notation EK-005 mit `scripts/bpmn_from_process_md.py --validate-only` bestanden.
  - `phase_status.json` ist gueltiges JSON.
- Noch offen:
  - EK-005 muss nach der fachlichen Aenderung erneut gegen Prozess- und Regel-Gate geprueft werden.
  - Danach muessen Modell-XML, Layout-XML, Zeichnung und Beschreibungs-PDF neu erzeugt werden.
  - Kriterien fuer Warten vs. Anmahnen gehoeren spaeter detailliert in die Regeldatenbank.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Soll ich EK-005 jetzt nach der Aenderung neu als Zeichnung erzeugen und die alte Zeichnung ersetzen?

### 2026-06-15 - EK-005 Zeichnung und Beschreibung nach Drilldown-Klaerung neu erzeugt
- Anlass:
  - Die vorhandene EK-005-Zeichnung war nach der fachlichen Klaerung zu `Menge in Anfrage` ueberholt.
- Neu erzeugt:
  - Modell-XML: `prozessinventur/bpmn/xml/einkauf/EK-005-angebote-auswerten-und-lieferant-auswaehlen.bpmn`
  - Layout-XML: `prozessinventur/bpmn/layout_xml/einkauf/EK-005-angebote-auswerten-und-lieferant-auswaehlen-layout.bpmn`
  - SVG-Vorschau: `reports/bpmn-optik/EK-005-angebote-auswerten-und-lieferant-auswaehlen-layout.svg`
  - PDF-Zeichnung: `prozessinventur/bpmn/zeichnungen/einkauf/EK-005-angebote-auswerten-und-lieferant-auswaehlen-layout-95.pdf`
  - Beschreibungs-PDF: `prozessinventur/bpmn/beschreibungen/einkauf/EK-005-angebote-auswerten-und-lieferant-auswaehlen-beschreibung.pdf`
  - Optik-Abschlussbericht: `reports/bpmn-optik/EK-005-angebote-auswerten-und-lieferant-auswaehlen-layout.abschluss.md`
- Geprueft:
  - BPMN-MD-Notation EK-005 bestanden.
  - Modell-XML und Layout-XML mit `scripts/validate_bpmn_xml.py` bestanden.
  - Optikpruefung mit `$bpmn-optik-pruefer` bestanden: 9.6/10, Gate 9,5 erreicht.
  - BPMN-Toolimport mit `bpmn-moddle` bestanden: Modell-XML 0 Warnungen, Layout-XML 0 Warnungen.
  - Beschreibungs-PDF enthaelt die neue Schritt-fuer-Schritt-Beschreibung inklusive `Menge in Anfrage` und Drilldown.
- Resthinweise:
  - Warnung `large_canvas` bleibt, Score liegt trotzdem ueber Gate.
  - Detailkriterien fuer Warten vs. Anmahnen werden spaeter in der Regeldatenbank ausgearbeitet.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Soll ich mit EK-007 "Sonderbestellung durchfuehren" als naechster Prozessdefinition weitermachen?

### 2026-06-15 - EK-007 Prozessdefinition, Zeichnung und Beschreibung erstellt
- Bearbeitet:
  - EK-007 "Sonderbestellung durchfuehren" aus der Inventurquelle in eine BPMN-faehige Prozessdefinition ueberfuehrt.
  - Regeldatei EK-007 auf Mindestniveau fuer sichtbare BPMN-Entscheidungen gefuellt.
- Inhaltliche Abgrenzung:
  - Start: Vollstaendig genehmigte CWA-Bedarfsmeldung erreicht Kollegin 3 im Einkauf.
  - Ende: Sonderbestellung ist versendet und CWA-Workflow beendet oder Bedarfsmeldung wartet auf Klaerung.
  - Ausserhalb: vorgelagerter CWA-Antrag und Genehmigungsworkflow, Wareneingang, AB-Pflege, Lieferanmahnung, Detailregeldatenbank.
- Erzeugt:
  - Modell-XML: `prozessinventur/bpmn/xml/einkauf/EK-007-sonderbestellung-durchfuehren.bpmn`
  - Layout-XML: `prozessinventur/bpmn/layout_xml/einkauf/EK-007-sonderbestellung-durchfuehren-layout.bpmn`
  - SVG-Vorschau: `reports/bpmn-optik/EK-007-sonderbestellung-durchfuehren-layout.svg`
  - PDF-Zeichnung: `prozessinventur/bpmn/zeichnungen/einkauf/EK-007-sonderbestellung-durchfuehren-layout-95.pdf`
  - Beschreibungs-PDF: `prozessinventur/bpmn/beschreibungen/einkauf/EK-007-sonderbestellung-durchfuehren-beschreibung.pdf`
  - Optik-Abschlussbericht: `reports/bpmn-optik/EK-007-sonderbestellung-durchfuehren-layout.abschluss.md`
  - Toolimport-Bericht: `reports/bpmn-optik/toolimport-bpmn-moddle-EK-007-2026-06-15.md`
- Geprueft:
  - BPMN-MD-Notation EK-007 bestanden.
  - Modell-XML und Layout-XML mit `scripts/validate_bpmn_xml.py` bestanden.
  - Optikpruefung mit `$bpmn-optik-pruefer` bestanden: 10.0/10, Gate 9,5 erreicht.
  - BPMN-Toolimport mit `bpmn-moddle` bestanden: Modell-XML 0 Warnungen, Layout-XML 0 Warnungen.
  - Beschreibungs-PDF mit `pypdfium2` gerendert; Statusseite nach Korrektur sauber.
- Resthinweise:
  - Fachliche Beispielvalidierung fuer EK-007 bleibt offen.
  - Versandweg der Sonderbestellung ist noch vertiefungsrelevant.
  - Detailregeldatenbank bleibt nachgelagert.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Soll ich mit EK-008 "Auftragsbestaetigung pflegen" als naechster Prozessdefinition weitermachen?

### 2026-06-15 - EK-008 Prozessdefinition, Zeichnung und Beschreibung erstellt
- Bearbeitet:
  - EK-008 "Auftragsbestaetigung pflegen" aus der Inventurquelle in eine BPMN-faehige Prozessdefinition ueberfuehrt.
  - Regeldatei EK-008 auf Mindestniveau fuer sichtbare BPMN-Entscheidungen gefuellt.
- Inhaltliche Abgrenzung:
  - Start: Auftragsbestaetigung des Lieferanten geht per Mail ein.
  - Ende: AB ist in Navision gepflegt; oder Bestellung ist angepasst; oder Bestellung ist storniert; oder Klaerung mit Lieferant laeuft.
  - Ausserhalb: AB-Anmahnung EK-009, Lieferanmahnung EK-010, Detailregeldatenbank zur Bewertung von Preis-, Mengen- und Terminabweichungen.
- Modellierte Entscheidungen:
  - AB relevant abweichend?
  - Nur Terminabweichung?
  - Reservierung betroffen?
  - Folgehandlung des Einkaeufers: Anpassung, Storno oder Klaerung.
- Erzeugt:
  - Modell-XML: `prozessinventur/bpmn/xml/einkauf/EK-008-auftragsbestaetigung-pflegen.bpmn`
  - Layout-XML: `prozessinventur/bpmn/layout_xml/einkauf/EK-008-auftragsbestaetigung-pflegen-layout.bpmn`
  - SVG-Vorschau: `reports/bpmn-optik/EK-008-auftragsbestaetigung-pflegen-layout.svg`
  - PDF-Zeichnung: `prozessinventur/bpmn/zeichnungen/einkauf/EK-008-auftragsbestaetigung-pflegen-layout-95.pdf`
  - Beschreibungs-PDF: `prozessinventur/bpmn/beschreibungen/einkauf/EK-008-auftragsbestaetigung-pflegen-beschreibung.pdf`
  - Optik-Abschlussbericht: `reports/bpmn-optik/EK-008-auftragsbestaetigung-pflegen-layout.abschluss.md`
  - Toolimport-Bericht: `reports/bpmn-optik/toolimport-bpmn-moddle-EK-008-2026-06-15.md`
- Geprueft:
  - Modell-XML und Layout-XML mit `scripts/validate_bpmn_xml.py` bestanden.
  - `$bpmn-optik-pruefer` bestanden: 10.0/10, Gate 9,5 erreicht.
  - Gerenderte PDF-Zeichnung visuell kontrolliert.
  - BPMN-Toolimport mit `bpmn-moddle` bestanden: Modell-XML 0 Warnungen, Layout-XML 0 Warnungen.
- Resthinweise:
  - Konkretes AB-Beispiel fuer Validierung bleibt offen.
  - Detailregeln zur Bewertung von Preis-, Mengen- und Terminabweichungen bleiben fuer die spaetere Regeldatenbank.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Soll ich mit EK-009 "AB-Anmahnungen" als naechster Prozessdefinition weitermachen?

### 2026-06-15 - EK-008 Reservierungslogik korrigiert
- Anlass:
  - Thomas hat die Informationslogik bei AB-Abweichungen praezisiert.
- Erkenntnis:
  - Wenn Preis, Menge oder Termin abweicht, wird geprueft, ob eine Reservierung betroffen ist.
  - Wenn eine Reservierung betroffen ist, wird bei Fertigungsauftraegen der Produktionsleiter informiert.
  - Wenn eine Reservierung betroffen ist, wird bei Verkaufsauftraegen der Projektleiter informiert.
  - In beiden Reservierungsfaellen wird zusaetzlich der Einkaeufer informiert.
  - Wenn Preis, Menge oder Termin abweicht, ohne dass eine Reservierung betroffen ist, wird der Einkaeufer informiert.
- Geaendert:
  - EK-008-Inventurquelle, Prozessdefinition und Regeln REG-EK-008-004/005 aktualisiert.
  - Gateway `Nur Terminabweichung?` entfernt.
  - Gateway `Reservierung betroffen?` als zentraler Abzweig fuer alle Preis-, Mengen- oder Terminabweichungen gesetzt.
  - BPMN-Layout, XML, PDF-Zeichnung und Beschreibungs-PDF neu erzeugt.
- Geprueft:
  - Modell-XML und Layout-XML mit `scripts/validate_bpmn_xml.py` bestanden.
  - `$bpmn-optik-pruefer` bestanden: 10.0/10, Gate 9,5 erreicht.
  - Gerenderte Zeichnung visuell kontrolliert; neuer Informationsweg ist sichtbar.
  - BPMN-Toolimport mit `bpmn-moddle` erneut bestanden: Modell-XML 0 Warnungen, Layout-XML 0 Warnungen.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Soll ich mit EK-009 "AB-Anmahnungen" als naechster Prozessdefinition weitermachen?

### 2026-06-15 - EK-007 Rolle Versand korrigiert
- Anlass:
  - Thomas hat klargestellt: Das Senden der Sonderbestellung ist keine Systemroutine. Das Senden wird vom Einkauf initiiert.
- Geaendert:
  - EK-007-Prozessdefinition korrigiert: `Sonderbestellung senden` liegt in der Lane `Einkaeuferin Sonderbestellungen`.
  - Systemroutine-Lane aus EK-007 entfernt.
  - Antragsteller/Fachbereich als Rueckfrageempfaenger dokumentiert, aber nicht mehr als eigene BPMN-Lane im kompakten Arbeitsstand gefuehrt.
  - Regel REG-EK-007-007 angepasst: Owner ist `Einkaeuferin Sonderbestellungen`; Versandwerkzeug bleibt vertiefungsrelevant.
  - Inventurquelle EK-007 um die fachliche Klarstellung zum durch Einkauf initiierten Versand ergaenzt.
- Neu erzeugt:
  - Modell-XML, Layout-XML, SVG-Vorschau, PDF-Zeichnung und Beschreibungs-PDF fuer EK-007.
- Geprueft:
  - Modell-XML und Layout-XML mit `scripts/validate_bpmn_xml.py` bestanden.
  - `$bpmn-optik-pruefer` bestanden: 9.75/10, Gate 9,5 erreicht.
  - Gerenderte PDF-Seite visuell kontrolliert; keine Systemroutine-Lane mehr sichtbar.
  - BPMN-Toolimport mit `bpmn-moddle` erneut bestanden: Modell-XML 0 Warnungen, Layout-XML 0 Warnungen.
- Resthinweise:
  - Eine akzeptierte Warnung `backtracking_edge` fuer f10 bleibt wegen der kompakten mehrzeiligen Fuehrung.
  - Versandwerkzeug bleibt offen; die fachliche Ausloesung durch Einkauf ist geklaert.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Welches Werkzeug nutzt der Einkauf konkret fuer den Versand der Sonderbestellung nach Anlage in Navision?

### 2026-06-15 - EK-007 Versandweg Sonderbestellung geklaert
- Erkenntnis:
  - Der Einkauf sendet die Sonderbestellung per Navision-Mailroutine oder als Webbestellung.
  - Das Senden bleibt eine durch Einkauf initiierte Handlung; es ist keine Systemroutine-Lane.
- Geaendert:
  - EK-007-Inventurquelle, Prozessdefinition und Regel REG-EK-007-007 aktualisiert.
  - Varianten `Versand per Navision-Mailroutine` und `Versand als Webbestellung` in der Prozessdefinition ergaenzt.
  - Offene Frage zum Versandwerkzeug geschlossen; offen bleibt nur das Auswahlkriterium Mailroutine vs. Webbestellung fuer spaetere Detailregeln.
  - Modell-XML, Layout-XML, SVG, PDF-Zeichnung und Beschreibungs-PDF neu erzeugt.
- Geprueft:
  - Modell-XML und Layout-XML mit `scripts/validate_bpmn_xml.py` bestanden.
  - `$bpmn-optik-pruefer` bestanden: 9.75/10, Gate 9,5 erreicht.
  - BPMN-Toolimport mit `bpmn-moddle` erneut bestanden: Modell-XML 0 Warnungen, Layout-XML 0 Warnungen.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Was passiert operativ, wenn ein Lieferant nicht in Navision verwendbar ist und EK-022 erst angestossen werden muss?

### 2026-06-15 - EK-007 Lieferantenpfad geklaert
- Erkenntnis:
  - Wenn der Lieferant bei einer Sonderbestellung nicht vorhanden oder nicht verwendbar ist, wird der Lieferant angelegt.
  - Danach wird die Sonderbestellung fortgesetzt.
- Geaendert:
  - EK-007-Inventurquelle, Prozessdefinition und Regel REG-EK-007-004 aktualisiert.
  - BPMN-Schritt `Lieferant klaeren oder Anlage anstossen` in `Lieferant anlegen` praezisiert.
  - Offene Frage zum nicht vorhandenen oder nicht verwendbaren Lieferanten geschlossen.
  - Modell-XML, Layout-XML, SVG, PDF-Zeichnung und Beschreibungs-PDF neu erzeugt.
- Geprueft:
  - Modell-XML und Layout-XML mit `scripts/validate_bpmn_xml.py` bestanden.
  - `$bpmn-optik-pruefer` bestanden: 9.75/10, Gate 9,5 erreicht.
  - Gerenderte Zeichnung visuell geprueft; der Schritt `Lieferant anlegen` ist lesbar.
  - BPMN-Toolimport mit `bpmn-moddle` erneut bestanden: Modell-XML 0 Warnungen, Layout-XML 0 Warnungen.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Was passiert bei unvollstaendiger oder nicht bestellfaehiger CWA-Bedarfsmeldung konkret: Rueckfrage per CWA, Mail, Telefon oder anderer Weg?

### 2026-06-15 - EK-007 Abbruchpfad bei nicht bestellfaehiger Bedarfsmeldung geklaert
- Erkenntnis:
  - Wenn die CWA-Bedarfsmeldung unvollstaendig oder nicht bestellfaehig ist, wird der Vorgang abgebrochen und beendet.
  - Der Artikel muss danach neu beantragt werden.
- Geaendert:
  - EK-007-Inventurquelle, Prozessdefinition und Regel REG-EK-007-003 aktualisiert.
  - BPMN-Schritt `Klaerung beim Antragsteller anstossen` in `CWA-Vorgang abbrechen und beenden` geaendert.
  - Endereignis `Bedarfsmeldung wartet auf Klaerung` in `Vorgang beendet - Artikel neu beantragen` geaendert.
  - Modell-XML, Layout-XML, SVG, PDF-Zeichnung und Beschreibungs-PDF neu erzeugt.
- Geprueft:
  - Modell-XML und Layout-XML mit `scripts/validate_bpmn_xml.py` bestanden.
  - `$bpmn-optik-pruefer` bestanden: 9.75/10, Gate 9,5 erreicht.
  - Gerenderte Zeichnung visuell geprueft; Abbruchpfad und Neuantrag sind lesbar.
  - BPMN-Toolimport mit `bpmn-moddle` erneut bestanden: Modell-XML 0 Warnungen, Layout-XML 0 Warnungen.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Soll EK-007 damit als fachlich ausreichend fuer den aktuellen BPMN-Arbeitsstand gelten, oder soll noch ein konkreter Referenzfall aufgenommen werden?

### 2026-06-15 - BPMN-Optikpruefer aktualisiert
- Anlass:
  - Die EK-007-Nacharbeit hat gezeigt, dass eine statisch bestandene BPMN-DI-Pruefung nicht ausreicht, wenn die gerenderte PDF-Seite schlecht lesbar ist oder Lanes fachlich irrefuehrend wirken.
- Geaendert:
  - `$bpmn-optik-pruefer` verbindlicher formuliert: gerenderte PDF-/PNG-/SVG-Ausgabe muss bei vorhandener Ausgabe sichtbar geprueft werden.
  - Leere oder irrefuehrende Lanes gelten nun als Optik- und Verstaendlichkeitsproblem.
  - System-Lanes duerfen keine Handlung verdecken, die fachlich durch eine Rolle initiiert wird.
  - Skript `bpmn_visual_static_check.py` erkennt leere Lanes als `empty_lane`, zieht Score ab und setzt einen Cap auf 9,2/10.
  - Scorecard und Layoutregeln entsprechend aktualisiert.
- Geprueft:
  - Python-Kompilierung des Optikpruefer-Skripts bestanden.
  - EK-007 mit aktualisiertem Optikpruefer erneut geprueft: 9.75/10, Gate 9,5 erreicht.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Welches Werkzeug nutzt der Einkauf konkret fuer den Versand der Sonderbestellung nach Anlage in Navision?

### 2026-06-15 - EK-007 Optik wegen Lesbarkeit nachgebessert
- Anlass:
  - Thomas hat die EK-007-Zeichnung trotz bestandenem statischem Optikscore als nicht lesbar bewertet.
- Bewertung:
  - Die vorherige Fassung war fachlich korrekt und statisch bestanden, aber als PDF zu breit und zu streifenfoermig.
  - Die Optikpruefung muss bei EK-007 staerker die tatsaechliche PDF-Seitenwirkung beruecksichtigen.
- Geaendert:
  - EK-007-Layout in `scripts/optimize_bpmn_layout_xml_95.py` auf kompaktere mehrzeilige Darstellung umgestellt.
  - Lokaler `$bpmn-optik-pruefer` um Warnungen/Caps fuer breite, niedrige Prozessleisten erweitert.
  - Layout-XML, SVG, PDF-Zeichnung und Beschreibungs-PDF neu erzeugt.
  - Optik-Abschlussbericht auf realistischere Bewertung aktualisiert.
- Geprueft:
  - Layout-XML mit `scripts/validate_bpmn_xml.py` bestanden.
  - `$bpmn-optik-pruefer` statisch bestanden: 9.75/10, Gate 9,5 erreicht.
  - Gerenderte PDF-Seite visuell kontrolliert; neue Darstellung ist deutlich besser lesbar.
  - BPMN-Toolimport mit `bpmn-moddle` erneut bestanden: Modell-XML 0 Warnungen, Layout-XML 0 Warnungen.
- Resthinweis:
  - Eine akzeptierte Warnung `backtracking_edge` fuer f10 bleibt wegen der kompakten mehrzeiligen Fuehrung.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Soll ich mit EK-008 "Auftragsbestaetigung pflegen" als naechster Prozessdefinition weitermachen?

### 2026-06-15 - EK-009 AB-Anmahnungen vorstrukturiert
- Anlass:
  - Thomas hat nach EK-008 mit dem naechsten Einkaufsprozess weitergemacht.
- Geaendert:
  - Prozessdefinition `EK-009 AB-Anmahnungen versenden` als vorstrukturierter Arbeitsstand angelegt.
  - Regeldatei `EK-009-regeln.md` mit den fuer das Verstaendnis noetigen Mindestregeln vorbereitet.
  - BPMN-Erzeugung bewusst gesperrt, weil Startart und Eskalationspfad noch offene Muss-Fragen sind.
- Fachlicher Stand:
  - Zweck: Bestellungen ohne bestaetigten Liefertermin werden regelmaessig erkannt und per Mail beim Lieferanten angemahnt.
  - Vorprozess: Bestellung ausloesen / AB pflegen.
  - Folgeprozess: Nach Eingang der AB bzw. Terminbestaetigung wird EK-008 fortgesetzt.
  - Offen bleibt, ob die Routine manuell gestartet wird oder automatisch laeuft.
  - Offen bleibt, was passiert, wenn der Lieferant trotz Mahnung nicht antwortet.
- Gate-Entscheidung:
  - Prozess- und Regel-Gate fuer BPMN noch nicht bestanden.
  - Keine XML-, Layout-, PDF- oder Zeichnungserzeugung fuer EK-009.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Wird die AB-Anmahnroutine manuell durch den Einkauf gestartet oder laeuft sie automatisch?

### 2026-06-15 - EK-009 manueller Start bestaetigt
- Anlass:
  - Thomas hat die Startart und die Systemunterstuetzung der AB-Anmahnroutine konkretisiert.
- Geaendert:
  - EK-009-Inventurquelle, Prozessdefinition und Regeldatei aktualisiert.
  - Automatik-Formulierung entfernt: Die Routine wird manuell durch den Einkauf gestartet.
  - Navision ist unterstuetzendes System beim Finden betroffener Bestellungen und beim Senden der AB-Anmahnungen.
- Gate-Entscheidung:
  - Startausloeser ist geklaert.
  - BPMN bleibt noch gesperrt, weil der Eskalationspfad bei dauerhaft fehlender AB / fehlendem Liefertermin offen ist.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Was passiert, wenn ein Lieferant trotz AB-Anmahnung nicht antwortet?

### 2026-06-15 - EK-009 Eskalation und Zeichnung erstellt
- Anlass:
  - Thomas hat den Eskalationspfad geklaert: Wenn der Lieferant nicht antwortet, wird eine weitere AB-Anmahnung gesendet. Letzte Eskalation ist ein Anruf.
- Geaendert:
  - EK-009-Inventurquelle, Prozessdefinition und Regeldatei aktualisiert.
  - BPMN-Gate fuer EK-009 freigegeben, weil Start, Rollen, Systemunterstuetzung, Entscheidung und Eskalation ausreichend beschrieben sind.
  - Modell-XML, Layout-XML, PDF-Zeichnung und Beschreibungs-PDF erzeugt.
  - Layout in zweizeiliger Darstellung erstellt; Navision bleibt Systemunterstuetzung und keine eigene BPMN-Lane.
- Geprueft:
  - Modell-XML und Layout-XML mit `scripts/validate_bpmn_xml.py` bestanden.
  - `$bpmn-optik-pruefer` bestanden: 10.0/10, Gate 9,5 erreicht.
  - Gerenderte SVG-Vorschau visuell kontrolliert.
  - `bpmn-moddle` war in der aktuellen Umgebung nicht installiert; daher kein Toolimportbericht.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Sollen die Detailfristen fuer weitere AB-Anmahnung und Anruf spaeter in der Regeldatenbank erfasst werden, oder machen wir mit EK-010 Lieferanmahnungen weiter?

### 2026-06-15 - EK-010 Lieferanmahnungen vorstrukturiert
- Anlass:
  - Thomas hat nach EK-009 mit dem naechsten Prozess weitergemacht.
- Geaendert:
  - Prozessdefinition `EK-010 Lieferanmahnungen versenden` aus der Inventurquelle vorstrukturiert.
  - Regeldatei `EK-010-regeln.md` mit Mindestregeln fuer Start, Selektion, Mailversand, Terminrueckmeldung, Telefon-Eskalation, Fehlteileuebergabe und Mahnschleife vorbereitet.
  - BPMN-MD-Notation technisch validiert, aber keine XML-/PDF-Zeichnung erzeugt.
- Fachlicher Stand:
  - Zweck: Lieferanten werden angemahnt, wenn ein bestaetigter Liefertermin ueberschritten ist und die Ware noch nicht eingegangen ist.
  - Vorprozess: EK-008 Auftragsbestaetigung pflegen.
  - Folgeprozesse: EK-008 bei neuem Liefertermin; EK-012 Fehlteileliste / Fehlteile-Meeting bei kritischem Teil.
  - Offen bleibt, ob die Routine manuell gestartet wird oder automatisch laeuft.
  - Offen bleibt, wann telefoniert wird und wann ein Teil an EK-012 uebergeben wird.
- Gate-Entscheidung:
  - Prozess- und Regel-Gate fuer BPMN noch nicht bestanden.
  - Keine XML-, Layout-, PDF- oder Zeichnungserzeugung fuer EK-010.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Wird die Lieferanmahnroutine manuell durch den Einkauf gestartet oder laeuft sie automatisch?

### 2026-06-15 - EK-010 analog AB-Anmahnungen konkretisiert
- Anlass:
  - Thomas hat bestaetigt, dass das Vorgehen bei Lieferanmahnungen analog zum Vorgehen bei AB-Anmahnungen ist.
- Geaendert:
  - EK-010-Inventurquelle, Prozessdefinition und Regeldatei aktualisiert.
  - Automatik-Formulierung entfernt: Die Lieferanmahnroutine wird manuell durch den Einkauf gestartet.
  - Navision unterstuetzt beim Finden betroffener Bestellungen und beim Senden der Lieferanmahnungen.
  - Bei fehlender Antwort wird eine weitere Lieferanmahnung gesendet.
  - Letzte Eskalation ist ein Anruf beim Lieferanten.
- Geprueft:
  - BPMN-MD-Notation technisch validiert.
  - Keine XML-, Layout-, PDF- oder Zeichnungserzeugung fuer EK-010, weil die Uebergabe an EK-012 noch offen ist.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Wann wird ein kritisches Teil aus der Lieferanmahnung an EK-012 Fehlteileliste / Fehlteile-Meeting uebergeben?

### 2026-06-15 - EK-010 Uebergabe an EK-012 geklaert
- Anlass:
  - Thomas hat die Schwelle fuer die Uebergabe an den Fehlteileprozess geklaert.
- Geaendert:
  - EK-010-Inventurquelle, Prozessdefinition und Regeldatei aktualisiert.
  - Uebergabe an EK-012 erfolgt, wenn das Teil tatsaechlich als Reservierung fehlt oder als Fehlteil gemeldet wird.
  - Prozess- und Regel-Gate fuer BPMN-Erzeugung auf bestanden gesetzt.
- Geprueft:
  - BPMN-MD-Notation technisch validiert.
  - Noch keine XML-, Layout-, PDF- oder Zeichnungserzeugung fuer EK-010.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Soll ich fuer EK-010 jetzt BPMN-XML, Zeichnung und Beschreibungs-PDF erzeugen?

### 2026-06-15 - EK-010 EK-012-Schwelle um Ueberfaelligkeit ergaenzt
- Anlass:
  - Thomas hat ergaenzt, dass auch Ueberfaelligkeit zur EK-012-Uebergabe fuehren kann.
- Geaendert:
  - EK-010-Inventurquelle, Prozessdefinition und Regeldatei aktualisiert.
  - Uebergabe an EK-012 erfolgt, wenn eine Reservierung tatsaechlich fehlt, eine Fehlteilmeldung vorliegt oder der Artikel ueberfaellig ist.
  - Formulierung von Lieferung auf Artikel geschaerft.
- Geprueft:
  - BPMN-MD-Notation technisch validiert.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Soll ich fuer EK-010 jetzt BPMN-XML, Zeichnung und Beschreibungs-PDF erzeugen?

### 2026-06-15 - EK-010 EK-012-Kriterium korrigiert
- Anlass:
  - Thomas hat korrigiert: Fuer EK-012 ist in EK-010 eigentlich nur Ueberfaelligkeit das Kriterium. Bei Fehlteilen wird versucht, den Liefertermin vorzuziehen.
- Geaendert:
  - EK-010-Inventurquelle, Prozessdefinition und Regeldatei aktualisiert.
  - EK-012-Uebergabe in EK-010 nur noch bei ueberfaelligem Artikel.
  - Fehlteilmeldung oder fehlende Reservierung ohne Ueberfaelligkeit sind als Abgrenzung zu EK-021 `Liefertermin vorziehen` dokumentiert.
- Geprueft:
  - BPMN-MD-Notation technisch validiert.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Soll ich fuer EK-010 jetzt BPMN-XML, Zeichnung und Beschreibungs-PDF erzeugen?

### 2026-06-15 - EK-010 Massnahme nach Fehlteileuebergabe ergaenzt
- Anlass:
  - Thomas hat ergaenzt: Nach Uebergabe an den Fehlteileprozess muss eine Massnahme analog EK-008 AB-Pflege entschieden werden.
- Geaendert:
  - EK-010-Inventurquelle, Prozessdefinition und Regeldatei aktualisiert.
  - Neue Regel `REG-EK-010-009`: Nach Uebergabe an EK-012 entscheidet der verantwortliche Einkaeufer analog EK-008 ueber die Massnahme.
  - BPMN um Lane `Verantwortlicher Einkaeufer`, Schritt `Massnahme entscheiden` und Endereignis `Massnahme entschieden` erweitert.
- Geprueft / erzeugt:
  - BPMN-MD-Notation validiert.
  - Modell-XML und Layout-XML erzeugt und mit `scripts/validate_bpmn_xml.py` geprueft.
  - Optikpruefung nach `$bpmn-optik-pruefer` bestanden: 9.6/10.
  - PDF-Zeichnung: `prozessinventur/bpmn/zeichnungen/einkauf/EK-010-lieferanmahnungen-versenden-layout-95.pdf`
  - Beschreibungs-PDF: `prozessinventur/bpmn/beschreibungen/einkauf/EK-010-lieferanmahnungen-versenden-beschreibung.pdf`
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Welche konkreten Massnahmeoptionen werden nach Uebergabe an EK-012 unterschieden?

### 2026-06-15 - EK-010 Massnahmeoptionen konkretisiert
- Anlass:
  - Thomas hat die konkreten Massnahmen nach Uebergabe an den Fehlteileprozess benannt.
- Geaendert:
  - EK-010-Inventurquelle, Prozessdefinition und Regeldatei aktualisiert.
  - Bestaetigte Massnahmen: Storno der Bestellung und Bestellung woanders; Zusatzbestellung der eventuellen Fehlmenge; Verschieben des Fertigungsauftrags; Verschieben des Verkaufsauftrags.
  - BPMN erweitert um Gateway `Welche Massnahme?` und vier sichtbare Massnahmezweige.
- Geprueft / erzeugt:
  - BPMN-MD-Notation validiert.
  - Modell-XML und Layout-XML erzeugt und mit `scripts/validate_bpmn_xml.py` geprueft.
  - Optikpruefung nach `$bpmn-optik-pruefer` bestanden: 9.6/10.
  - PDF-Zeichnung und Beschreibungs-PDF aktualisiert.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Wer setzt die entschiedenen Massnahmen jeweils um und wie wird die Umsetzung nachverfolgt?

### 2026-06-15 - EK-010 Umsetzungsverantwortung Massnahmen geklaert
- Anlass:
  - Thomas hat geklaert, dass der Einkauf die entschiedenen Massnahmen umsetzt, weil der Einkauf fuer die Versorgung verantwortlich ist.
- Geaendert:
  - EK-010-Inventurquelle, Prozessdefinition und Regeldatei aktualisiert.
  - Verantwortlicher Einkaeufer entscheidet die Massnahme und setzt sie um bzw. stoesst sie an.
  - Beschreibungs-PDF aktualisiert.
- Geprueft:
  - BPMN-MD-Notation validiert.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Wie wird die Umsetzung der entschiedenen Massnahmen nachverfolgt?

### 2026-06-15 - EK-010 Nachverfolgung ueber Fehlteilemanagement geklaert
- Anlass:
  - Thomas hat geklaert, dass die Nachverfolgung der entschiedenen Massnahmen letztlich ueber das Fehlteilemanagement sichergestellt wird.
- Geaendert:
  - EK-010-Inventurquelle, Prozessdefinition und Regeldatei aktualisiert.
  - Neue Regel `REG-EK-010-014`: Nachverfolgung der Massnahmen erfolgt ueber Fehlteilemanagement.
  - Beschreibungs-PDF aktualisiert.
- Geprueft:
  - BPMN-MD-Notation validiert.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Soll EK-012 Fehlteilemanagement / Fehlteileliste als naechster Prozess vertieft werden?

### 2026-06-15 - EK-010 Rueckwirkung der Massnahmen auf Fehlteilemanagement geschaerft
- Anlass:
  - Thomas hat klargestellt, dass die Massnahmen unmittelbaren Einfluss auf das Fehlteilemanagement haben.
- Geaendert:
  - EK-010-Inventurquelle, Prozessdefinition und Regeldatei aktualisiert.
  - REG-EK-010-014 geschaerft: Die Massnahme beeinflusst Versorgungslage, Prioritaet oder Terminlage im Fehlteilemanagement und wird dort nachverfolgt.
  - Beschreibungs-PDF aktualisiert.
- Geprueft:
  - BPMN-MD-Notation validiert.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Wie bildet EK-012 den unmittelbaren Einfluss der Massnahmen auf Versorgungslage, Prioritaet und Terminlage konkret ab?

### 2026-06-15 - EK-010 neue Zeichnung mit Rueckwirkung aufs Fehlteilemanagement
- Anlass:
  - Thomas hat eine neue Zeichnung des Prozesses angefordert, nachdem die Massnahmen unmittelbaren Einfluss auf das Fehlteilemanagement haben.
- Geaendert:
  - BPMN-Zeichnung erweitert: Die vier Massnahmezweige laufen jetzt sichtbar in den gemeinsamen Schritt `Fehlteilemanagement aktualisieren`.
  - Endereignis `Fehlteilemanagement aktualisiert` zeigt, dass Versorgungslage, Prioritaet oder Terminlage im Fehlteilemanagement sichtbar nachgezogen werden.
  - Beschreibungs-PDF neu erzeugt.
- Geprueft / erzeugt:
  - BPMN-MD-Notation validiert.
  - Modell-XML und Layout-XML mit `scripts/validate_bpmn_xml.py` bestanden.
  - Optikpruefung nach `$bpmn-optik-pruefer`: 9.6/10, Gate 9,5 erreicht.
  - PDF-Zeichnung, PNG-Vorschau und Beschreibungs-PDF aktualisiert.
- Resthinweis:
  - Nur `large_canvas`, weil die Massnahmezweige und deren Rueckwirkung bewusst sichtbar bleiben.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Wie bildet EK-012 den unmittelbaren Einfluss der Massnahmen auf Versorgungslage, Prioritaet und Terminlage konkret ab?

### 2026-06-15 - EK-012 Einfluss von EK-010-Massnahmen bestaetigt
- Anlass:
  - Thomas hat klargestellt: Die Massnahmen aus EK-010 haben unmittelbaren Einfluss auf das woechentlich durchgefuehrte Fehlteilemanagement.
- Geaendert:
  - EK-012-Inventurquelle aktualisiert: EK-010-Massnahmen sind Input fuer das woechentliche Fehlteilemanagement.
  - EK-012-Prozessdefinition auf `in_arbeit` gesetzt und um Rollen, Aktivitaeten, Datenobjekte und offene Fragen zum EK-010-Massnahmenstand ergaenzt.
  - EK-012-Regeldatei ergaenzt: REG-EK-012-002 bestaetigt den unmittelbaren Einfluss von EK-010-Massnahmen auf Versorgungslage, Prioritaet oder Terminlage.
- Gate-Entscheidung:
  - Keine BPMN-Zeichnung fuer EK-012 erzeugt, weil Start/Ende, konkrete Sichtbarkeit des Massnahmenstands und Detailentscheidungen noch offene Muss-Fragen sind.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Wie wird im woechentlichen Fehlteilemanagement konkret sichtbar, welche Massnahme aus EK-010 Versorgungslage, Prioritaet oder Terminlage veraendert hat?

### 2026-06-15 - EK-010/EK-012 Einfluss auf Reservierungen bestaetigt
- Anlass:
  - Thomas hat klargestellt: Die Massnahmen aus EK-010 haben unmittelbaren Einfluss auf die Reservierungen.
- Geaendert:
  - EK-010-Prozessdefinition und Regel REG-EK-010-014 ergaenzt: Massnahmen beeinflussen neben Fehlteilemanagement auch die Reservierungslage.
  - EK-012-Prozessdefinition und Regeln ergaenzt: Reservierungslage ist Teil der Fehlteilebewertung; REG-EK-012-004 angelegt.
  - MW-002, MW-003 und MW-004 um die Schnittstelle aus EK-010/EK-012 ergaenzt.
- Gate-Entscheidung:
  - Keine neue Zeichnung erzeugt. Die fachliche Aussage ist dokumentiert; der konkrete Aktualisierungsmechanismus der Reservierungen ist noch offen und muss vor einer EK-012-Zeichnung geklaert werden.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Wird die Reservierungswirkung der Massnahmen manuell ueber MW-002 gepflegt, automatisch ueber MW-003/MW-004 erzeugt oder ist es eine Kombination?

### 2026-06-15 - EK-012 Reservierungswirkung als Kombination geklaert
- Anlass:
  - Thomas hat bestaetigt: Die Reservierungswirkung der Massnahmen ist eine Kombination aus allen Routinen.
- Geaendert:
  - EK-012-Inventurquelle, EK-012-Prozessdefinition und REG-EK-012-004 aktualisiert.
  - MW-002 dokumentiert den manuellen Anteil, MW-003 den naechtlichen Anteil und MW-004 den automatischen Tagesanteil der Reservierungswirkung.
  - Offene Frage praezisiert: Nicht mehr ob Kombination, sondern welche konkrete Massnahme welchen Reservierungspfad ausloest.
- Gate-Entscheidung:
  - EK-012 bleibt noch nicht BPMN-bereit, weil Zuordnung der Massnahmen zu MW-002/MW-003/MW-004 sowie Start/Ende/Gateways noch nicht ausreichend geklaert sind.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Welche Massnahme wirkt wie auf die Reservierung: Storno/Neubestellung, Zusatzbestellung, Fertigungsauftrag verschieben oder Verkaufsauftrag verschieben?

### 2026-06-15 - EK-012 Reservierungswirkung je Massnahme zugeordnet
- Anlass:
  - Thomas hat die Reservierungswirkung der einzelnen Massnahmen konkretisiert.
- Geaendert:
  - EK-012-Inventurquelle, EK-012-Prozessdefinition und Regeldatei aktualisiert.
  - Neue Regeln REG-EK-012-005 und REG-EK-012-006 angelegt.
  - MW-002, MW-003 und MW-004 aktualisiert.
- Fachliche Zuordnung:
  - Storno: Reservierungen werden automatisch geloescht; Neubestellung ermoeglicht anschliessende Reservierung durch den Reservierungslauf.
  - Zusatzbestellung: Reservierungslauf kann auf Basis der Zusatzbestellung reservieren.
  - Fertigungsauftrag verschieben: Reservierungen muessen automatisch geloescht werden.
  - Verkaufsauftrag verschieben: Reservierungen muessen automatisch geloescht werden.
- Gate-Entscheidung:
  - EK-012 bleibt noch nicht BPMN-bereit, weil Start/Ende, konkrete Sichtbarkeit und Timing der automatischen Reservierungsloeschung noch offen sind.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Erfolgt das automatische Loeschen der Reservierungen bei Storno oder Verschiebung sofort tagsueber oder erst im naechsten Reservierungslauf?

### 2026-06-15 - EK-012 Storno/Verschiebung Reservierungswirkung korrigiert
- Anlass:
  - Thomas hat geklaert: Bei Storno werden Reservierungen sofort geloescht. Eine Verschiebung erzwingt, dass vorher storniert wird.
- Geaendert:
  - EK-012-Inventurquelle, EK-012-Prozessdefinition, REG-EK-012-005, MW-002 und MW-004 korrigiert.
  - Falsche Kurzform `Verschieben loescht Reservierungen` ersetzt durch `Verschieben erzwingt vorher Storno`.
- Fachliche Zuordnung:
  - Storno: Reservierungen werden sofort automatisch geloescht.
  - Verschiebung von Fertigungsauftrag oder Verkaufsauftrag: vorher muss storniert werden; die Reservierungsloeschung erfolgt ueber diesen Storno.
  - Neubestellung und Zusatzbestellung: Reservierungslauf kann wieder reservieren.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Welcher Beleg wird bei Fertigungsauftrags- oder Verkaufsauftragsverschiebung vorher storniert?

### 2026-06-15 - EK-012 Reservierungsposten-Meldung bei Verschiebung
- Anlass:
  - Thomas hat ergaenzt: Der Versuch der Verschiebung fuehrt zu einer Meldung, dass Reservierungsposten vorhanden sind.
- Geaendert:
  - EK-012-Inventurquelle, EK-012-Prozessdefinition, REG-EK-012-005, neue REG-EK-012-007, MW-002 und MW-004 aktualisiert.
  - Die Reservierungsposten-Meldung ist nun als Systemhinweis/Blocker dokumentiert, der vor der Verschiebung den Storno erzwingt.
- Fachliche Zuordnung:
  - Verschiebeversuch -> Meldung Reservierungsposten vorhanden -> vorher Storno erforderlich -> Storno loescht Reservierungen sofort automatisch -> Verschiebung kann danach weitergefuehrt werden.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Wer fuehrt nach der Meldung ueber Reservierungsposten den Storno aus und welcher Beleg wird dabei storniert?

### 2026-06-15 - EK-012 Storno-Rolle nach Reservierungsposten-Meldung geklaert
- Anlass:
  - Thomas hat geklaert: Den Storno fuehrt dieselbe Person aus, die die Verschiebung durchfuehren will, weil sie die Aktion sonst nicht fortsetzen kann.
- Geaendert:
  - EK-012-Inventurquelle, EK-012-Prozessdefinition, REG-EK-012-005, REG-EK-012-007, MW-002 und MW-004 aktualisiert.
- Fachliche Zuordnung:
  - Verschiebeversuch -> Meldung Reservierungsposten vorhanden -> dieselbe Person storniert -> Storno loescht Reservierungen sofort automatisch -> Verschiebung kann fortgesetzt werden.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Welcher Beleg wird bei Fertigungsauftrags- oder Verkaufsauftragsverschiebung konkret storniert?

### 2026-06-15 - EK-012 Storno-Objekt ist Reservierungsposten
- Anlass:
  - Thomas hat korrigiert: Es wird kein Beleg storniert, sondern ein Reservierungsposten.
- Geaendert:
  - EK-012-Inventurquelle, EK-012-Prozessdefinition, REG-EK-012-005, REG-EK-012-007, MW-002 und MW-004 aktualisiert.
  - Offene Beleg-Frage geschlossen.
- Fachliche Zuordnung:
  - Verschiebeversuch -> Meldung Reservierungsposten vorhanden -> dieselbe Person storniert den Reservierungsposten -> Reservierung ist sofort geloescht -> Verschiebung kann fortgesetzt werden.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Ist die genaue Systemmeldung zu den Reservierungsposten fachlich relevant fuer die Zeichnung, oder reicht der Schritt `Meldung Reservierungsposten vorhanden`?

### 2026-06-15 - EK-012 Meldungstiefe Reservierungsposten geklaert
- Anlass:
  - Thomas hat bestaetigt: Fuer die Zeichnung reicht der Schritt `Meldung Reservierungsposten vorhanden`.
- Geaendert:
  - REG-EK-012-007 und EK-012-Prozessdefinition aktualisiert.
  - Die genaue Systemmeldung wird nicht weiter auf Masken- oder Wortlautebene dokumentiert.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Soll ich daraus jetzt die EK-012-Zeichnung vorbereiten, oder fehlt vorher noch ein Ablaufdetail zum woechentlichen Fehlteilemanagement?

### 2026-06-15 - EK-012 Zeichnung und Beschreibungsdatei erzeugt
- Anlass:
  - Thomas hat bestaetigt, dass der Schritt `Meldung Reservierungsposten vorhanden` fuer Zeichnung und Prozessverstaendnis reicht.
- Geaendert:
  - EK-012-Prozessdefinition fuer BPMN-Gate geschaerft: Start, Endpunkte, Lanes, Aktivitaeten, Gateway und Reservierungsposten-Pfad sind beschrieben.
  - EK-012-Regeldatei auf `ausreichend_fuer_bpmn_gate` gesetzt.
  - BPMN-Modell-XML, Layout-XML, SVG, PNG, Zeichnungs-PDF und Beschreibungs-PDF erzeugt.
- Pruefung:
  - BPMN-MD validiert.
  - Modell-XML und Layout-XML mit `scripts/validate_bpmn_xml.py` validiert.
  - `$bpmn-optik-pruefer` statischer Check: 10,0/10; Gate 9,5 bestanden.
  - Zeichnungs-PDF und Beschreibungs-PDF als PNG gerendert und visuell geprueft.
- Artefakte:
  - `prozessinventur/bpmn/pdf/einkauf/EK-012-fehlteileliste-erstellen-und-fehlteile-meeting-durchfuehren.pdf`
  - `prozessinventur/bpmn/beschreibungen/einkauf/EK-012-fehlteileliste-erstellen-und-fehlteile-meeting-durchfuehren-beschreibung.pdf`
  - `prozessinventur/bpmn/png/einkauf/EK-012-fehlteileliste-erstellen-und-fehlteile-meeting-durchfuehren.png`
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Soll als naechstes die EK-010-Zeichnung nach der EK-012-Uebergabe erneut geprueft/aktualisiert werden, oder soll mit dem naechsten offenen Einkaufsprozess fortgefahren werden?

### 2026-06-15 - EK-010 mit EK-012 Reservierungspostenlogik synchronisiert
- Anlass:
  - Nach der EK-012-Zeichnung musste EK-010 die geklaerte Reservierungspostenlogik uebernehmen.
- Geaendert:
  - Alte offene Frage nach dem zu stornierenden Beleg in EK-010-Regeln entfernt.
  - EK-010-Prozessdefinition ergaenzt: Bei FA-/VA-Verschiebung wird kein Beleg storniert, sondern ein Reservierungsposten.
  - EK-010-Regeln REG-EK-010-012 und REG-EK-010-013 auf die EK-012/MW-Logik bezogen.
- Fachliche Zuordnung:
  - EK-010 entscheidet bzw. stoesst die Massnahme an.
  - EK-012/MW dokumentiert die Reservierungsposten-Meldung und den Storno durch die verschiebende Person.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Soll als naechstes der naechste offene Einkaufsprozess fachlich vertieft werden, oder sollen die bereits erzeugten Zeichnungen nacheinander auf Konsistenz mit den neuen Reservierungsdetails geprueft werden?

### 2026-06-15 - Konsistenzpruefung EK-010 / EK-012 / MW Reservierungsposten abgeschlossen
- Anlass:
  - Thomas hat die Konsistenzpruefung der vorhandenen Texte und Zeichnungen freigegeben.
- Geprueft:
  - EK-010 Lieferanmahnungen versenden
  - EK-012 Fehlteileliste erstellen und Fehlteile-Meeting durchfuehren
  - MW-002/MW-003/MW-004 Reservierungswirkung
  - Layout-XML der Zeichnungen EK-010 und EK-012
- Ergebnis:
  - Kein fachlicher Widerspruch mehr zur Reservierungspostenlogik gefunden.
  - EK-010 bleibt der Prozess fuer Massnahmeentscheidung bzw. Massnahmenanstoss.
  - EK-012 zeigt den konkreten Reservierungsposten-Pfad bei FA-/VA-Verschiebung.
  - MW-002/MW-003/MW-004 bleiben die Detailprozesse fuer manuelle, naechtliche und automatische Reservierungswirkung.
- Bereinigt:
  - EK-012-Inventurquelle von alter Kurzlogik `Eilbestellung / Kundentermin-Verschiebung` auf die bestaetigte Massnahmenlogik gebracht.
  - EK-012-Prozessdefinition begrifflich geglaettet: `Neubestellung oder Zusatzbestellung` statt `Eil-/Zusatzbestellung`.
  - EK-012-Beschreibungs-PDF neu erzeugt.
  - Konsistenzbericht erzeugt: `reports/konsistenz/EK-010_EK-012_reservierungsposten_2026-06-15.md`
- Pruefung:
  - EK-010 und EK-012 BPMN-MD validiert.
  - EK-010 und EK-012 Layout-XML validiert.
  - `$bpmn-optik-pruefer`: EK-010 9,6/10; EK-012 10,0/10.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Soll als naechstes der naechste offene Einkaufsprozess vertieft werden, oder soll ich die naechste bestehende Zeichnung fachlich/optisch nachpruefen?

### 2026-06-15 - Konsistenzpruefung EK-008 Reservierungslogik abgeschlossen
- Anlass:
  - EK-008 enthaelt die Entscheidung `Reservierung betroffen?` und musste gegen die geklaerte Reservierungspostenlogik aus EK-012/MW abgeglichen werden.
- Ergebnis:
  - Kein Widerspruch gefunden.
  - EK-008 prueft korrekt nur die Reservierungsbetroffenheit einer Preis-, Mengen- oder Terminabweichung.
  - Bei betroffener Reservierung werden Produktionsleiter oder Projektleiter sowie immer der Einkaeufer informiert.
  - Der Storno eines Reservierungspostens gehoert nicht in EK-008, sondern bleibt im Verschiebungspfad von EK-012/MW.
- Pruefung:
  - EK-008 BPMN-MD validiert.
  - EK-008 Layout-XML validiert.
  - `$bpmn-optik-pruefer`: 10,0/10.
- Bericht:
  - `reports/konsistenz/EK-008_reservierungslogik_2026-06-15.md`
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Soll als naechstes die naechste bestehende Zeichnung geprueft werden, oder soll der naechste offene Einkaufsprozess vertieft werden?

### 2026-06-15 - Konsistenzpruefung EK-024 / EK-006 Storno und Neubestellung abgeschlossen
- Anlass:
  - Die Massnahmenlogik aus EK-010/EK-012 nennt Storno und Neubestellung. Deshalb musste EK-024 gegen EK-006 und gegen die Reservierungspostenlogik abgegrenzt werden.
- Ergebnis:
  - EK-024 storniert eine Bestellposition in Navision.
  - EK-024 storniert keinen Reservierungsposten.
  - Reservierungsposten-Storno bei FA-/VA-Verschiebung gehoert zu EK-012/MW-002/MW-004.
  - EK-006 bleibt der passende Folgeprozess, wenn nach Storno weiterhin Bedarf besteht und neu bestellt werden muss.
- Geaendert:
  - EK-024-Inventurquelle um die Abgrenzung Bestellposition / Reservierungsposten ergaenzt.
  - EK-024-Regeldatei von Platzhalter auf Abgrenzungsregeln REG-EK-024-001 bis REG-EK-024-005 gebracht.
  - Konsistenzbericht erzeugt: `reports/konsistenz/EK-024_EK-006_storno_neubestellung_2026-06-15.md`
- Nicht gezeichnet:
  - EK-024 bleibt nicht BPMN-bereit, weil Start, Ende, Detailentscheidungen und Ausnahmen noch offen sind.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Was ist bei EK-024 der eindeutige fachliche Startpunkt: Bedarfswegfall, Lieferantenproblem, AB-Abweichung oder eine konkrete Stornoentscheidung?

### 2026-06-15 - Konsistenzpruefung EK-025 / EK-006 Zusatzbestellung abgeschlossen
- Anlass:
  - Die Massnahmen aus EK-010/EK-012 enthalten `Zusatzbestellung der eventuellen Fehlmenge`. Diese musste gegen EK-025 und EK-006 abgegrenzt werden.
- Ergebnis:
  - EK-025 deckt nachtraeglichen Mehrbedarf bzw. Zusatzbestellung der Fehlmenge ab.
  - Standard ist eine weitere Bestellung; echte Erhoehung einer bestehenden Bestellung ist Ausnahme / Einzelfall.
  - EK-006 bleibt der Folgeprozess fuer die Bestellausloesung.
  - Zusatzbestellung oder weitere Bestellung kann durch MW-003/MW-004 wieder reserviert werden.
  - Manuelle Reservierungskorrektur bleibt MW-002.
- Geaendert:
  - EK-025-Inventurquelle um Zusatzbestellung und Reservierungswirkung ergaenzt.
  - EK-025-Prozessdefinition aus Platzhalter auf geschaerften Inventurstand gehoben.
  - EK-025-Regeldatei um REG-EK-025-001 bis REG-EK-025-005 ergaenzt.
  - Konsistenzbericht erzeugt: `reports/konsistenz/EK-025_EK-006_zusatzbestellung_reservierung_2026-06-15.md`
- Nicht gezeichnet:
  - EK-025 bleibt nicht BPMN-bereit, weil Start, Ende, echte Mengenerhoehung, Preisstaffeln und Lieferantenreaktion noch nicht ausreichend modelliert sind.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Wann wird bei EK-025 eine bestehende Bestellung wirklich erhoeht statt eine weitere Bestellung anzulegen?

### 2026-06-15 - Konsistenzpruefung EK-023 / EK-021 / EK-006 / EK-012 Teillieferung abgeschlossen
- Anlass:
  - EK-023 musste gegen Lieferterminvorziehung, separate Vorabbestellung und Rueckmeldung ins Fehlteilemanagement abgegrenzt werden.
- Ergebnis:
  - Vollstaendige Terminvorziehung der Gesamtmenge gehoert zu EK-021.
  - EK-023 greift, wenn nur eine Teilmenge frueher verfuegbar gemacht werden kann.
  - Wenn eine kleine Fehlmenge separat vorab beschafft wird, fuehrt das zu EK-006 als Bestellausloesung.
  - Wenn weder Vorziehung noch Teilmenge moeglich ist, geht die Rueckmeldung an EK-012.
- Geaendert:
  - EK-023-Inventurquelle um Abgrenzung zu EK-021, EK-006 und EK-012 ergaenzt.
  - EK-023-Prozessdefinition aus Platzhalter auf geschaerften Inventurstand gehoben.
  - EK-023-Regeldatei um REG-EK-023-001 bis REG-EK-023-006 ergaenzt.
  - Regelindex fuer EK-023, EK-024 und EK-025 synchronisiert.
  - Konsistenzbericht erzeugt: `reports/konsistenz/EK-023_EK-021_EK-006_EK-012_teillieferung_2026-06-15.md`
- Nicht gezeichnet:
  - EK-023 bleibt nicht BPMN-bereit, weil Start, Ende, Kosten-/Freigabelogik, genaue AB-Pflege und Ausnahmen noch nicht ausreichend modelliert sind.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Wann ist eine separate Vorabbestellung sinnvoller als ein Split der bestehenden Bestellung?

### 2026-06-15 - EK-023 Vorabbestellung moeglich und sinnvoll
- Erkenntnis:
  - Eine separate Vorabbestellung statt Split der bestehenden Bestellung wird gewaehlt, wenn sie moeglich und fachlich sinnvoll ist.
- Geaendert:
  - EK-023-Inventurquelle entsprechend ergaenzt.
  - EK-023-Prozessdefinition und REG-EK-023-005 aktualisiert.
  - Regelindex auf die naechste Detailfrage angepasst.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Nach welchen Kriterien wird `sinnvoll` bei separater Vorabbestellung bewertet?

### 2026-06-15 - Konsistenzpruefung EK-021 / EK-023 / EK-012 Liefertermin vorziehen abgeschlossen
- Anlass:
  - EK-021 musste nach EK-023 als Vorstufe fuer die vollstaendige Terminvorziehung abgegrenzt werden.
- Ergebnis:
  - EK-021 betrifft die vollstaendige Vorziehung der Gesamtmenge.
  - Wenn nur eine Teilmenge frueher moeglich ist, geht der Pfad zu EK-023.
  - Wenn keine Vorziehung moeglich ist, wird EK-012 Fehlteilemanagement aktualisiert.
  - Neue oder geaenderte AB wird ueber EK-008 nachgehalten.
  - Bestellung wird nur erneut versendet, wenn der Lieferant es verlangt.
- Geaendert:
  - EK-021-Inventurquelle in sauberer ASCII-Kodierung neu geschrieben und fachlich aktualisiert.
  - EK-021-Prozessdefinition aus Platzhalter auf geschaerften Inventurstand gehoben.
  - EK-021-Regeldatei um REG-EK-021-001 bis REG-EK-021-006 ergaenzt.
  - Regelindex fuer EK-021 synchronisiert.
  - Konsistenzbericht erzeugt: `reports/konsistenz/EK-021_EK-023_EK-012_liefertermin_vorziehen_2026-06-15.md`
- Nicht gezeichnet:
  - EK-021 bleibt nicht BPMN-bereit, weil Dokumentation der Lieferantenzusage, AB-Nachverfolgung und Fallback-Endzustaende noch offen sind.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Wie wird dokumentiert, ob und welchen vorgezogenen Termin der Lieferant zugesagt hat?

### 2026-06-15 - EK-021 Neuer Termin wird in Bestellung eingetragen
- Erkenntnis:
  - Der zugesagte neue Termin wird in die Bestellung eingetragen.
  - Damit ist die Dokumentation der Lieferantenzusage auf Prozessniveau geklaert.
- Geaendert:
  - EK-021-Inventurquelle aktualisiert.
  - EK-021-Prozessdefinition aktualisiert.
  - REG-EK-021-004 aktualisiert.
  - Regelindex und Konsistenzbericht aktualisiert.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Wird eine neue AB immer aktiv angefordert oder nur nachgehalten, wenn der Lieferant sie sendet?

### 2026-06-15 - EK-021 Muendliche Zusage ohne AB-Anforderung
- Erkenntnis:
  - Wenn der Lieferant den neuen Termin muendlich zusagt, wird keine AB aktiv angefordert.
  - Andere AB-Faelle werden ggf. ueber EK-008 nachgehalten.
- Geaendert:
  - EK-021-Inventurquelle aktualisiert.
  - EK-021-Prozessdefinition aktualisiert.
  - REG-EK-021-005 aktualisiert.
  - Regelindex und Konsistenzbericht aktualisiert.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Welche Rueckmeldung bekommt EK-012, wenn keine Vorziehung moeglich ist?

### 2026-06-15 - EK-021 Keine Vorziehung moeglich: Massnahmen in EK-012
- Erkenntnis:
  - Wenn keine Vorziehung moeglich ist, gibt es keinen neuen Termin.
  - Dann muessen im Fehlteilemanagement EK-012 Massnahmen ergriffen werden.
- Geaendert:
  - EK-021-Inventurquelle aktualisiert.
  - EK-021-Prozessdefinition aktualisiert.
  - REG-EK-021-006 aktualisiert.
  - Regelindex und Konsistenzbericht aktualisiert.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Welche Massnahme wird im Fehlteilemanagement bei Nicht-Machbarkeit priorisiert?

### 2026-06-15 - EK-012 Massnahmenprioritaet im Fehlteilemanagement geklaert
- Erkenntnis:
  - Im Fehlteilemanagement wird Material beschafft, wo immer moeglich.
  - Erst wenn Materialbeschaffung nicht moeglich ist, werden Termine verschoben.
  - Bei Fertigung wird zuerst Produktion bzw. der Fertigungsauftrag verschoben; daraus folgen Vertrieb oder Projektierung.
  - Bei Handelsware wird direkt der Verkaufsauftrag verschoben.
- Geaendert:
  - REG-EK-012-003 um die Massnahmenprioritaet ergaenzt.
  - EK-012-Prozessdefinition und EK-012-Inventurquelle aktualisiert.
  - EK-021-Rueckverweise aktualisiert.
  - Regelindex fuer EK-012 und EK-021 synchronisiert.
  - Konsistenzbericht erzeugt: `reports/konsistenz/EK-012_EK-021_massnahmenprioritaet_2026-06-15.md`
- Nicht gezeichnet:
  - Keine neue BPMN-Zeichnung erzeugt, weil das bestehende Gateway `Welche Massnahme ist erforderlich?` weiterhin passt; die Prioritaet ist als Entscheidungsregel hinter dem Gateway dokumentiert.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Nach welchen Detailkriterien gilt Materialbeschaffung als nicht moeglich?

### 2026-06-15 - EK-012 / EK-021 Rollen Fehlteileliste, Terminvorziehung und Fehlteilemeeting geklaert
- Erkenntnis:
  - Fehlteileliste erzeugen und Termine vorziehen werden von der Einkaeuferin durchgefuehrt.
  - Das Fehlteilemeeting wird vom Einkaufsleiter zusammen mit Fertigungsleiter, Leiter Projektierung und Geschaeftsfuehrer durchgefuehrt.
- Geaendert:
  - EK-012-Inventurquelle in ASCII sauber neu gefasst und Rollenabgrenzung ergaenzt.
  - EK-012-Prozessdefinition: Lanes, Aktivitaeten, Gateway-Owner und Zeichnungsstatus aktualisiert.
  - EK-012-Regeln: Owner fuer Listenerstellung und Meetingentscheidung korrigiert.
  - EK-021-Inventurquelle, Prozessdefinition und Regeln: Owner auf Einkaeuferin gesetzt.
  - Konsistenzbericht erzeugt: `reports/konsistenz/EK-012_EK-021_rollen_liste_meeting_2026-06-15.md`
- BPMN-Auswirkung:
  - Die vorhandene EK-012-Zeichnung ist fachlich zu aktualisieren, weil die Lanes vor dieser Rollenabgrenzung erstellt wurden.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Soll die EK-012-Zeichnung jetzt mit den korrigierten Rollen/Lanes neu erzeugt werden?

### 2026-06-15 - EK-012 / EK-025 Zusatzbestellung durch Einkaufsleiter geklaert
- Erkenntnis:
  - Zusaetzliche Materialbestellungen bzw. Zusatzbestellungen werden vom Einkaufsleiter durchgefuehrt.
- Geaendert:
  - EK-012-Inventurquelle: Zusatzbestellung als Einkaufsleiter-Aufgabe ergaenzt.
  - EK-012-Prozessdefinition: eigene Rolle `Einkaufsleiter` fuer Zusatzbestellung ergaenzt; t7 und BPMN-Notation angepasst.
  - EK-012-Regeln: neue REG-EK-012-008 fuer Zusatzbestellung durch Einkaufsleiter angelegt.
  - EK-025-Inventurquelle, Prozessdefinition und Regeldatei: Owner fuer Zusatzbeschaffung/Zusatzbestellung auf Einkaufsleiter gesetzt.
  - Konsistenzbericht erzeugt: `reports/konsistenz/EK-012_EK-025_zusatzbestellung_einkaufsleiter_2026-06-15.md`
- BPMN-Auswirkung:
  - Die vorhandene EK-012-Zeichnung ist weiterhin fachlich zu aktualisieren; neben `Einkaeuferin` und `Fehlteilemeeting Leitungskreis` ist nun auch die separate Rolle `Einkaufsleiter` fuer Zusatzbestellungen zu beruecksichtigten.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Soll die EK-012-Zeichnung jetzt mit den korrigierten Rollen/Lanes neu erzeugt werden?

### 2026-06-15 - EK-012 Zeichnung nach Rollenabgrenzung ueberarbeitet
- Erkenntnis:
  - Als tatsaechlich zu ueberarbeitende Zeichnung war EK-012 markiert.
  - Die neue Zeichnung bildet die korrigierten Rollen/Lanes ab: Einkaeuferin, Fehlteilemeeting Leitungskreis, Einkaeuferin / Einkauf, Einkaufsleiter, Materialwirtschaft / System und Produktion / Projektleitung.
- Geaendert:
  - EK-012 BPMN-Modell-XML und Layout-XML neu erzeugt.
  - EK-012 Layout mit `scripts/optimize_bpmn_layout_xml_95.py` auf die geklaerte Rollenaufteilung angepasst.
  - Zeichnungs-PDF, Standard-PDF, SVG-Vorschau und Beschreibungs-PDF neu erzeugt.
  - EK-012 Prozessdefinition und Prozessdefinitionsindex auf `layout_xml_95_bestanden` aktualisiert.
  - Beschreibungs-PDF-Generator fuer lange Pfade in der Metadaten-Tabelle verbessert.
  - Optikabschlussbericht erzeugt: `reports/bpmn-optik/EK-012-fehlteileliste-erstellen-und-fehlteile-meeting-durchfuehren-abschluss.md`
- Pruefung:
  - Projektvalidierung Modell-XML: bestanden.
  - Projektvalidierung Layout-XML: bestanden.
  - `$bpmn-optik-pruefer`: Score 9,64/10, Gate 9,5 bestanden.
  - Zeichnungs-PDF und Beschreibungs-PDF mit PyMuPDF als PNG gerendert und visuell geprueft.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Welche weitere fachlich ausreichend geklaerte Prozesszeichnung soll als naechstes in die BPMN-Erzeugung gehen?

### 2026-06-16 - EK-011 Angebots-Anmahnungen fachlich geschaerft
- Erkenntnis:
  - Angebots-Anmahnungen erfolgen fruehestens nach 5 bis 7 Tagen.
  - Anfragen werden nur angemahnt, wenn noch nicht eingekauft wurde.
  - Die Anmahnung kann durch Kollegin 3, den versendenden Einkaeufer oder einen anderen Einkaeufer erfolgen.
  - Alternativen sind Telefonat, manuelle Mail oder erneuter Versand der urspruenglichen Anfrage.
  - Fuer den erneuten Versand wird in Navision der Sendehaken entfernt; anschliessend wird eine Funktion aufgerufen, die saemtliche Anfragen ohne Sendehaken versendet.
- Geaendert:
  - EK-011-Inventurquelle aktualisiert.
  - EK-011-Prozessdefinition aus Platzhalterstand in fachlich vorgefuellten Arbeitsstand ueberfuehrt.
  - EK-011-Regeln REG-EK-011-001 bis REG-EK-011-006 angelegt.
  - Regelindex fuer EK-011 aktualisiert.
- Noch nicht gezeichnet:
  - BPMN bleibt `nicht_bereit`, bis Endzustand, Abbruchpfad und Modellierungsumfang bestaetigt sind.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Ist der fachliche Endzustand bereits mit erfolgter Anmahnung erreicht oder muss bis Angebotseingang bzw. Entscheidung `woanders kaufen` gewartet werden?

### 2026-06-16 - EK-011 Endzustand Angebots-Anmahnung geklaert
- Erkenntnis:
  - Der Prozess ist endgueltig abgeschlossen, wenn das Teil bestellt ist und damit kein Angebot mehr notwendig ist oder wenn das Angebot eingetragen wurde.
  - Die Anmahnung selbst ist nur ein Zwischenschritt, nicht das fachliche Prozessende.
- Geaendert:
  - EK-011-Inventurquelle: Zweck, Output, Schritte, Regeln und Validierung auf den geklaerten Endzustand angepasst.
  - EK-011-Prozessdefinition: End-Events `Angebot eingetragen` und `Teil bestellt` sowie Nachhalteaktivitaet ergaenzt.
  - EK-011-Regeln: REG-EK-011-007 als Abschlussregel angelegt.
- Noch nicht gezeichnet:
  - BPMN bleibt `nicht_bereit`, bis Fristbasis und Lane-Schnitt fuer die Personenvarianten geklaert sind.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Wird die 5-bis-7-Tage-Frist ab Anfrageversand oder ab Bedarfsentstehung gerechnet?

### 2026-06-16 - EK-011 Fristbasis Angebots-Anmahnung geklaert
- Erkenntnis:
  - Die 5-bis-7-Tage-Frist fuer Angebots-Anmahnungen wird ab Anfrageversand gerechnet.
- Geaendert:
  - EK-011-Inventurquelle: Trigger, Input, Datenfelder und Anmahnzeitpunkt auf Anfrageversand als Fristbasis korrigiert.
  - EK-011-Prozessdefinition: Startpunkt, Prozessgrenze, Start-Event und offene Fragen aktualisiert.
  - EK-011-Regeln: REG-EK-011-001 auf Anfrageversand als Datenbasis konkretisiert.
  - Regelindex fuer EK-011 aktualisiert.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Sollen die Personenvarianten in BPMN als gemeinsame Lane `Einkauf` dargestellt werden?

### 2026-06-16 - EK-011 Rollenprioritaet fuer Angebots-Anmahnung geklaert
- Erkenntnis:
  - Fuer die Ausfuehrung der Angebots-Anmahnung gilt die Prioritaet: zuerst Kollegin 3, danach die Person, die die Anfrage versendet hat, danach ein anderer Einkaeufer.
  - Fuer BPMN reicht eine gemeinsame Lane `Einkauf`; die Personenprioritaet wird als Regel dokumentiert.
- Geaendert:
  - EK-011-Inventurquelle: Rollenprioritaet in Owner, Schritte, Regeln und Varianten ergaenzt.
  - EK-011-Prozessdefinition: gemeinsame Lane `Einkauf` bestaetigt und Aktivitaet `Anmahnart festlegen` um Rollenprioritaet geschaerft.
  - EK-011-Regeln: REG-EK-011-003 auf konkrete Ausfuehrungsprioritaet aktualisiert.
  - Regelindex fuer EK-011 aktualisiert.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Soll der Pfad `Lieferant reagiert dauerhaft nicht -> woanders kaufen` sichtbar in der BPMN modelliert werden?

### 2026-06-16 - EK-011 Lieferantensperre bei dauerhaft fehlendem Angebot
- Erkenntnis:
  - Wenn ein Lieferant dauerhaft kein Angebot abgibt, wird der Lieferant gesperrt.
  - Bei Bedarf wird bei einem anderen Lieferanten gekauft.
  - Die Lieferantensperre wird fachlich mit EK-022 / Kreditorenkarte Feld `Sperre` verknuepft.
- Geaendert:
  - EK-011-Inventurquelle: fruehere Aussage `woanders kaufen / weiter anfragbar` korrigiert auf Lieferantensperre.
  - EK-011-Prozessdefinition: Endereignis `Lieferantensperre angestossen` und Gateway-Ausgang `dauerhaft kein Angebot` ergaenzt.
  - EK-011-Regeln: REG-EK-011-006 auf Lieferantensperre aktualisiert.
  - EK-022-Inventurquelle: dauerhaft ausbleibende Angebotsabgabe nach EK-011 als weiterer Sperrgrund ergaenzt.
  - Regelindex fuer EK-011 aktualisiert.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Reicht in EK-011 das Endereignis `Lieferantensperre angestossen`, oder soll die konkrete Sperrpflege in EK-022 als Folgeprozess sichtbar referenziert werden?

### 2026-06-16 - EK-011 Lieferantensperre als sichtbarer Folgeprozess entschieden
- Erkenntnis:
  - Wenn ein Lieferant dauerhaft nicht anbietet, wird der Lieferant gesperrt.
  - Der Sperrpfad wird in EK-011 sichtbar als Uebergabe an EK-022 / Kreditorenkarte dargestellt.
  - Die konkrete Sperrpflege bleibt fachlich Teil von EK-022; der genaue Schwellwert fuer "dauerhaft" bleibt spaetere Detailregel.
- Geaendert:
  - EK-011-Prozessdefinition: dritter Endpfad `Lieferantensperre an EK-022 uebergeben` ergaenzt und BPMN-Gate als ausreichend markiert.
  - EK-011-Regeln: REG-EK-011-006 auf sichtbare Uebergabe an EK-022 konkretisiert und Regelstatus auf ausreichend fuer BPMN-Gate gesetzt.
  - Regelindex fuer EK-011 aktualisiert.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Soll ich jetzt die BPMN-Zeichnung fuer EK-011 erzeugen und optisch pruefen?

### 2026-06-16 - EK-011 BPMN-Zeichnung erzeugt, Optikpruefung blockiert
- Erkenntnis:
  - EK-011 ist fachlich als BPMN-Modell erzeugt.
  - Die Lieferantensperre bei dauerhaft nicht anbietendem Lieferanten ist als sichtbare Uebergabe an EK-022 dargestellt.
  - Die formale Optikfreigabe ist blockiert, weil der verpflichtende Skill `$bpmn-optik-pruefer` in der aktuellen Arbeitsumgebung nicht vorhanden ist.
- Geaendert / erzeugt:
  - Modell-XML: `prozessinventur/bpmn/xml/einkauf/EK-011-angebots-anmahnungen-versenden.bpmn`
  - Layout-XML: `prozessinventur/bpmn/layout_xml/einkauf/EK-011-angebots-anmahnungen-versenden-layout.bpmn`
  - Zeichnungs-PDF: `prozessinventur/bpmn/zeichnungen/einkauf/EK-011-angebots-anmahnungen-versenden-layout-95.pdf`
  - Beschreibungs-PDF: `prozessinventur/bpmn/beschreibungen/einkauf/EK-011-angebots-anmahnungen-versenden-beschreibung.pdf`
  - Optik-Blockerbericht: `reports/bpmn-optik/EK-011-angebots-anmahnungen-versenden-optik-blocker.md`
  - Layoutskript um EK-011-Koordinaten ergaenzt.
- Technische Pruefung:
  - BPMN-MD validiert.
  - Modell-XML und Layout-XML mit `scripts/validate_bpmn_xml.py` erfolgreich validiert.
  - PDF gerendert und als PNG kontrolliert.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Soll als Naechstes EK-011 fachlich angesehen werden oder soll mit dem naechsten Prozess fortgefahren werden?

### 2026-06-16 - EK-011 Sperrentscheidung geklaert
- Erkenntnis:
  - Bei dauerhaft nicht anbietendem Lieferanten entscheidet der Einkauf alleine ueber die Sperre.
  - Konkret entscheidet einer der Einkaeufer.
- Geaendert:
  - EK-011-Inventurquelle, Prozessdefinition und Regeldatei aktualisiert.
  - EK-022-Querbezug korrigiert: fuer dauerhaft ausbleibende Angebotsabgabe nach EK-011 keine GL-Mitentscheidung.
  - EK-011 Modell-XML, Layout-XML, Zeichnungs-PDF und Beschreibungs-PDF neu erzeugt.
- Technische Pruefung:
  - Modell-XML und Layout-XML erneut mit `scripts/validate_bpmn_xml.py` erfolgreich validiert.
  - Formale Optikpruefung bleibt blockiert, weil `$bpmn-optik-pruefer` nicht vorhanden ist.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Ab welchem fachlichen Kriterium gilt ein Lieferant als dauerhaft nicht anbietend?

### 2026-06-16 - E2E-Uebersicht angelegt
- Erkenntnis:
  - Aus dem bisherigen Einkaufsstand lassen sich erste E2E-Sichten belastbar aufschreiben.
  - E2E-Sichten mit Lageranteil bleiben teilweise offen, weil die Lagerinventur noch nicht gestartet ist.
  - Die Uebersicht trennt belastbare E2E-Sichten, E2E-Kandidaten und aktuell blockierte E2E-Sichten.
- Geaendert:
  - Neue Referenzdatei angelegt: `prozessinventur/referenz/e2e-uebersicht.md`.
  - Sichtbare Uebergabematrix und E2E-Risiken dokumentiert.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Soll die E2E-Sicht `Bedarf bis Bestellung` als erste eigene E2E-Zeichnung bzw. Uebersicht vertieft werden?

### 2026-06-16 - EK-014 Trigger Hersteller-Lieferantenmatrix geklaert
- Erkenntnis:
  - Die Pflege der Hersteller-Lieferantenmatrix wird durch einen neuen Lieferanten, einen Lieferantenbesuch oder die Aenderungsmitteilung eines Lieferanten ausgeloest.
  - Lieferantenbesuch ist damit fuer EK-014 ein Ausloeser; die Detailaufnahme von Lieferantenbesuchen bleibt bei EK-018.
- Geaendert:
  - EK-014-Inventurquelle aktualisiert.
  - EK-014-Prozessdefinition von `nicht_begonnen` auf `in_bearbeitung` gesetzt und Startpunkt, Inputs, Vor-/Folgeprozesse, Rollenansatz und Datenobjekte ergaenzt.
  - EK-014-Regeln REG-EK-014-001 bis REG-EK-014-003 angelegt bzw. vorgefuellt.
  - Regelindex fuer EK-014 aktualisiert.
- Noch offen:
  - konkrete Pflegeverantwortung im Einkauf,
  - fachlicher Endzustand,
  - Entscheidungskriterien fuer Aufnahme/Aenderung,
  - Umgang mit Entfernen/Sperren von Lieferanten,
  - Broker-Ausnahme.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Wer im Einkauf entscheidet bzw. pflegt die Hersteller-Lieferantenmatrix konkret?

### 2026-06-16 - EK-014 Pflegeverantwortung geklaert
- Erkenntnis:
  - Die Hersteller-Lieferantenmatrix wird durch die Einkaeufer gepflegt und entschieden.
  - Es ist keine Sonderrolle nur fuer den Einkaufsleiter dokumentiert.
- Geaendert:
  - EK-014-Inventurquelle: Hauptrolle auf Einkaeufer geschärft.
  - EK-014-Prozessdefinition: Lane/Rolle auf `Einkaeufer` konkretisiert.
  - EK-014-Regeln: Owner fuer REG-EK-014-001 bis REG-EK-014-003 auf `Einkaeufer` konkretisiert.
  - Regelindex fuer EK-014 aktualisiert.
- Noch offen:
  - fachlicher Endzustand,
  - Entscheidungskriterien fuer Aufnahme/Aenderung,
  - Umgang mit Entfernen/Sperren von Lieferanten,
  - Broker-Ausnahme.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Was ist der fachliche Endzustand der Matrixpflege?

### 2026-06-16 - EK-014 Endzustand Matrixpflege geklaert
- Erkenntnis:
  - Der Vorgang ist fachlich fertig, wenn zu einem Hersteller alle Vertragsdistributoren hinterlegt sind.
- Geaendert:
  - EK-014-Inventurquelle: Zweck, Output, Schritte, Abschlussregel und Validierung aktualisiert.
  - EK-014-Prozessdefinition: Endpunkt, Prozessgrenze Ende, Aktivitaet zur Vollstaendigkeitspruefung und End-Event ergaenzt.
  - EK-014-Regeln: REG-EK-014-004 als Abschlussregel angelegt.
  - Regelindex fuer EK-014 aktualisiert.
- Noch offen:
  - Entscheidungskriterien fuer Aufnahme/Aenderung,
  - Umgang mit Entfernen/Sperren von Lieferanten,
  - Broker-Ausnahme,
  - BPMN-Flows.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Was passiert, wenn ein Lieferant aus der Matrix entfernt oder gesperrt wird?

### 2026-06-16 - EK-014 Sperrlogik Matrix geklaert
- Erkenntnis:
  - Die Hersteller-Lieferantenmatrix wird angepasst, wenn dies notwendig ist.
  - Bei einer Lieferantensperre muss die Matrix nicht angepasst werden.
  - Eine echte Entfernung aus der Matrix bleibt getrennt von der Lieferantensperre zu klaeren.
- Geaendert:
  - EK-014-Inventurquelle aktualisiert.
  - EK-014-Prozessdefinition aktualisiert.
  - EK-014-Regeldatei um REG-EK-014-005 ergaenzt.
  - Regelindex fuer EK-014 aktualisiert.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Was passiert bei einer echten Entfernung aus der Matrix mit laufenden Anfragen?

### 2026-06-16 - EK-014 Entfernung aus Matrix und zeitverzoegerte Wirkung geklaert
- Erkenntnis:
  - Bei echter Entfernung aus der Hersteller-Lieferantenmatrix laufen bestehende Anfragen zu Ende.
  - Die Wirkung erfolgt zeitverzoegert.
  - Automatisch erzeugte Zeilen verschwinden beim regelmaessigen Aufruf der Funktion "Erweiterung des Lieferantenkatalogs".
- Geaendert:
  - EK-014-Inventurquelle aktualisiert.
  - EK-014-Prozessdefinition aktualisiert.
  - EK-014-Regeldatei um REG-EK-014-006 ergaenzt.
  - Regelindex fuer EK-014 aktualisiert.
  - Glossar um die Funktion "Erweiterung des Lieferantenkatalogs" ergaenzt.
- Regel- und Gateway-Pruefung:
  - Keine BPMN-Erzeugung durchgefuehrt.
  - Gateway `Muss die Matrix angepasst werden?` ist fachlich weiter in Bearbeitung, weil Owner/Takt des Funktionsaufrufs und Broker-Ausnahme noch offen sind.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Wer startet den regelmaessigen Aufruf der Funktion "Erweiterung des Lieferantenkatalogs" und in welchem Takt?

### 2026-06-16 - EK-014 Woechentlicher Aufruf Lieferantenkatalog geklaert
- Erkenntnis:
  - Die Funktion "Erweiterung des Lieferantenkatalogs" wird einmal woechentlich von einem Einkaeufer aufgerufen.
- Geaendert:
  - EK-014-Inventurquelle aktualisiert.
  - EK-014-Prozessdefinition aktualisiert.
  - EK-014-Regeldatei REG-EK-014-006 aktualisiert.
  - Regelindex fuer EK-014 aktualisiert.
  - Glossar zur Funktion "Erweiterung des Lieferantenkatalogs" aktualisiert.
- Regel- und Gateway-Pruefung:
  - Keine BPMN-Erzeugung durchgefuehrt.
  - Owner/Takt des Funktionsaufrufs ist geklaert.
  - EK-014 bleibt fuer BPMN nacharbeiten, weil Broker-Ausnahme und Entscheidungskriterien fuer Aufnahme/Aenderung noch offen sind.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Wie wird die Broker-Ausnahme in der Hersteller-Lieferantenmatrix behandelt?

### 2026-06-16 - EK-014 Broker-Ausnahme geklaert
- Erkenntnis:
  - Broker werden nicht automatisch angefragt.
  - Auf der Kreditorenkarte wird "Nicht anfragen" hinterlegt.
  - Broker-Anfragen werden manuell erstellt.
- Geaendert:
  - EK-014-Inventurquelle aktualisiert.
  - EK-014-Prozessdefinition aktualisiert.
  - EK-014-Regeldatei um REG-EK-014-007 ergaenzt.
  - Regelindex fuer EK-014 aktualisiert.
  - Glossar zur Kreditor-Eigenschaft "Nicht anfragen" aktualisiert.
- Regel- und Gateway-Pruefung:
  - Keine BPMN-Erzeugung durchgefuehrt.
  - Broker-Ausnahme ist fachlich geklaert.
  - EK-014 bleibt fuer BPMN nacharbeiten, weil Entscheidungskriterien fuer Aufnahme/Aenderung und BPMN-Flows noch offen sind.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Nach welchen Kriterien wird entschieden, ob die Matrix aufgenommen oder geaendert wird?

### 2026-06-16 - EK-014 Entscheidungskriterium Matrixpflege geklaert
- Erkenntnis:
  - Die Hersteller-Lieferantenmatrix folgt der Realitaet.
  - Wenn ein Lieferant Vertragsdistributor fuer einen Hersteller ist, wird er entsprechend in der Matrix hinterlegt.
  - Es ist keine separate Freigabe- oder Ermessenslogik fuer die Aufnahme dokumentiert.
- Geaendert:
  - EK-014-Inventurquelle aktualisiert.
  - EK-014-Prozessdefinition aktualisiert; Gateway `Muss die Matrix angepasst werden?` fachlich geschaerft.
  - EK-014-Regeldatei REG-EK-014-002 und REG-EK-014-003 aktualisiert.
  - Regelindex fuer EK-014 aktualisiert.
- Regel- und Gateway-Pruefung:
  - Keine BPMN-Erzeugung durchgefuehrt.
  - Entscheidungskriterium fuer Aufnahme/Aenderung ist geklaert.
  - EK-014 bleibt vor BPMN nachzuarbeiten, weil die konkreten BPMN-Fluesse noch ausgearbeitet werden muessen.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Welche BPMN-Fluesse sollen fuer Aufnahme, Aenderung, keine Aenderung, Entfernung und Broker-Ausnahme sichtbar modelliert werden?

### 2026-06-16 - EK-014 Herstellerseitenpruefung und BPMN-Zeichnung erzeugt
- Erkenntnis:
  - Wenn die Vertragsdistributor-Eigenschaft unklar ist, prueft der Einkaeufer auf der Herstellerseite nach.
  - EK-014 ist damit fuer das BPMN-Grundmodell fachlich ausreichend geklaert.
- Geaendert / erzeugt:
  - EK-014-Inventurquelle aktualisiert.
  - EK-014-Prozessdefinition mit vollstaendiger BPMN-Notation aktualisiert.
  - EK-014-Regeldatei um REG-EK-014-008 ergaenzt.
  - Modell-XML erzeugt: `prozessinventur/bpmn/xml/einkauf/EK-014-hersteller-lieferantenmatrix-pflegen.bpmn`
  - Layout-XML erzeugt und optisch optimiert: `prozessinventur/bpmn/layout_xml/einkauf/EK-014-hersteller-lieferantenmatrix-pflegen-layout.bpmn`
  - Zeichnungs-PDF erzeugt: `prozessinventur/bpmn/zeichnungen/einkauf/EK-014-hersteller-lieferantenmatrix-pflegen-layout-95.pdf`
  - Beschreibungs-PDF erzeugt: `prozessinventur/bpmn/beschreibungen/einkauf/EK-014-hersteller-lieferantenmatrix-pflegen-beschreibung.pdf`
  - Pruefberichte erzeugt unter `reports/md-bpmn-faehigkeitspruefung/`, `reports/regel-gateway-pruefung/` und `reports/bpmn-optik/`.
- Pruefung:
  - BPMN-MD-Notation validiert.
  - Modell-XML und Layout-XML mit `scripts/validate_bpmn_xml.py` bestanden.
  - BPMN-Optikpruefung: 9,75/10, Gate 9,5 bestanden.
  - Resthinweis: Ruecksprung f13 zur weiteren Matrixpflege ist fachlich gewollt.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
- Naechste beste Frage:
  - Welcher noch nicht fertig gezeichnete Einkaufsprozess soll als Naechstes abgeschlossen werden?

### 2026-06-16 - Regel fuer Beschreibungs-PDFs vereinfacht
- Erkenntnis:
  - Beschreibungs-PDFs sollen den Prozess sehr verstaendlich in normaler Sprache beschreiben.
  - Sie sollen nicht mehr enthalten: keine technischen Pruefberichte, keine Regeldatenbank, keine Artefaktuebersicht, keine MD-Tabellensammlung und keine Klickanleitung.
- Geaendert:
  - AGENTS.md und CLAUDE.md entsprechend angepasst.
  - BPMN-Konventionen und Phasenmodell entsprechend angepasst.
  - `scripts/generate_bpmn_description_pdf.py` auf reine Prozessbeschreibung umgestellt.
  - Alle 14 vorhandenen Beschreibungs-PDFs im Einkauf neu erzeugt.
- Pruefung:
  - Alle neu erzeugten Beschreibungs-PDFs wurden maschinell auf entfernte technische Begriffe geprueft.
  - Ergebnis: alle 14 Beschreibungs-PDFs OK.
- Zwischenstand:
  - Einkauf: 82 %
  - Lager: 0 %
  - Gesamt: 41 %
