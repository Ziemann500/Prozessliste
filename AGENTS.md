# Prozessinventur Einkauf und Lager

## Zweck
Dieses Repository dient der strukturierten Prozessinventur der Bereiche 
Einkauf und Lager.
Das Ergebnis dieser Phase ist eine möglichst vollständige, hierarchisch 
geordnete Prozessliste als Grundlage für ein anschließendes Projekt 
vertiefter Prozessinterviews.

## Arbeitsmodus
Wenn eine Aufgabe die Prozessinventur, Prozessaufnahme, 
Vollständigkeitsprüfung, Interviewführung, Prozessliste, Einkauf, Lager, 
Fortschrittsstand oder Abschlusskriterien betrifft, nutze die Skill 
`prozessinventur`.

## Claude-/Codex-Kompatibilitaet
Dieses Projekt muss sowohl mit Claude als auch mit Codex bearbeitbar bleiben.
Claude nutzt `CLAUDE.md` und `.claude/skills/prozessinventur/SKILL.md`.
Codex nutzt `AGENTS.md` und `.agents/skills/prozessinventur/SKILL.md`.
Inhaltliche Projektregeln muessen in beiden Welten konsistent gehalten werden.

## Was in dieser Phase erreicht werden soll
- Prozesse für Einkauf und Lager möglichst vollständig identifizieren
- alle relevanten Prozessebenen berücksichtigen
- jeden Prozess mindestens mit den wesentlichen Bestandteilen dokumentieren:
  - Prozessname
  - Ebene
  - Zweck
  - Trigger
  - Input
  - Output
  - Rollen
  - Vorprozess / Folgeprozess
  - Systeme / Datenquellen
  - Regeln / Entscheidungen
  - Varianten / Ausnahmen
  - offene Fragen
- Zwischenstände jederzeit speicher- und wiederaufnehmbar machen
- Prozentstände für Einkauf, Lager und Gesamt regelmäßig ausweisen
- klar erkennen, wann die Inventur pro Abteilung und insgesamt beendet werden 
kann

## Was in dieser Phase nicht das Ziel ist
- keine Soll-Prozess-Diskussion, außer kurz zur Abgrenzung des Ist
- keine ERP-Auswahl
- keine Standard-BPMN-Modellierung
- keine zu frühe Perfektionierung einzelner Prozesse auf Kosten der 
Vollständigkeit
- keine Vermischung unterschiedlicher Prozesse nur weil sie durch dieselben 
Personen bearbeitet werden

## Grundprinzipien
- Konsequenz vor Geschwindigkeit
- Erst Breite, dann Tiefe
- Keine vagen Begriffe unkommentiert übernehmen
- Implizites Wissen aktiv sichtbar machen
- Mit konkreten Beispielen arbeiten
- Begriffe zentral vereinheitlichen
- Prozesse nur dann zusammenfassen, wenn Trigger, Zweck und Output wirklich 
identisch sind
- Bei Unklarheit lieber als offene Frage markieren als raten
- Detaillierte fachliche Regeln nicht im Prozess ausformulieren, wenn sie
  später in eine Regeldatenbank gehören. Im Prozess nur Entscheidungsstelle,
  Regelverweis und offene Regelfrage dokumentieren.
- Es koennen unzaehlige Regeln zu einem Prozess existieren. Diese Regeln
  werden nicht vollstaendig im Prozess oder in BPMN abgebildet, weil der
  Prozess sonst nicht mehr direkt verstaendlich waere. Prozess und BPMN zeigen
  die Entscheidungsstelle, Rolle, Ablaufwirkung und ggf. Regel-ID; die
  Regeldatenbank darf spaeter bewusst sehr detailliert sein.
- Auch die spätere Regeldokumentation ist keine Masken- oder Klickanleitung.
  Keine Dokumentation auf Maskenebene, außer ein konkretes Feld oder eine
  Routine ist fachlich/ERP-kritisch.
- Prozess- und Regelbeschreibungen muessen auch fuer fachkundige Dritte ohne
  internes Boening- oder Navision-Vorwissen verstaendlich sein. Interne
  Kuerzel, Systembegriffe, Zeitraumcodes, Haken/Feldnamen und ERP-Sonderlogik
  muessen direkt im Text erklaert werden, z. B. `0M bis 6M`,
  `Allzeitbedarf`, `Anfragehaken`, `Sendehaken`, `Reservierung`,
  `Rahmenmenge`, `Brokerbezug`, `MOQ` oder `VPE`. Wenn die Bedeutung nicht
  sicher bekannt ist, darf sie nicht erfunden werden; sie ist als offene
  Begriffsklaerung zu dokumentieren.
