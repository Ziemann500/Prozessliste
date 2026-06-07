# Ziel und Prüfung der Prozessinventur

## Zielbild
Diese Phase liefert für Einkauf und Lager eine möglichst vollständige, 
hierarchisch geordnete Prozessliste.
Sie ist ausdrücklich eine Inventurphase.
Sie dient als Grundlage für ein späteres Projekt der vertieften 
Prozessinterviews und ggf. nachgelagerter Modellierung.

## Ergebnis, das am Ende vorliegen muss
1. Eine belastbare Liste aller relevanten L2/L3-Prozesse je Abteilung
2. Sichtbare E2E-Übergaben und Hand-offs
3. Für jeden Prozess die wesentlichen Bestandteile
4. Gekennzeichnete offene Fragen
5. Ein Glossar für kritische Begriffe
6. Ein dokumentierter Fortschrittsstand mit Prozentwerten

## Wesentliche Bestandteile je Prozess
Pflichtfelder:
- ID
- Abteilung
- Ebene
- Prozessname
- Zweck / Ergebnis
- Trigger
- Input
- Output
- verantwortliche Rolle / Owner
- Vorprozess oder bewusster Startpunkt
- Folgeprozess oder bewusster Endpunkt
- relevante Systeme / Datenquellen
- wesentliche Entscheidungslogik
- relevante Varianten / Ausnahmen
- offene Fragen
- Status (`kandidat`, `beschrieben`, `validiert`)

## Zielebene der Inventur
- E2E-Overlay mitdenken
- L2/L3 vollständig erfassen
- L4 selektiv dort erfassen, wo Abgrenzung, Übergabe oder Automatisierung 
sonst unklar bleiben
- L5 nur bei kritischen Regeln, Sonderfällen oder manuell geprägten 
Einzelschritten

## Pflichtcluster Einkauf
Ein Pflichtcluster gilt als abgedeckt, wenn mindestens ein belastbar 
beschriebener L2/L3-Prozess dazu vorliegt.

1. Bedarf und Entstehung im Bestellvorschlag
2. Prüfung, Priorisierung und Mengenfestlegung
3. Anfragewesen / RFQ
4. Lieferanten- und Herstellerauswahl
5. Bestellung / Freigabe / Auslösung
6. Terminverfolgung / Engpass / Fehlteile / Eskalation
7. Stammdaten / Preise / Konditionen / Zuordnungslogik
8. Reklamationen, Sonderfälle und Abweichungen

## Pflichtcluster Lager
Ein Pflichtcluster gilt als abgedeckt, wenn mindestens ein belastbar 
beschriebener L2/L3-Prozess dazu vorliegt.

1. Wareneingang
2. Prüfung, Buchung und Klärfälle
3. Einlagerung und Lagerplatzlogik
4. Reservierung, Entnahme, Umlagerung
5. Kommissionierung und Bereitstellung
6. Rückgaben, Sperrbestand, Sonderbestände
7. Inventur und Bestandskorrekturen
8. Auslagerung, Versand oder interne Übergabe

## Prozentlogik
Die Prozentwerte sind bewusst heuristische Arbeitswerte.
Sie sollen die Vollständigkeit der Inventur sichtbar machen, nicht eine 
absolute Wahrheit behaupten.

### Formel je Abteilung
Abteilungsstand = gerundet auf ganze Prozent:

- 35 % Themenabdeckung
- 25 % Pflichtfeldabdeckung
- 15 % Schnittstellenabdeckung
- 15 % Bestätigungsgrad
- 10 % Sättigungsgrad

### Definition der Teilwerte

#### Themenabdeckung
`Themenabdeckung = (abgedeckte Pflichtcluster / 8) * 100`

#### Pflichtfeldabdeckung
Pflichtfeldabdeckung ist der Durchschnitt über alle Prozessdateien der 
Abteilung.
Ein Prozess zählt für diesen Wert nur, wenn er mindestens Status 
`beschrieben` hat.

