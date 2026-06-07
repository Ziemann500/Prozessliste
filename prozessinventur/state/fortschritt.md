# Fortschrittsnotizen Prozessinventur

## Übergreifende Leitplanken
- Prozentwerte sind heuristische Arbeitsstände.
- Vor jeder Unterbrechung müssen Statusdatei und Notizen aktualisiert werden.
- Offene Fragen lieber explizit notieren als stillschweigend modellieren.

## Offene bereichsübergreifende Punkte
- Qualitätsprüfung Wareneingang: Schnittstelle Lager ↔ Einkauf (Mängelmeldung)
- CWA: System für Sonderbestellungs-Workflow — Schnittstelle Einkauf ↔ alle Abteilungen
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
- EK-007: Sonderbestellung = Teile ohne Artikelnummer, Bedarfsmeldung in CWA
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
- Bedarfsmeldungsprozess in CWA noch nicht beschrieben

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
- Kritische Begriffe: VPE, MOQ, freigegebener Herstellerartikel — aus offener Liste entfernt (vorläufig geklärt); nur CWA bleibt ungeklärt
- Zuletzt gestellte Frage (noch offen): Gibt es außer Sicherheitsbestand weitere Dispositionsparameter am Artikel (Mindestbestand, WBZ, Losgröße)?

## Offene Prozesskandidaten — nachzufragen

### CWA-Bedarfsmeldungsprozess (2026-05-14, von Thomas angekündigt)
- Thomas erklärt den Prozess später
- Nächste Frage: Wer gibt eine Sonderbestellung in CWA ein, was passiert danach, und wie kommt das in Navision?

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
- EK-004: Wie läuft das Erstellen und Versenden der Anfragen ab — was löst die Routine aus, was steht in der Anfrage-Mail?

## Offene Erinnerungen (von Thomas angekündigt, noch nicht besprochen)
1. Kanban: 3 Prozesse (Produktion, Einkauf, Lager)
2. Wiederbeschaffungszeit pflegen (Einkauf, für bevorratete Artikel)
3. CWA-Bedarfsmeldungsprozess

## Restliste vor Abschluss
- Einkauf: Vertiefungsphase und Validierung nach Abschluss Lager
- Lager: alle 8 Pflichtcluster noch offen
- Übergreifend: CWA-Bedarfsmeldungsprozess, EOL-Software-Name
