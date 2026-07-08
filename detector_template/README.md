# {{DETECTOR_ID}}

Atom detector repository for `{{ATOM_ID}}`.

This repository was generated from `asd-atom-agent-lab`. Replace the example detector with your trained model while preserving the bundle contract.

## Atom

- Atom ID: `{{ATOM_ID}}`
- Modality: `{{MODALITY}}`
- Dictionary version: `{{DICTIONARY_VERSION}}`
- Detector version: `{{DETECTOR_VERSION}}`

## Required Command

```bash
./run_detector.sh \
  --input /path/to/local/media_or_feature_file \
  --output outputs/atom_events.jsonl \
  --config configs/default.yml \
  --dictionary-version {{DICTIONARY_VERSION}}
```

## Development Workflow

1. Put training and experiment code wherever you prefer.
2. Keep raw data and model weights out of git.
3. Make `run_detector.sh` call your trained detector.
4. Emit atom JSONL that validates against `schemas/atom_event.schema.json`.
5. Fill in `model_card.md` and `validation_report.md`.
6. Package a release bundle with `make bundle`.

## Smoke Test

```bash
make smoke
```

## Bundle

```bash
make bundle
```

The bundle and SHA-256 checksum will be written to `dist/`.

## Privacy

The detector may read local raw media during execution, but exported outputs must be feature-only atom rows. Do not export frames, waveforms, face crops, speech transcripts, protected media paths, or direct subject identifiers.
