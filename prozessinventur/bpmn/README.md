# BPMN-Ausgaben

Dieser Bereich enthaelt erzeugte BPMN-Artefakte.

- `xml/`: importierbare BPMN-XML-Dateien aus Prozessdefinitions-MD
- `zeichnungen/`: gepruefte Diagramm-Exporte oder Hinweise zum importierten Modell

Erzeugung einer einzelnen XML-Datei:

```bash
python scripts/bpmn_from_process_md.py prozessinventur/prozessdefinitionen/einkauf/EK-001-bestellvorschlag-generieren.md --out prozessinventur/bpmn/xml/einkauf/EK-001-bestellvorschlag-generieren.bpmn
```

Vorher validieren:

```bash
python scripts/bpmn_from_process_md.py --validate-only prozessinventur/prozessdefinitionen/einkauf/EK-001-bestellvorschlag-generieren.md
```