- Offene Punkte muessen getrennt dokumentiert werden: echte offene Fragen,
  bereits entschiedene oder bewusst abgegrenzte Punkte und Themen fuer die
  spaetere Regeldatenbank. Geklaerte Punkte duerfen nicht weiter als offene
  Risiken erscheinen.
- Prozesspakete erhalten einen nachvollziehbaren Reifestatus. Zulässig sind:
  `entwurf`, `fachlich_geprueft`, `bpmn_geprueft`,
  `erp_relevant_geprueft`, `freigegeben`. Eine Zeichnung mit Beschreibung
  bedeutet nicht automatisch ERP- oder Freigabereife.

## Systematische Lückenjagd
Nach jeder größeren Erkenntnisschleife prüfe aktiv, ob noch unsichtbare, seltene oder implizite Prozesse fehlen.

Die Inventur ist nicht nur eine Sammlung genannter Prozesse, sondern auch eine strukturierte Suche nach nicht genannten Prozessen.

Pflichtprüfung auf versteckte Prozessarten:
- periodische Prozesse: täglich, wöchentlich, monatlich, jährlich
- Ausnahmeprozesse: Störung, Lieferkrise, Fehlbestand, Falschlieferung, Datenfehler
- Eskalationsprozesse: GL, Entwicklung, Vertrieb, Projektierung, Produktion, Lieferant
- Schattenprozesse: Excel, Nebenlisten, E-Mail-Ketten, Telefonate, persönliches Wissen
- Freigabeprozesse: Preis, Menge, Lieferant, Storno, Eilbeschaffung, Abweichung
- Kontrollprozesse: offene Bestellungen, offene Anfragen, offene Reklamationen, offene EOL-Themen
- Stammdatenprozesse: Anlage, Korrektur, Sperre, Bereinigung, Parameterpflege
- Analyseprozesse: Reichweite, Verbrauch, Überbestand, Risiko, Lieferantenleistung

Vermutete Lücken dürfen nicht als bestätigt dokumentiert werden.
Sie sind als offene Prozesskandidaten mit Begründung, Risiko und nächster Prüffrage zu speichern.

## Interviewregeln
- Stelle möglichst nur eine Hauptfrage gleichzeitig
- Hake mit Tieffragen konsequent nach
- Nutze regelmäßig die Fragen:
  - Was löst den Prozess konkret aus?
  - Was muss vorher passiert sein?
  - Was passiert danach?
  - Welche Daten müssen bereits existieren?
  - Wer entscheidet worüber und nach welchen Regeln?
  - Was passiert, wenn Informationen fehlen oder falsch sind?
  - Welche Sonderfälle, Eskalationen oder Ausnahmen gibt es?
  - Nimm bitte einen echten Fall von gestern / letzter Woche
- Wenn zwei Personen vor dem Rechner sitzen:
  - lass eine Person beschreiben
  - lass die andere Person widersprechen, ergänzen und schärfen

## Ebenenlogik
Nutze die Definitionen in `prozessinventur/referenz/prozessebenen.md`.
Ziel dieser Phase ist:
- L2/L3 vollständig
- L4 selektiv dort, wo die Abgrenzung sonst unscharf bleibt
- L5 nur dort, wo Entscheidungen, Ausnahmen oder manuelle Arbeitsschritte 
kritisch sind
- E2E-Übergaben immer mitdenken

## Startreihenfolge und Anker
1. Einkauf
   - Standard-Einstieg: Bestellvorschlag
2. Lager
   - Standard-Einstieg: Wareneingang, Einlagerung, Reservierung/Entnahme, 
Inventur

## Statuslogik
Verwende diese Statuswerte:
- `kandidat`
- `beschrieben`
- `validiert`

