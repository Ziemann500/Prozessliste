# Regel- und Gateway-Pruefung EK-015

## Ergebnis
- Score: 9,3/10
- Status: freigegeben
- BPMN-Erzeugung erlaubt: ja

## Blocker
| ID | Fundstelle | Problem | Erforderliche Klaerung |
|---|---|---|---|
| - | - | keine Blocker | - |

## Hinweise
| ID | Fundstelle | Hinweis | Empfehlung |
|---|---|---|---|
| H1 | REG-EK-015-006 / gw2 | Die Weiterleitung von Zusatzbedingungen folgt keiner festen Kriterienregel, sondern der Einschaetzung der Person, die Angebote eintraegt. | In BPMN als Ja/Nein-Gateway mit Regelverweis auf die Ermessensentscheidung darstellen, keine Kriterien erfinden. |
| H2 | REG-EK-015-008 / Kontrollpfad | Der genaue Rhythmus fuer das Schliessen alter Anfragen ist noch offen. | Als offene Restfrage dokumentieren; fuer die BPMN-Grundmodellierung reicht der bestaetigte periodische Kontrollpfad. |

## Gateway-Matrix
| Gateway-ID | Frage | Typ | Ausgaenge vollstaendig? | Regel-Refs belastbar? | Status |
|---|---|---|---|---|---|
| gw1 | Welche Ruecklaufart liegt vor? | XOR | ja: Excel-Mail, PDF/Mail ohne Excel, Telefonpreis | ja, REG-EK-015-002 | freigegeben |
| gw2 | Weiterleitung nach Einschaetzung noetig? | XOR | ja: ja/nein | ja, REG-EK-015-006 | freigegeben |
| gw3 | Kann die Datei importiert werden? | XOR | ja: ja/nein | ja, REG-EK-015-004 | freigegeben |
| gw4 | Kann der Einkauf den Importfehler loesen? | XOR | ja: ja/nein | ja, REG-EK-015-004 | freigegeben |

## Naechste beste Interviewfragen
1. In welchem Rhythmus werden alte Anfragen geschlossen?

## Begruendung
Alle sichtbaren BPMN-Entscheidungen haben eine Entscheidungsfrage, eindeutige Ausgaenge, eine verantwortliche Rolle, eine Datenbasis, einen Regelverweis und eine beschriebene Ablaufwirkung. PDF-Angebote und Mails ohne Excel sind als nicht importfaehiger manueller Pfad dokumentiert. Die Ermessensentscheidung bei Zusatzbedingungen ist fachlich bestaetigt und wird nicht durch erfundene Detailkriterien ersetzt.