Empfohlene Zählweise:
- 1 Punkt je ausgefülltem Pflichtfeld
- maximal 15 Punkte pro Prozess
- Prozesswert = (erreichte Punkte / 15) * 100
- Abteilungswert = Durchschnitt aller Prozesswerte

#### Schnittstellenabdeckung
Ein Prozess erhält für die Schnittstellenabdeckung nur dann volle Punkte, 
wenn mindestens folgendes klar ist:
- Vorprozess oder bewusster Startpunkt
- Folgeprozess oder bewusster Endpunkt
- verantwortliche Rolle
- beteiligte Abteilung oder externer Partner, wenn der Handoff 
abteilungsübergreifend ist

Abteilungswert = Durchschnitt dieser Prozesswerte über alle Prozesse mit 
Status `beschrieben` oder `validiert`.

#### Bestätigungsgrad
Ein Prozess gilt als bestätigt, wenn:
- ein konkretes reales Beispiel genannt wurde
- keine zentrale Unklarheit in Trigger, Input oder Output offen ist
- die Beschreibung durch Rückfrage oder Gegenprüfung gehalten hat

`Bestätigungsgrad = (bestätigte Prozesse / beschriebene Prozesse) * 100`

Wenn noch keine Prozesse beschrieben sind, ist der Wert 0.

#### Sättigungsgrad
Der Sättigungsgrad zeigt, ob die Inventur noch neue Kernprozesse 
hervorbringt.

- 0 %: noch keine Challenge-Runde durchgeführt
- 50 %: eine Challenge-Runde durchgeführt, dabei aber noch neue L2/L3-
Prozesse gefunden
- 75 %: eine Challenge-Runde ohne neuen Kernprozess
- 100 %: zwei aufeinanderfolgende Challenge-Runden ohne neuen L2/L3-Prozess

## Gesamtprozent
Gesamt = Durchschnitt der Prozentwerte von Einkauf und Lager.
Solange nur eine Abteilung aktiv bearbeitet wird, kann Gesamt trotzdem als 
Mittel über beide Bereiche geführt werden; nicht gestartete Bereiche bleiben 
dann bei 0 % sichtbar.

## Harte Abschlusskriterien je Abteilung
Eine Abteilung darf erst als abgeschlossen gelten, wenn alle folgenden 
Bedingungen erfüllt sind:

1. alle 8 Pflichtcluster sind abgedeckt
2. alle identifizierten L2/L3-Prozesse haben mindestens Status `beschrieben`
3. kritische Kernprozesse haben Status `validiert`
4. für jeden beschriebenen Prozess sind Trigger, Input, Output, Rolle, Vor-/
Folgeprozess und Systeme benannt
5. keine offenen kritischen Begriffe im Glossar
6. mindestens zwei Challenge-Runden wurden durchgeführt
7. in den letzten zwei Challenge-Runden wurden keine neuen L2/L3-Kernprozesse 
mehr identifiziert
8. offene Restfragen sind nicht inventurrelevant, sondern vertiefungsrelevant 
und als solche markiert

## Harte Abschlusskriterien Gesamt
Die Gesamtinventur darf erst als abgeschlossen gelten, wenn:
- Einkauf abgeschlossen ist
- Lager abgeschlossen ist
- die wichtigsten Übergaben zwischen beiden Bereichen sichtbar dokumentiert 
sind
- `inventur_status.json` und `fortschritt.md` den finalen Stand enthalten

## Mindestinterpretation der Statuswerte
- `kandidat`: Prozessname und grobe Einordnung bekannt
- `beschrieben`: Pflichtfelder für die Inventur ausreichend gefüllt
- `validiert`: mit realem Beispiel und Gegenprüfung bestätigt

## Regel bei Unsicherheit
Wenn unklar ist, ob ein neuer Prozess ein eigenständiger L2/L3-Prozess oder 
nur eine Variante ist:
- zunächst als eigener Kandidat erfassen
- erst nach Klärung zusammenführen oder herabstufen