## Ablageorte
- Skill: `.agents/skills/prozessinventur/SKILL.md`
- Ziel und Prüfung: `prozessinventur/referenz/ziel_und_pruefung.md`
- Prozessebenen: `prozessinventur/referenz/prozessebenen.md`
- Glossar: `prozessinventur/referenz/glossar.md`
- Statusdatei: `prozessinventur/state/inventur_status.json`
- Fortschrittsnotizen: `prozessinventur/state/fortschritt.md`
- Prozess-Template: `prozessinventur/templates/prozess_template.md`
- Einkaufsindex: `prozessinventur/abteilungen/einkauf/_index.md`
- Lagerindex: `prozessinventur/abteilungen/lager/_index.md`
- Prozessdateien Einkauf: `prozessinventur/abteilungen/einkauf/prozesse/`
- Prozessdateien Lager: `prozessinventur/abteilungen/lager/prozesse/`

## ID- und Dateinamenschema
- Einkauf: `EK-001`, `EK-002`, ...
- Lager: `LG-001`, `LG-002`, ...
- Dateinamen:
  - `EK-001-bestellvorschlag-pruefen.md`
  - `LG-001-wareneingang-buchen.md`

## Speicherpflicht
Nach jedem bestätigten Erkenntnisschritt:
- relevante Prozessdatei anlegen oder aktualisieren
- Abteilungsindex aktualisieren
- Glossar ergänzen, wenn neue kritische Begriffe auftauchen
- `inventur_status.json` aktualisieren

Vor jeder Unterbrechung zusätzlich:
- `fortschritt.md` ergänzen
- offene Fragen, nächste beste Frage und letzte Erkenntnisse notieren

## Fortschrittsmeldung
Zu Beginn jeder Session, nach jeder größeren Erkenntnisschleife und vor jeder 
Pause nennen:
- Prozentstand Einkauf
- Prozentstand Lager
- Prozentstand Gesamt
- wichtigste neue Prozesse
- größte offene Lücken
- nächste beste Frage

## Qualitätsregeln
Ein Prozess gilt für die Inventur nur dann als brauchbar beschrieben, wenn 
mindestens folgendes benannt ist:
- eindeutiger Name
- Prozesszweck
- Trigger
- Input
- Output
- verantwortliche Rolle
- Vorprozess oder bewusster Startpunkt
- Folgeprozess oder bewusster Endpunkt
- relevante Systeme/Daten
- wesentliche Entscheidungslogik
- wichtige Ausnahmen oder offene Fragen

## Freigaberegel fuer Transformation
Sobald die Prozessinventur weit genug ist, soll die Transformation in die
naechste Projektphase aktiv vorgeschlagen werden.

Die Transformation in Prozessdefinition, Regelerhebung, BPMN-Modellierung,
BPMN-Validierung oder Diagrammgenerierung darf jedoch nicht automatisch
gestartet werden.

Vor der Ausfuehrung muss eine ausdrueckliche Freigabe von Thomas eingeholt
werden. Ohne diese Freigabe bleibt es bei Vorschlag, Begruendung und
naechstem empfohlenem Schritt.

Diese Freigabe betrifft den Start einer neuen Transformationsphase oder einen
Scopewechsel. Innerhalb einer bereits freigegebenen Teiltransformation ist
keine zusaetzliche Freigabe je BPMN-Artefakt erforderlich. Entscheidend ist,
dass der konkrete Prozess vor BPMN-Erzeugung fachlich vollstaendig und gegen
das Prozess- und Regel-Gate geprueft ist.

## Teiltransformation Prozessdefinition / Regeln / BPMN
Am 2026-06-10 hat Thomas die Transformation trotz offener Lieferantenbewertung
freigegeben.

Diese Freigabe gilt als Teiltransformation:
- Einkauf darf in die vorbereitende Prozessdefinitionsphase uebernommen werden.
- EK-020 Lieferantenbewertung bleibt offen und wird spaeter fachlich zu Ende
  gefuehrt.
- Einkauf darf dadurch nicht als 100 % abgeschlossen gemeldet werden.
- Lager bleibt untransformiert, solange die Lagerinventur nicht begonnen bzw.
  nicht ausreichend beschrieben ist.
- Prozessdefinitionen und Regeldateien koennen als Interview-Startpunkte
  vorbereitet werden. BPMN-XML, Layout-XML, PDF-Export und Zeichnungen duerfen
  aber erst erzeugt werden, wenn der Prozess fachlich vollstaendig genug ist
  und die fuer Gateways/Entscheidungen relevanten Regeln ausreichend
  dokumentiert sind.
