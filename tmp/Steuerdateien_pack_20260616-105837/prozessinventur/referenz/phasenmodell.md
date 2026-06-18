# Phasenmodell Prozessinventur, Prozessdefinition, Regeln und BPMN

## Zweck
Dieses Dokument trennt die bisherigen Inventurarbeiten von der anschliessenden Prozessdefinitionsphase.
Die Trennung verhindert, dass noch offene Inventurfragen vorschnell als BPMN-reife Prozessmodelle erscheinen.

## Phase 1: Prozessinventur
Ziel: Prozesse moeglichst vollstaendig identifizieren und grob beschreiben.
Ablage: `prozessinventur/abteilungen/<abteilung>/prozesse/`.

Ergebnis je Prozess:
- Name, Zweck, Trigger, Input, Output,
- Owner und beteiligte Rollen,
- Vor- und Folgeprozess,
- Systeme und Daten,
- Entscheidungen, Regeln, Varianten und offene Fragen.

## Gate 1: Freigabe zur Prozessdefinition
Eine Abteilung ist erst freigegeben, wenn die harten Kriterien aus `ziel_und_pruefung.md` erfuellt sind.
Fuer Einkauf gilt zusaetzlich:
- alle Pflichtcluster sind geprueft oder begruendet ausgeschlossen,
- keine kritischen offenen Prozesskandidaten ohne naechste Prueffrage,
- Lueckenjagd hat keine neuen L2/L3-Prozesse mehr geliefert,
- der Einkaufsindex und `inventur_status.json` melden Abschluss.

Aktueller Stand am 2026-06-10: Einkauf ist durch Thomas als Teiltransformation
zur vorbereitenden Prozessdefinition freigegeben. EK-020 Lieferantenbewertung
bleibt offen und verhindert weiterhin eine Abschlussmeldung mit 100 %.

Diese Teilfreigabe erlaubt:
- vorbereitende Prozessdefinitionsdateien fuer Einkauf,
- vorbereitende Regeldateien,
- BPMN-Struktur, Templates und Validierungsskripte,
- interviewgestuetzte Weiterarbeit an einzelnen Einkaufsprozessen.

Diese Teilfreigabe erlaubt noch nicht:
- finale Abschlussmeldung Einkauf,
- finale BPMN-Validierung aller Einkaufsprozesse,
- Gesamtabschluss der Inventur,
- Transformation Lager.

## Phase 2: Prozessdefinitionsinterview
Ziel: Aus jedem inventarisierten Prozess eine BPMN-faehige Prozessdefinition machen.
Ablage: `prozessinventur/prozessdefinitionen/<abteilung>/`.

Arbeitsweise:
1. Genau einen Prozess auswaehlen.
2. Inventurdatei lesen.
3. Definition nach `prozess_definition_template.md` befragen.
4. Modellierbare BPMN-MD-Notation erstellen.
5. Offene Punkte explizit markieren.

## Phase 3: Regelinterview
Ziel: Prozessregeln und uebergreifende Regeln aus Entscheidungen und Ausnahmen herausarbeiten.
Ablage:
- `prozessinventur/regeln/prozessregeln/<abteilung>/`
- `prozessinventur/regeln/uebergreifend/`

Regeln werden nicht als Maskenanleitung dokumentiert, sondern als fachliche Entscheidungs- oder Berechnungslogik.

Die Regeldatenbank darf spaeter sehr detailliert sein. Ein Prozess kann
unzaehlige Detailregeln, Grenzwerte, Ausnahmen, Prioritaeten und
Berechnungslogiken haben. Diese Detailtiefe gehoert nicht vollstaendig in
Prozessdefinition oder BPMN, sondern in die Regelphase.

Die detaillierte Regeldokumentation erfolgt gesammelt in dieser Phase bzw.
spaeter, wenn der Prozessfluss stabil ist. Fuer vorbereitende Interviews
duerfen Regeldateien Platzhalter oder vorlaeufige Arbeitsnotizen enthalten.
Fuer BPMN-XML, Layout-XML, PDF-Export oder Zeichnung reicht das nicht mehr:
Vor der BPMN-Erzeugung muessen alle entscheidungsrelevanten Regeln mindestens
mit Regel-ID, Bedingung, Datenbasis, Owner, Ergebnis im Prozess und offenen
Restfragen dokumentiert sein.

Dieses Mindestniveau vor BPMN bedeutet nicht, dass alle moeglichen
Detailregeln bereits vollstaendig erhoben sein muessen. Es bedeutet nur, dass
die im BPMN sichtbaren Entscheidungen so weit verstanden sind, dass der
Prozessfluss korrekt modelliert werden kann.

Klarstellung 2026-06-15: Die detaillierte Regeldatenbank wird erst nach
Erstellung aller vorgesehenen Zeichnungen ausgearbeitet. Bis dahin werden
Regeldateien nur so weit gefuellt, dass Prozessfluss, BPMN-Gateways,
Rollenverantwortung, Ablaufwirkung und offene Restfragen tragfaehig
dokumentiert sind. Detailregeln, Grenzwerte, Berechnungsformeln,
Prioritaetslogiken und seltene Spezialfaelle werden fuer die spaetere
Regeldatenbank gesammelt, aber nicht vor jeder Zeichnung vollstaendig
ausmodelliert.

## Phase 4: BPMN-Notation, XML und Zeichnung
Ziel: Aus der Markdown-Definition eine BPMN-konforme Notation und danach eine importierbare Zeichnung erzeugen.

