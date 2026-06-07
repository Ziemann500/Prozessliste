# Glossar

| Begriff | Vorläufige Definition | Gültig für | Status | Quelle / Beispiel |
|---|---|---|---|---|
| Bestellvorschlag | tbd | Einkauf | offen | Startanker |
| Bedarf | tbd | Einkauf/Lager | offen | |
| Anfrage | tbd | Einkauf | offen | |
| Bestellung | tbd | Einkauf | offen | |
| Lieferant | tbd | Einkauf/Lager | offen | |
| Hersteller | tbd | Einkauf | offen | |
| Herstellerbezeichnung | Ein freigegebener oder gesperrter Eintrag je Hersteller-Typ für einen Artikel. Wird von Entwicklung angelegt und freigegeben/gesperrt. Grundlage für die Lieferantenzeilen. Navision-Tabelle: eigene Tabelle unterhalb des Artikels. | Einkauf | vorläufig | Thomas 2026-05-14 |
| Lieferantenzeile | Eintrag je Lieferant unterhalb eines Artikels. Verweist auf eine Herstellerbezeichnungszeile (per Primärschlüssel). Owner: Einkauf. Grundlage für Anfragen und Bestellungen. | Einkauf | vorläufig | Thomas 2026-05-14 |
| Preiszeile | Eintrag je Staffel unterhalb einer Lieferantenzeile. Enthält MOQ, VPE und Staffelpreise. Es kann mehrere Preiszeilen je Lieferantenzeile geben (Mengenstaffel). | Einkauf | vorläufig | Thomas 2026-05-14 |
| MOQ | Mindestbestellmenge (Minimum Order Quantity). Steht in der Preiszeile je Beschaffungsalternative — nicht am Artikel selbst. | Einkauf | vorläufig | Thomas 2026-05-14 |
| VPE | Verpackungseinheit. Steht in der Preiszeile je Beschaffungsalternative — nicht am Artikel selbst. Bestellmenge muss in der Regel ein Vielfaches der VPE sein. | Einkauf | vorläufig | Thomas 2026-05-14 |
| Sicherheitsbestand | Puffermenge am Artikel in Navision, die vom Einkauf reaktiv eingetragen wird (z. B. bei hohen Lieferzeiten). Wird alle paar Monate auf Sinnhaftigkeit geprüft. Fließt in den Bestellvorschlag ein. | Einkauf | vorläufig | Thomas 2026-05-14 |
| freigegebener Herstellerartikel | Herstellerbezeichnung mit Status "freigegeben" — Voraussetzung dafür, dass ein Artikel bestellt werden darf. Owner: Entwicklung. | Einkauf | vorläufig | Thomas 2026-05-14 |
| Vertragsdistributor | Autorisierter Händler eines Herstellers. Elektronik darf grundsätzlich nur dort gekauft werden. Broker-Kauf ist nur bei Beschaffungsproblem zulässig. | Einkauf | vorläufig | Thomas 2026-05-14 |
| Broker | Nicht-autorisierter Händler für Elektronikbauteile. Nur bei Beschaffungsproblemen zulässig. Ware geht beim WE direkt zur Entwicklung zur Prüfung. | Einkauf | vorläufig | Thomas 2026-05-14 |
| Datecode | Herstellungsdatumscode auf Elektronikbauteilen. Bei sehr altem Datecode muss Entwicklung die Ware vor Bestellung freigeben (Broker-Beschaffung). | Einkauf | vorläufig | Thomas 2026-05-14 |
| Wareneingang | tbd | Lager | offen | Startanker |
| Reservierung | tbd | Lager | offen | |
| Lagerplatz | tbd | Lager | offen | |
| Sperrbestand | tbd | Lager | offen | |
| Bestandskorrektur | tbd | Lager | offen | |

Hinweise:
- `offen` = Begriff noch nicht sauber geklärt
- `vorläufig` = Arbeitsdefinition vorhanden, aber noch nicht bestätigt
- `bestätigt` = im Interview verwendet und gegen Beispiel / Gegenfrage 
gehalten