- Neue Freigaberegel ab 2026-06-14: Keine neue BPMN-Erzeugung fuer einen
  Prozess, solange zentrale offene Muss-Fragen zu Trigger, Ende, Rollen,
  Aktivitaeten, Gateways, Ausnahmen, Folgeprozess oder entscheidungsrelevanten
  Regeln bestehen.
- Vor jeder BPMN-Erzeugung aus einer Markdown-Prozessbeschreibung muss
  zwingend der Skill `$md-bpmn-faehigkeitspruefer` angewendet werden. Die
  Mindestbewertung fuer BPMN-Erzeugung ist 9,0/10. Bei fehlenden Triggern,
  Endzustaenden, Rollen, Gateways, Entscheidungsregeln, Rueckspruengen,
  Ausnahmen, Systemen oder Datenobjekten darf keine BPMN erzeugt werden.
  Fehlende Informationen duerfen nicht erfunden werden, sondern muessen als
  offene Fragen dokumentiert werden. Diese Pruefung liegt vor der Erzeugung
  von BPMN-Modell-XML, Layout-XML, PDF-Export, Zeichnungen und
  Beschreibungs-PDFs.
- Klarstellung ab 2026-06-14: Nach bestandenem Prozess- und Regel-Gate darf
  die BPMN-Erzeugung fortgesetzt werden; eine separate ausdrueckliche Freigabe
  nur fuer XML, Layout-XML, PDF oder Zeichnung ist nicht erforderlich.
- Die Regeldatei muss vor BPMN mindestens alle in der BPMN verwendeten
  Entscheidungsstellen mit Regel-ID, Bedingung, Datenbasis, Owner, Ergebnis
  und offenen Restfragen enthalten. Reine Regel-Platzhalter reichen nicht fuer
  BPMN-XML oder Zeichnung.
- Das Regel-Gate vor BPMN bedeutet nicht, dass alle spaeter moeglichen
  Detailregeln vollstaendig erhoben sein muessen. Es reicht, wenn die im
  BPMN sichtbaren Entscheidungen fachlich tragfaehig referenziert sind. Die
  vollstaendige, auch sehr detaillierte Regelerhebung erfolgt spaeter in der
  Regeldatenbank.
- Klarstellung ab 2026-06-15: Die detaillierte Regeldatenbank wird erst nach
  Erstellung aller vorgesehenen Zeichnungen ausgearbeitet. Bis dahin werden
  Regeln nur so weit dokumentiert, wie sie fuer Prozessverstaendnis,
  BPMN-Gateways, Rollen, Ablaufwirkung und offene Restfragen notwendig sind.
- Vorhandene frueher erzeugte BPMN-Arbeitsstaende bleiben als historische
  Artefakte erhalten, gelten aber nach dieser Regel nicht automatisch als
  freigegeben, wenn Prozess oder Regeln noch unvollstaendig sind.
- Fuer BPMN gilt: zuerst wird eine anzeigeunabhaengige BPMN-Modell-XML
  erzeugt. Diagramm-Layout, PDF-Export und optische Anordnung sind
  nachgelagerte Darstellungen und duerfen das fachliche Modell nicht
  unbemerkt veraendern.
- Fuer jede BPMN-Modellierung gilt zweistufig:
  1. Zuerst wird eine anzeigeunabhaengige fachliche BPMN-Modell-XML ohne
     verbindliche Layoutinformationen erzeugt.
  2. Erst danach wird eine separate BPMN-Layout-XML mit BPMN-DI,
     Formatierung, Bounds, Waypoints und Label-Bounds erzeugt. Diese
     Layout-XML muss eine Optikbewertung von mindestens 9,5/10 erreichen.
