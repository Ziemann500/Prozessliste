# MD-BPMN-Faehigkeitspruefung

- Prozess: EK-015 / Angebotspreise erfassen
- Datei: `prozessinventur/prozessdefinitionen/einkauf/EK-015-angebotspreise-erfassen.md`
- Score: 9,4/10
- Status: freigegeben_fuer_bpmn

## Harte Sperrkriterien
- keine

## Fehlende Informationen / offene Fragen
- In welchem Rhythmus werden alte Anfragen geschlossen? Diese Restfrage betrifft den genauen Takt des Kontrollpfads, nicht Start, Ende, Rollen, Hauptaktivitaeten, Gateways, Datenobjekte oder Folgeprozess.

## Bewertung
| Prueffeld | Punkte | Begruendung |
|---|---:|---|
| Trigger und Prozessgrenze Start klar | 1,0/1,0 | Angebotsantwort liegt vor, per Mail oder telefonisch. |
| Endzustand / Endzustaende klar | 1,0/1,0 | Anfrage ist geschlossen; alter Kontrollpfad endet ebenfalls mit geschlossener Anfrage. |
| Rollen / Lanes fachlich korrekt | 0,9/1,0 | Angebotsbearbeitung Einkauf, verantwortlicher Einkaeufer, ERP-Verantwortlicher und Import-Routine sind abgegrenzt. |
| Aktivitaeten vollstaendig und geordnet | 1,0/1,0 | Importpfad fuer Excel, manuelle Erfassung fuer PDF/Mail ohne Excel, Telefonpfad, Importfehler und Kontrollpfad sind beschrieben. |
| Gateways / Entscheidungen klar | 1,0/1,0 | Ruecklaufart, Weiterleitung, Importerfolg und Fehlerklaerung sind als Entscheidungen modellierbar. |
| Entscheidungsregeln / Regelverweise tragfaehig | 1,35/1,5 | Alle Gateways verweisen auf Regeln; Weiterleitung ist bewusst als Ermessensentscheidung dokumentiert. |
| Varianten / Ausnahmen / Abbruchpfade sichtbar | 0,9/1,0 | Excel, schriftliche Mail, Telefon, Importfehler und alte Anfragen sind sichtbar. |
| Systeme und Datenobjekte benannt | 1,0/1,0 | Navision, E-Mail, Import-Routine, Excel-Datei, schriftliches Angebot und Telefonpreis sind dokumentiert. |
| Vor- und Folgeprozesse sauber abgegrenzt | 0,75/0,75 | Vorprozesse EK-004/EK-011 und Folgeprozess EK-005 sind benannt. |
| BPMN-Notation technisch plausibel | 0,5/0,75 | Tabellen sind vollstaendig; Validierung per Skript bleibt nachfolgender technischer Schritt. |

## Hinweise fuer BPMN-Erzeugung
- Die technische Systemfunktion `Import-Routine / Navision` darf als ausfuehrende Lane fuer den Service-Task verwendet werden, weil sie im Importpfad selbst ausfuehrender Akteur ist.
- Der separate Startpfad `Alte Anfrage offen` ist als periodischer Kontrollpfad modellierbar.
- PDF-Angebote und Mails ohne Excel sind nicht importfaehig und gehoeren direkt in den manuellen Erfassungspfad, nicht in den Importfehlerpfad.
- Die Regel zur Weiterleitung von Zusatzbedingungen darf nicht als feste Kriterienlogik erfunden werden; sie bleibt eine bestaetigte Ermessensentscheidung der erfassenden Person.
