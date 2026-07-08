# ASD Atom Agent Lab

Collaborator-facing contracts and templates for developing atom detectors for a privacy-conscious in-crib audiovisual developmental phenotyping framework.

This repository is for **atom agents only**. Episode builders, multimodal biomarkers, protected data handling, edge orchestration, and cohort modeling stay in the private in-house framework.

## What Collaborators Build

Collaborators maintain their own detector repositories and release versioned detector bundles for one or more atoms, such as:

- `audio_infant_cry`
- `audio_caregiver_speech`
- `audio_infant_babble`
- `visual_infant_present`
- `visual_limb_motion`
- `visual_head_orientation`

Each detector bundle must emit schema-valid atom events and include:

```text
detector_manifest.yml
model_card.md
validation_report.md
run_detector.sh
configs/
src/ or package/container reference
```

## Standard Detector Command

Every detector should support this shape of command:

```bash
./run_detector.sh \
  --input /path/to/local/media_or_feature_file \
  --output /path/to/output/atom_events.jsonl \
  --config configs/default.yml \
  --dictionary-version 0.1.0
```

The output must be JSONL, where every line validates against:

```text
schemas/atom_event.schema.json
```

## Repository Contents

- `docs/atom_dictionary.yml` - collaborator-facing atom list.
- `docs/detector_acceptance_criteria.yml` - minimum accuracy, performance, and privacy expectations.
- `schemas/atom_event.schema.json` - atom output schema.
- `schemas/detector_manifest.schema.json` - detector bundle metadata schema.
- `templates/` - manifest, model card, and validation report templates.
- `examples/` - minimal stub detector and sample atom output.

## Privacy Boundary

Detector bundles may read local raw media while running in the collaborator or in-house environment, but exported outputs must be feature-only atom rows.

Do not export or commit:

- raw infant video
- raw infant audio
- face crops
- speech transcripts
- protected annotation exports
- downloaded model weights
- subject-level protected feature tables

## Acceptance Gates

A detector can be considered for integration only when it passes:

1. Schema validation against `schemas/atom_event.schema.json`.
2. Accuracy thresholds in `docs/detector_acceptance_criteria.yml`.
3. Performance checks for runtime, memory, and failure behavior.
4. Privacy checks showing feature-only output.

The private in-house framework will pin accepted detector versions in its own detector registry.

## Quick Start

1. Pick an atom from `docs/atom_dictionary.yml`.
2. Create or use your own detector repository.
3. Train and validate the detector on public, synthetic, or separately approved data.
4. Emit atom events using `schemas/atom_event.schema.json`.
5. Fill out the detector manifest, model card, and validation report templates.
6. Submit the detector bundle and artifact checksum for in-house acceptance testing.

See `docs/collaborator_quickstart.md` for a more detailed walkthrough.