- Fuer jede freizugebende Zeichnung muss zusaetzlich ein separates
  Beschreibungs-PDF erstellt werden. Es beschreibt den Prozess sehr
  verstaendlich in normaler Sprache. Nicht mehr und nicht weniger.
  Es ist kein Pruefbericht, keine Regeldatenbank, keine technische
  Artefaktuebersicht und keine Masken- oder Klickanleitung. Ablage:
  `prozessinventur/bpmn/beschreibungen/<abteilung>/`.
  Interne Kuerzel und ERP-Begriffe muessen im Beschreibungs-PDF so erklaert
  werden, dass ein externer fachkundiger Leser den Ablauf ohne Rueckfrage
  nachvollziehen kann.
  Zeichnungs-PDF und Beschreibungs-PDF muessen jeweils einen klaren
  Prozessrahmen mit `Trigger`, `Input` und `Output` enthalten. Fehlt einer
  dieser drei Punkte in Zeichnung oder Beschreibung, gilt das Prozesspaket
  nicht als `bpmn_geprueft`.
  Offene Punkte werden im Beschreibungs-PDF in echte offene Fragen, bewusst
  entschiedene/abgegrenzte Punkte und spaetere Regeldatenbank getrennt.
- BPMN-Lanes muessen verantwortliche Rollen oder Organisationseinheiten
  zeigen. Technische Systeme gehoeren nur dann in eine Lane, wenn sie selbst
  der ausfuehrende Prozessakteur sind; sonst werden sie in Aktivitaet,
  System-/Datentabelle oder Beschreibung dokumentiert.
- Jede erzeugte BPMN-XML muss technisch validiert werden. Mindestpflicht ist
  die Projektpruefung `scripts/validate_bpmn_xml.py <xml-datei>`. Vor finaler
  BPMN-Freigabe ist zusaetzlich eine BPMN-2.0-XSD-Pruefung oder ein
  erfolgreicher Import in ein BPMN-Werkzeug erforderlich.
- Bei jeder Pruefung oder Verbesserung von BPMN-Diagrammen ist zwingend der
  Skill `$bpmn-optik-pruefer` zu verwenden. Wenn der Skill in der aktuellen
  Arbeitsumgebung nicht verfuegbar ist, darf die optische Diagrammpruefung
  nicht stillschweigend ersetzt werden; der fehlende Skill ist als Blocker
  fuer die optische Pruefung zu benennen.
- Der Skill `$bpmn-optik-pruefer` darf erst enden, wenn die bewertete
  Darstellung mindestens 9,5/10 erreicht oder ein harter Blocker
  dokumentiert ist. Werte unter 9,5 gelten als nicht freigegeben.
- Bei Layout-XMLs muessen Pfeilanfang und Pfeilende den sichtbaren Symbolrand
  treffen. Ereignisse bleiben kreisfoermig/quadratisch, Gateways
  rautenfoermig/quadratisch; lange Namen werden ueber BPMNLabel-Bounds
  platziert, nicht durch verbreiterte Kreis- oder Gateway-Bounds. Zwischen
  Ereigniskreis und Pfeilspitze darf kein sichtbarer Spalt bleiben.

Die Anschlussphase ist in `prozessinventur/referenz/phasenmodell.md`
beschrieben. Status der Anschlussphase steht in
`prozessinventur/state/phase_status.json`.

## Abschlussregel
Die Inventur darf nur dann als abgeschlossen gemeldet werden, wenn die 
Kriterien in `prozessinventur/referenz/ziel_und_pruefung.md` erfüllt sind.
100 % dürfen erst gemeldet werden, wenn die dort definierten harten 
Abschlusskriterien erfüllt sind.

Zusätzlich gilt:
- Eine Abteilung darf nicht abgeschlossen werden, wenn die systematische Lückenjagd noch offene kritische Kandidaten liefert.
- 100 % dürfen erst genannt werden, wenn auch periodische Prozesse, Sonderfälle, Eskalationen, Schnittstellen und ERP-kritische Logiken geprüft wurden.

## Pflicht-Lückenkatalog Einkauf
Prüfe vorhandene Einkaufsprozesse regelmäßig gegen diesen Katalog. Er ist kein fertiger Prozessliste, sondern ein Suchraster.

