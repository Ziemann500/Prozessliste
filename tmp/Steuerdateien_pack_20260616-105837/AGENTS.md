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
  Beschreibungs-PDF erstellt werden. Es wird aus der jeweiligen
  Prozessdefinitions-MD abgeleitet und muss den fachlichen Ablauf in normaler
  Sprache Schritt fuer Schritt so beschreiben, dass ein fachkundiger Dritter
  den Prozess ohne Interviewkontext verstehen kann. Je Schritt muss erkennbar
  sein: wer handelt, was passiert, welche Eingabe genutzt wird, welches
  Ergebnis entsteht und welche Entscheidung bzw. welcher Folgeschritt daraus
  folgt. Das PDF enthaelt ausserdem mindestens Prozess-ID/name, Zweck,
  Start/Ende, Vor-/Folgeprozess, Rollen/Lanes,
  Gateways/Entscheidungen mit Regelverweisen, Varianten/Ausnahmen, offene
  Restfragen, technische Pruefstaende sowie die zugehoerige BPMN-Zeichnung.
  Ablage:
  `prozessinventur/bpmn/beschreibungen/<abteilung>/`.
- Das Beschreibungs-PDF ist ein Pflichtartefakt nach PDF-Zeichnung und
  Optikpruefung. Es ersetzt keine spaetere Detailregeldatenbank; es nutzt die
  MD-Inhalte, Regelverweise und das BPMN-Mindestniveau fuer sichtbare
  Entscheidungen.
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
