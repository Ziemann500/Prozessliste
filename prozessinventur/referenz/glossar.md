# Glossar

| Begriff | Vorläufige Definition | Gültig für | Status | Quelle / Beispiel |
|---|---|---|---|---|
| Bestellvorschlag | Navision-Liste, die aus dem Output des Materialwirtschaft-Planungslaufs erzeugt wird. Es koennen beliebig viele Bestellvorschlaege geoeffnet werden; EK-001 zeigt nur Bedarfe an, deren Nummer noch in keinem anderen Bestellvorschlag enthalten ist. | Einkauf / Materialwirtschaft | vorlaeufig | Thomas 2026-06-13 |
| Menge in Anfrage | Feld bzw. Flowfield im Bestellvorschlag, das offene Anfragemengen sichtbar macht. Per Drilldown sieht der Einkaeufer alle offenen Anfragen und erkennt, fuer welche Lieferanten Angebote fehlen. | Einkauf | vorlaeufig | Thomas 2026-06-15 |
| Bedarf | tbd | Einkauf/Lager | offen | |
| Anfrage | tbd | Einkauf | offen | |
| Bestellung | tbd | Einkauf | offen | |
| Lieferant | tbd | Einkauf/Lager | offen | |
| Hersteller | tbd | Einkauf | offen | |
| Herstellerbezeichnung | Ein freigegebener oder gesperrter Eintrag je Hersteller-Typ für einen Artikel. Wird von Entwicklung angelegt und freigegeben/gesperrt. Grundlage für die Lieferantenzeilen. Navision-Tabelle: eigene Tabelle unterhalb des Artikels. | Einkauf | vorläufig | Thomas 2026-05-14 |
| Lieferantenzeile | Eintrag je Lieferant unterhalb eines Artikels. Verweist auf eine Herstellerbezeichnungszeile (per Primärschlüssel). Owner: Einkauf. Grundlage für Anfragen und Bestellungen. | Einkauf | vorläufig | Thomas 2026-05-14 |
| Preiszeile | Eintrag je Staffel unterhalb einer Lieferantenzeile. Enthält MOQ, VPE und Staffelpreise. Es kann mehrere Preiszeilen je Lieferantenzeile geben (Mengenstaffel). | Einkauf | vorläufig | Thomas 2026-05-14 |
| Preisdatenbank | Datenbasis mit Lieferanten-/Preiszeilen, Staffelpreisen, MOQ, VPE und Lieferzeiten. Wird als relevante Datenbasis fuer MW-001 Planungslauf und Einkaufsfolgeprozesse verwendet. | Einkauf / Materialwirtschaft | vorlaeufig | Thomas 2026-06-13 |
| MOQ | Mindestbestellmenge (Minimum Order Quantity). Steht in der Preiszeile je Beschaffungsalternative — nicht am Artikel selbst. | Einkauf | vorläufig | Thomas 2026-05-14 |
| VPE | Verpackungseinheit. Steht in der Preiszeile je Beschaffungsalternative — nicht am Artikel selbst. Bestellmenge muss in der Regel ein Vielfaches der VPE sein. | Einkauf | vorläufig | Thomas 2026-05-14 |
| Sicherheitsbestand | Puffermenge am Artikel in Navision, die vom Einkauf reaktiv eingetragen wird (z. B. bei hohen Lieferzeiten). Wird alle paar Monate auf Sinnhaftigkeit geprüft. Fließt in den Bestellvorschlag ein. | Einkauf | vorläufig | Thomas 2026-05-14 |
| freigegebener Herstellerartikel | Herstellerbezeichnung mit Status "freigegeben" — Voraussetzung dafür, dass ein Artikel bestellt werden darf. Owner: Entwicklung. | Einkauf | vorläufig | Thomas 2026-05-14 |
| Vertragsdistributor | Autorisierter Händler eines Herstellers. Elektronik darf grundsätzlich nur dort gekauft werden. Broker-Kauf ist nur bei Beschaffungsproblem zulässig. | Einkauf | vorläufig | Thomas 2026-05-14 |
| Broker | Nicht-autorisierter Händler für Elektronikbauteile. Nur bei Beschaffungsproblemen zulässig. Ware geht beim WE direkt zur Entwicklung zur Prüfung. | Einkauf | vorläufig | Thomas 2026-05-14 |
| Datecode | Herstellungsdatumscode auf Elektronikbauteilen. Bei sehr altem Datecode muss Entwicklung die Ware vor Bestellung freigeben (Broker-Beschaffung). | Einkauf | vorläufig | Thomas 2026-05-14 |
| Wareneingang | tbd | Lager | offen | Startanker |
| Reservierung | Systemische Zuordnung von Bedarf bzw. Materialbezug. Manuell als MW-002 verwaltet. Der naechtliche MW-003 nutzt bereits angelegte Reservierungen, Verkaufsauftraege, Fertigungsauftraege, Bestellungen und Lagerbestaende als Input und erzeugt daraus eine aktualisierte Reservierungsliste mit neuen und geaenderten Reservierungen. MW-004 fuehrt automatische Reservierungen im Tagesverlauf durch. | Einkauf / Materialwirtschaft / Lager | vorlaeufig | Thomas 2026-06-13 |
| Reservierungsregeln | Fachliche Regeln, anhand derer MW-003 und MW-004 entscheiden, welche Reservierungen tatsaechlich angelegt oder geaendert werden. Details gehoeren spaeter in die Regeldokumentation, nicht in die Prozessbeschreibung. | Materialwirtschaft / Einkauf | offen | Thomas 2026-06-13 |
| Lagerplatz | tbd | Lager | offen | |
| Sperrbestand | tbd | Lager | offen | |
| Bestandskorrektur | tbd | Lager | offen | |
| FIBU | Finanzbuchhaltung; pflegt teilweise Lieferantenstamm- und Konditionsdaten gemeinsam bzw. abgegrenzt mit dem Einkauf. | Einkauf / Buchhaltung | vorlaeufig | Thomas 2026-06-08 |
| Lieferantenuebersicht | Jederzeit aufrufbare Auswertung/Uebersicht, in der die Umsaetze des Jahres je Lieferant sichtbar sind. Grundlage fuer die Bestimmung der 10 groessten Lieferanten, die staendig beobachtet werden. | Einkauf | vorlaeufig | Thomas 2026-06-09 |
| Kreditorenkarte | Navision-Stammdatensatz eines Lieferanten/Kreditors. Enthaelt u. a. das Feld "Sperre", mit dem ein Lieferant bei Bedarf gesperrt werden kann. | Einkauf / FIBU | vorlaeufig | Thomas 2026-06-09 |
| Kreditor-Eigenschaft "Nicht anfragen" | Eigenschaft auf der Kreditorenkarte, durch die der Kreditor nicht ueber die automatische Anfrage-Routine angefragt wird. Bei Brokern wird "Nicht anfragen" hinterlegt; Anfragen an Broker werden manuell erstellt. | Einkauf | vorlaeufig | Thomas 2026-06-16 |
| Erweiterung des Lieferantenkatalogs | Navision-Funktion im Kontext der Hersteller-Lieferantenmatrix. Beim regelmaessigen Aufruf verschwinden automatisch erzeugte Lieferantenzeilen zeitverzoegert, wenn die zugrunde liegende Matrixzuordnung entfernt wurde. Die Funktion wird einmal woechentlich von einem Einkaeufer aufgerufen. | Einkauf | vorlaeufig | Thomas 2026-06-16 |
| Abweichung vom Soll | Allgemeiner, nicht einkaufsspezifischer Prozess fuer Faelle, in denen Dinge schief gehen. Ursache wird ermittelt und Prozesse werden angepasst, damit das Problem nicht erneut auftritt. Kann auch im Einkauf verwendet werden. | uebergreifend | vorlaeufig | Thomas 2026-06-09 |
| CWA | Programm zur Dokumentation der Prozesse in BPMN und operatives Programm fuer Einkaufsworkflows bei Sonderbestellungen. Sonderbestellungs-Bedarfsmeldungen werden dort beantragt und genehmigt, danach manuell in Navision uebertragen. | Prozessdokumentation / Einkauf | vorlaeufig | Thomas 2026-06-10 |
| Wiederbeschaffungszeit | Zeit in Wochen, die fuer die Wiederbeschaffung eines bevorrateten Teils angesetzt wird. Wird fuer die Berechnung der Bevorratungsmenge, den Liefertermin der Nachbestellung und als relevante Datenbasis fuer MW-001 genutzt. Einkauf ueberprueft sie alle paar Monate. | Einkauf / Materialwirtschaft | vorlaeufig | Thomas 2026-06-13 |
| Bevorratungsmenge | Rechnerische Zielmenge fuer bevorratete Teile: 2 mal Wiederbeschaffungszeit in Wochen, geteilt durch 52, multipliziert mit dem Jahresverkauf. | Einkauf | vorlaeufig | Thomas 2026-06-10 |
| Bevorratungsauftrag | Fiktiver Verkaufsauftrag mit Liefertermin 2050, auf dem die berechnete Bevorratungsmenge eingetragen und freie Bestaende nach Vorrangreservierung fuer aktuelle Verkaufsauftraege reserviert werden. | Einkauf | vorlaeufig | Thomas 2026-06-10 |
| Wiederbeschaffungsmenge | Vom System angezeigte Menge, die bei automatisch erkannter Unterdeckung der Bevorratung wiederbeschafft werden soll. | Einkauf | vorlaeufig | Thomas 2026-06-10 |
| Jahresverkauf | Aus ERP-Daten vollautomatisch ermittelter Jahresverkauf eines Teils; wird als Datenbasis fuer die Bevorratungsmenge verwendet. | Einkauf | vorlaeufig | Thomas 2026-06-10 |

Hinweise:
- `offen` = Begriff noch nicht sauber geklärt
- `vorläufig` = Arbeitsdefinition vorhanden, aber noch nicht bestätigt
- `bestätigt` = im Interview verwendet und gegen Beispiel / Gegenfrage 
gehalten