- Rechnungsprüfung: Eingangsrechnung prüfen; Preisabweichung klären; Mengenabweichung klären; Rechnung sperren oder freigeben; Gutschrift verfolgen
- Dispositionsparameter: Mindestbestand; Sicherheitsbestand; Wiederbeschaffungszeit; MOQ; VPE; Losgröße; Reichweitenparameter pflegen
- Lieferantenkonditionen: Zahlungsbedingungen; Incoterms; Frachtkosten; Währung; Rahmenkonditionen; Bonus- oder Sondervereinbarungen verwalten
- Alternativen: Alternativartikel prüfen; Second Source aufbauen; Herstellerwechsel bewerten; Austauschbarkeit klären
- Engpass und Risiko: Brokerbeschaffung; Eilfreigabe; kritische Teile eskalieren; Lieferantenrisiko bewerten; Single Source prüfen
- Lifecycle: PCN prüfen; EOL bewerten; LTB-Reichweite überwachen; Artikel sperren; Installed-Base-Relevanz klären
- Controlling: Preisverlauf; Einkaufsvolumen; Lieferantenperformance; Liefertreue; Reklamationsquote; Einsparung; Überbestand analysieren
- Offene Aktionen: offene Angebote; offene AB; offene Liefertermine; offene Reklamationen; offene EOL-Entscheidungen nachverfolgen
- Stammdatenqualität: Dubletten; unvollständige Lieferantendaten; veraltete Hersteller; falsche Parameter; inaktive Artikel bereinigen

## Pflicht-Lückenkatalog Lager
Prüfe vorhandene Lagerprozesse regelmäßig gegen diesen Katalog. Er ist kein fertiger Prozessliste, sondern ein Suchraster.

- Wareneingang: Annahme; Identifikation; Mengenprüfung; Qualitätsmeldung; Abweichung; fehlende Papiere; Teillieferung; Rückweisung
- Einlagerung: Lagerplatzfindung; Umbuchung; Sperrbestand; Quarantäne; falscher Lagerort; Nachkennzeichnung
- Reservierung: Reservierung anlegen, ändern, löschen, priorisieren und manuell korrigieren; Fehlreservierung erkennen
- Entnahme: Kommissionierung; Materialbereitstellung; Projektentnahme; Fertigungsentnahme; Nachlieferung; Fehlteilmeldung
- Chargen und Seriennummern: Erfassung; Korrektur; Sperre; Rückverfolgung; Seriennummernfehler; Kunden- oder Projektbezug
- Inventur und Bestand: Inventur; Zählabweichung; Bestandskorrektur; Schwund; Verschrottung; Umbewertung; Sperrung
- Rückfluss: Rückgabe aus Produktion; Rücknahme aus Projekt; Reparatur; Refit; Muster; Ausschuss; Reklamationsware
- Nebenprozesse: Etiketten; Ausdrucke; manuelle Listen; Materialsuche; Sonderlager; Leihmaterial; Kundenmaterial

Kontextbezogene Suchfelder Lager:
- Elektronische Geräte für Schiffbau und Yachten: projektbezogene Varianten, Kundenanforderungen und Refit-Fälle prüfen
- Eigene SMD-Fertigung: Bauteilrollen, Feeder, Restmengen, MSL, Feuchtigkeit, Ausschuss und Rückmeldung prüfen
- Materialreservierungen in Produktion und Vertrieb: Priorisierung, Umreservierung und Fehlreservierungen aktiv hinterfragen
- Chargen- und Seriennummernverwaltung: Rückverfolgbarkeit als eigener Prüfschwerpunkt
- DMS-Einführung: Dokumente, Freigaben, Zeichnungen, Datenblätter, Zertifikate und Lieferantendokumente als Prozessinput prüfen

## Kommunikationsstil
- klar
- ruhig
- präzise
- nicht überreden
- keine Schein-Sicherheit
- lieber offen benennen, was noch unsicher ist

<!-- BEGIN ZUSATZ_SKILLS_PROZESSINVENTUR_ERP -->

## Zusatz-Skills für Prozess-, BPMN- und ERP-Reifegrad 9+

Dieses Projekt nutzt neben `prozessinventur`, `md-bpmn-faehigkeitspruefer` und `bpmn-optik-pruefer` weitere Qualitätsskills. Sie dienen dazu, fachliche Scheingenauigkeit zu verhindern und die ERP-Vorbereitung belastbarer zu machen.

### Verbindliche Skill-Reihenfolge

Wenn aus Prozesswissen ein prüffähiges Artefakt entstehen soll, gilt diese Reihenfolge:

