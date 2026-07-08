# ASD Atom Agent Lab

Collaborator-facing contracts, templates, and bundling tools for developing atom detectors for a privacy-conscious in-crib audiovisual developmental phenotyping framework.

This repository is for **atom agents only**. Episode builders, multimodal biomarkers, protected data handling, edge orchestration, and cohort modeling stay in the private in-house framework.

## Simple Workflow

Collaborators can use this lab repo as a starter kit, then do the real development in their own public detector repository.

```bash
git clone https://github.com/aghcv/asd-atom-agent-lab.git
cd asd-atom-agent-lab

python3 scripts/create_detector_project.py \
  --atom-id audio_infant_cry \
  --detector-id audio_infant_cry.your_lab \
  --out ../audio_infant_cry_agent

cd ../audio_infant_cry_agent
make smoke
make bundle
```

After training and validation, publish the generated `dist/*.zip` bundle and `dist/*.sha256` checksum as a GitHub Release asset, Hugging Face model artifact, or equivalent public versioned artifact. The private in-house framework will only pin artifact URIs and checksums that pass acceptance testing.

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
- `docs/detector_bundle_spec.md` - release bundle and artifact transfer contract.
- `schemas/atom_event.schema.json` - atom output schema.
- `schemas/detector_manifest.schema.json` - detector bundle metadata schema.
- `detector_template/` - starter detector repository scaffold.
- `scripts/create_detector_project.py` - generate a new atom-specific detector repo.
- `scripts/check_detector_project.py` - run local compatibility smoke tests.
- `scripts/package_detector_bundle.py` - build release zip and SHA-256 checksum.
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
- downloaded or protected model weights
- subject-level protected feature tables

Use `.gitignore` to exclude local folders with mentioned content. Approved model weights can still be published as release artifacts when their license and privacy review allow it.

## Acceptance Gates

A detector can be considered for integration only when it passes:

1. Schema validation against `schemas/atom_event.schema.json`.
2. Accuracy thresholds in `docs/detector_acceptance_criteria.yml`.
3. Performance checks for runtime, memory, and failure behavior.
4. Privacy checks showing feature-only output.

Accepted detector versions will be added to the detector registry.

## Quick Start

1. Pick an atom from `docs/atom_dictionary.yml`.
2. Generate a detector repository with `scripts/create_detector_project.py`.
3. Train and validate the detector on public, synthetic, or separately approved data.
4. Emit atom events using `schemas/atom_event.schema.json`.
5. Fill out the detector manifest, model card, and validation report.
6. Run `make smoke` and `make bundle`.
7. Publish the bundle as a versioned release artifact.
8. Submit the manifest, artifact URI, checksum, validation report, and sample output for in-house acceptance testing.

See `docs/collaborator_quickstart.md` for a more detailed walkthrough.
