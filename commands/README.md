# Projektbefehle

## Codex-Transformation

```bash
codex exec --sandbox workspace-write --ask-for-approval on-request "$(cat commands/codex/prozessdefinition-bpmn-transform.md)"
```

## Prozessdefinition Einkauf starten

```bash
codex exec --sandbox workspace-write --ask-for-approval on-request "$(cat commands/codex/start-einkauf-prozessdefinition-interviewer.md)"
```

## Lokale Validierung

```bash
python scripts/validate_process_definition_phase.py --department einkauf
python scripts/bpmn_from_process_md.py --self-test
```