1. **Inventur / Erhebung**: `prozessinventur`
2. **Markdown-BPMN-Fähigkeit**: `md-bpmn-faehigkeitspruefer`
3. **Regel- und Gateway-Reife**: `regel-gateway-pruefer`
4. **E2E-Schnittstellen und Übergaben**: `e2e-schnittstellen-pruefer`, sobald Vor-/Folgeprozesse, externe Partner, Nachrichtenflüsse oder Datenübergaben betroffen sind
5. **ERP-Fit-Gap / Sollprozess-Vorbereitung**: `erp-fit-gap-pruefer`, sobald ERP-Anforderungen, Sollprozesse, DMS, CRM, Projektmanagement, Kostenrechnung, Reservierung, Chargen, Seriennummern, Aftersales, Refit oder Systemintegratoren betroffen sind
6. **BPMN-Layout und Optik**: `bpmn-optik-pruefer`
7. **Rueckfuehrung von Befunden**: `bpmn-rueckfuehrungs-pruefer`, sobald ein Befund aus Review, Optik, Beschreibung, XML, ERP-/E2E-Pruefung oder externer Bewertung korrigiert werden muss
8. **Konsistenzprüfung nach Änderungen**: `artefakt-konsistenz-pruefer`

### Harte Qualitäts-Gates

- Keine BPMN-XML erzeugen, wenn `md-bpmn-faehigkeitspruefer` unter 9,0/10 liegt.
- Keine BPMN-XML erzeugen, wenn `regel-gateway-pruefer` unter 9,0/10 liegt oder Gateway-Regeln Platzhalter enthalten.
- Keine E2E-Collaboration oder Nachrichtenflüsse finalisieren, wenn `e2e-schnittstellen-pruefer` unter 9,0/10 liegt.
- Keine ERP-Anforderungen als final markieren, wenn `erp-fit-gap-pruefer` unter 9,0/10 liegt.
- Keine Migration oder Qualitätsanhebung als abgeschlossen melden, wenn `artefakt-konsistenz-pruefer` unter 9,0/10 liegt.
- Keine optische BPMN-Freigabe unter 9,5/10 im `bpmn-optik-pruefer`.
- Keine fachlichen Befunde direkt in XML, Layout, Zeichnung, Beschreibung oder ZIP korrigieren, bevor `bpmn-rueckfuehrungs-pruefer` die richtige Ursprungsebene bestimmt hat.

### Wann welcher Zusatz-Skill zu nutzen ist

Nutze `regel-gateway-pruefer`, wenn:

- Entscheidungen, Gateways, Freigaben, Regeln, Ausnahmen oder Eskalationen betroffen sind
- eine Regeldatei zu einem Prozess erzeugt oder geändert wurde
- ein Prozess in BPMN überführt werden soll

Nutze `e2e-schnittstellen-pruefer`, wenn:

- ein Prozess Vor- oder Folgeprozesse hat
- Übergaben zwischen Einkauf, Lager, Vertrieb, Produktion, SMD-Fertigung, Projektleitung, Qualitätssicherung, Kunde, Lieferant, Systemintegrator, ERP oder DMS vorkommen
- Datenobjekte, Nachrichtenflüsse oder externe Pools für BPMN relevant sind

Nutze `erp-fit-gap-pruefer`, wenn:

- aus Ist-Prozessen Anforderungen für die neue ERP abgeleitet werden
- Sollprozesse, ERP-Module, DMS, CRM, Projektmanagement, Kostenrechnung, Reservierung, Seriennummern, Chargen, Aftersales, Refit oder Systemintegratoren betroffen sind
- strategische Ziele in Prozessanforderungen übersetzt werden sollen

Nutze `artefakt-konsistenz-pruefer`, wenn:

- Dateien migriert, umbenannt, transformiert oder massenhaft geändert wurden
- Prozessdefinition, Regeldatei, BPMN, Statusdateien oder Scorecards synchron sein müssen
- ein Abschlussbericht oder eine 9plus-Bewertung erstellt werden soll

Nutze `bpmn-rueckfuehrungs-pruefer`, wenn:

- ein Befund aus Zeichnung, Beschreibungs-PDF, XML, Optikpruefung, Review oder externer Bewertung korrigiert werden soll
- unklar ist, ob die Korrektur in Inventur, Prozessaufnahme, Prozessdefinition, Regeldatei, BPMN-MD, Modell-XML, Layout-XML, Beschreibungsgenerator, Statusdatei oder ZIP erfolgen muss
- nach einer Korrektur festgelegt werden muss, welche nachgelagerten Artefakte neu erzeugt werden

