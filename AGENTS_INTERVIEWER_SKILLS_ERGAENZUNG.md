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