Ablauf:
1. Prozessdefinition auf Vollstaendigkeit pruefen: keine zentralen offenen Muss-Fragen zu Start, Ende, Rollen, Aktivitaeten, Gateways, Varianten/Ausnahmen oder Folgeprozess.
2. Regeldatei pruefen: alle fuer BPMN-Gateways und entscheidungsrelevante Aktivitaeten benoetigten Regeln sind ausreichend dokumentiert.
3. Erst nach bestandenem Prozess- und Regel-Gate BPMN-MD-Notation in der Prozessdefinitionsdatei pflegen oder freigeben.
4. `scripts/bpmn_from_process_md.py --validate-only <datei>` ausfuehren.
5. Zuerst eine anzeigeunabhaengige BPMN-Modell-XML erzeugen.
6. Die erzeugte XML mit `scripts/validate_bpmn_xml.py <xml-datei>` gegen die Projekt-BPMN-Basisregeln pruefen.
7. Fuer finale Freigabe zusaetzlich XSD-Konformitaet oder Import in ein BPMN-Werkzeug pruefen.
8. Erst danach eine separate BPMN-Layout-XML mit BPMN-DI unter `prozessinventur/bpmn/layout_xml/<abteilung>/` erzeugen.
9. Die Layout-XML mit `scripts/validate_bpmn_xml.py <layout-xml-datei>` pruefen und fuer finale Freigabe zusaetzlich XSD-Konformitaet oder Import in ein BPMN-Werkzeug pruefen.
10. Fuer jede optische Pruefung oder Verbesserung der BPMN-Layout-XML zwingend den Skill `$bpmn-optik-pruefer` verwenden. Ist der Skill nicht verfuegbar, ist die optische Pruefung blockiert und so zu dokumentieren.
11. Layoutprobleme nur in der Layout-XML korrigieren, ohne das fachliche Modell unbemerkt zu veraendern.
12. Den Skill-Zyklus erst beenden, wenn mindestens 9,5/10 erreicht sind oder ein harter Blocker dokumentiert ist.
13. Nach PDF-Zeichnung und bestandener Optikpruefung ein separates Beschreibungs-PDF aus der Prozessdefinitions-MD und der Zeichnungs-PDF erzeugen. Dieses PDF muss den fachlichen Ablauf schrittweise so beschreiben, dass ein fachkundiger Dritter den Prozess ohne Interviewkontext verstehen kann.
14. `bpmn_status` erst danach auf `layout_xml_95_geprueft` bzw. `layout_xml_95_toolimport_bestanden` setzen.

Regel:
- Die BPMN-Modell-XML ist zuerst fachliches Modell, nicht Zeichnung.
- Eine zusaetzliche manuelle Freigabe nach bestandenem Prozess- und Regel-Gate ist fuer BPMN-Erzeugung nicht erforderlich; wichtig ist die dokumentierte fachliche Vollstaendigkeit und technische Pruefung.
- Diagramm-Koordinaten, PDF-Layout und optische Anordnung sind abgeleitete Darstellungen.
- Anzeigeinformationen duerfen nur in einer separaten Layout-XML ergaenzt werden, z. B. mit `--with-di` oder durch ein BPMN-Werkzeug.
- Jede BPMN-XML braucht eine technische Projektpruefung; finale BPMN-Freigabe braucht zusaetzlich XSD- oder Tool-Konformitaet.
- BPMN darf Regel-IDs nur referenzieren, wenn die zugehoerige Regeldatei fuer diese Entscheidungsstelle ausreichend gefuellt ist. Reine Platzhalterregeln sind ein Blocker fuer XML und Zeichnung.
- BPMN ist keine Regeldatenbank. Es zeigt Entscheidungspunkte und Ablaufwirkung; die vollstaendige Detaillogik wird nach Erstellung aller vorgesehenen Zeichnungen in der Regeldatenbank gepflegt.
- Zu jeder freizugebenden Zeichnung gehoert ein separates Beschreibungs-PDF
  unter `prozessinventur/bpmn/beschreibungen/<abteilung>/`. Es wird aus der
  jeweiligen Prozessdefinitions-MD abgeleitet und beschreibt den fachlichen
  Ablauf in normaler Sprache Schritt fuer Schritt. Ein Dritter muss erkennen
  koennen, wer handelt, was fachlich passiert, welche Eingabe genutzt wird,
  welches Ergebnis entsteht und welche Entscheidung bzw. welcher Folgeschritt
  daraus folgt.
- Das PDF enthaelt ausserdem Prozess-ID/name, Zweck, Start/Ende,
  Vor-/Folgeprozess, Rollen/Lanes, Gateways/Entscheidungen mit
  Regelverweisen, Varianten/Ausnahmen, offene Restfragen, technische
  Pruefstaende sowie die zugehoerige BPMN-Zeichnung.
- Das Beschreibungs-PDF ist keine Detailregeldatenbank und keine
  Masken-/Klickanleitung. Es dokumentiert den gezeichneten Prozess sorgfaeltig
  auf Basis der MD-Inhalte und der fuer BPMN sichtbaren Regelverweise.
- Optische Diagrammpruefung und Layoutverbesserung erfolgen nur mit `$bpmn-optik-pruefer`; ohne verfuegbaren Skill wird kein Ersatzverfahren als geprueft markiert.
- Unter 9,5/10 ist keine optische Freigabe erlaubt.