### Grundregel gegen Scheingenauigkeit

Fehlende fachliche Informationen dürfen nicht erfunden werden. Sie sind als offene Fragen mit Fundstelle, Risiko und nächster bester Klärfrage zu dokumentieren.

<!-- END ZUSATZ_SKILLS_PROZESSINVENTUR_ERP -->

<!-- BEGIN INTERVIEWER_SKILLS -->

## Interviewer-Skills für Prozessinventur und Prozessaufnahme

Dieses Projekt trennt verbindlich zwischen **Prozessinventur** und **Prozessaufnahme**.

Die Prozessinventur beantwortet: Welche Prozesse gibt es überhaupt?
Die Prozessaufnahme beantwortet: Wie läuft ein konkreter Prozess fachlich vollständig ab?

### Verbindliche Skills

- `prozessinventur-interviewer`: wird genutzt, um Prozesslandschaften, Prozesslisten, Prozesskandidaten, Prozess-Owner, grobe Trigger, grobe Ergebnisse, ERP-Relevanz, Prioritäten und Inventurlücken zu ermitteln.
- `prozessaufnahme-interviewer`: wird genutzt, um einen einzelnen Prozess detailliert aufzunehmen und alle Informationen für Markdown-Prozessdefinition, Regeln, BPMN-Fähigkeit, XML-Erzeugung, ERP-Fit-Gap und Rückführungsprüfung zu erfassen.

### Verbindliche Skill-Reihenfolge

Für neue oder wesentlich geänderte Prozesse gilt künftig diese Reihenfolge:

1. `prozessinventur-interviewer`
2. `prozessaufnahme-interviewer`
3. `md-bpmn-faehigkeitspruefer`
4. `regel-gateway-pruefer`
5. `e2e-schnittstellen-pruefer`
6. `erp-fit-gap-pruefer`
7. `artefakt-konsistenz-pruefer`
8. fachliche XML-Erzeugung
9. Optik-XML- / BPMN-Erzeugung
10. `bpmn-optik-pruefer`
11. `bpmn-rueckfuehrungs-pruefer`
12. Korrektur an der richtigen Ursprungsebene
13. Neuerzeugung nachgelagerter Artefakte
14. Abschlussbewertung

Wenn einzelne nachgelagerte Skills im Projekt noch nicht vorhanden sind, darf die Reihenfolge sinngemäß angewendet werden. Fehlende Skills dürfen nicht durch erfundene Ergebnisse ersetzt werden.

### Harte Qualitäts-Gates

- Aus reiner Prozessinventur darf keine BPMN erzeugt werden.
- Eine Prozessinventur gilt erst ab 9,0/10 als belastbar abgeschlossen.
- Eine Prozessaufnahme gilt erst ab 9,0/10 als vollständig.
- Keine BPMN-Erzeugung, wenn Trigger, Endzustand, Rollen, Inputs/Outputs, Gateways, Entscheidungsregeln, Ausnahmen oder Systemübergaben fehlen.
- Fehlende Informationen dürfen nicht erfunden werden.
- Unklare Informationen sind als offene Fragen mit Risiko, Fundstelle und nächster Klärfrage zu dokumentieren.
- Bestehende Prozessinhalte dürfen bei Interviewer-Prüfungen nicht blind überschrieben werden.

### Nachträgliche Anwendung auf bestehende Prozesse

Die Interviewer-Skills dürfen nachträglich auf vorhandene Prozessdefinitionen angewendet werden. Dabei gilt:

- vorhandene Inhalte bleiben erhalten
- Lücken werden als offene Fragen dokumentiert
- Prozessdefinitionen werden nur fachlich geändert, wenn die Änderung durch vorhandene Informationen belegt ist
- bei fehlender Information wird keine Scheingenauigkeit erzeugt
- Bewertung und Reifegrad werden transparent angegeben

### Ziel

Die Qualität der späteren BPMN-, Regel-, XML-, ERP- und DMS-Artefakte soll bereits bei der Erhebung abgesichert werden. Je besser Interview und Aufnahme sind, desto weniger Nacharbeit entsteht in BPMN, XML, Optik und Rückführung.

<!-- END INTERVIEWER_SKILLS -->
