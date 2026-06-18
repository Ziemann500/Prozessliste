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
7. **Konsistenzprüfung nach Änderungen**: `artefakt-konsistenz-pruefer`

### Harte Qualitäts-Gates

- Keine BPMN-XML erzeugen, wenn `md-bpmn-faehigkeitspruefer` unter 9,0/10 liegt.
- Keine BPMN-XML erzeugen, wenn `regel-gateway-pruefer` unter 9,0/10 liegt oder Gateway-Regeln Platzhalter enthalten.
- Keine E2E-Collaboration oder Nachrichtenflüsse finalisieren, wenn `e2e-schnittstellen-pruefer` unter 9,0/10 liegt.
- Keine ERP-Anforderungen als final markieren, wenn `erp-fit-gap-pruefer` unter 9,0/10 liegt.
- Keine Migration oder Qualitätsanhebung als abgeschlossen melden, wenn `artefakt-konsistenz-pruefer` unter 9,0/10 liegt.
- Keine optische BPMN-Freigabe unter 9,5/10 im `bpmn-optik-pruefer`.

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

### Grundregel gegen Scheingenauigkeit

Fehlende fachliche Informationen dürfen nicht erfunden werden. Sie sind als offene Fragen mit Fundstelle, Risiko und nächster bester Klärfrage zu dokumentieren.

<!-- END ZUSATZ_SKILLS_PROZESSINVENTUR_ERP -->
