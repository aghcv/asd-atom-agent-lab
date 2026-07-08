# Collaborator Quickstart

This repository defines the public contract for atom detectors. You can build your detector in your own repository, language, and model stack as long as the released bundle follows this contract.

## 1. Choose An Atom

Pick one or more atoms from:

```text
docs/atom_dictionary.yml
```

Start small. A good first detector emits one atom with clear onset, offset, confidence, and quality flags.

## 2. Generate Your Detector Repository

Use the generator to create a self-contained starter repo for your atom:

```bash
git clone https://github.com/aghcv/asd-atom-agent-lab.git
cd asd-atom-agent-lab

python3 scripts/create_detector_project.py \
  --atom-id audio_infant_cry \
  --detector-id audio_infant_cry.your_lab \
  --out ../audio_infant_cry_agent
```

The generated repository includes:

- required command wrapper
- schema and validation tools
- bundle packager
- manifest, model card, and validation report files
- placeholder detector that passes a smoke test

## 3. Build In Your Own Repository

Your repository can contain training code, notebooks, experiment tracking, data loaders, and model weights. You own that repo and its maintenance.

This lab repo only cares about the release bundle and whether it passes acceptance tests.

## 4. Emit Atom Events

Your detector must write JSONL:

```json
{"event_type":"atom","atom_id":"audio_infant_cry","dictionary_version":"0.1.0","detector_id":"audio_infant_cry.example_stub","detector_version":"0.1.0","modality":"audio","t_start_s":1.2,"t_end_s":3.4,"value":true,"confidence":0.91,"intensity":0.74,"quality_flags":["audio_ok"],"privacy_level":"feature_only"}
```

Do not include raw media paths, waveform snippets, frame data, face crops, transcripts, or protected identifiers in the exported atom rows.

## 5. Validate Locally

Run:

```bash
make smoke
```

At minimum, confirm:

- output JSONL is valid JSON
- each row has required atom fields
- timestamps are relative, not wall-clock times
- no raw media or transcripts are exported
- metrics meet `docs/detector_acceptance_criteria.yml` or the release is clearly marked experimental

## 6. Package The Bundle

Run:

```bash
make bundle
```

Release a bundle with:

```text
detector_manifest.yml
model_card.md
validation_report.md
run_detector.sh
configs/
src/ or package/container reference
```

Use:

- `templates/detector_manifest.example.yml`
- `templates/model_card_template.md`
- `templates/validation_report_template.md`

The generated project already has working copies of these files.

## 7. Publish The Trained Artifact

Publish the trained detector artifact as one of:

- GitHub Release asset attached to your detector repository
- Hugging Face model repository
- public container image
- public package with pinned version and checksum

Record the artifact URI and SHA-256 checksum in `detector_manifest.yml`. If the model weights are small and licensing allows it, they can be inside the release bundle. If the weights are large, the bundle can contain the wrapper plus a pinned public artifact reference.

## 8. Submit For Integration

Send the in-house maintainer:

- detector bundle
- artifact checksum
- artifact URI
- model card
- validation report
- sample output JSONL on a non-protected fixture

The private framework will run its own local acceptance tests and pin accepted versions in its internal detector registry.

## Scope Boundary

This public lab is atom-only. Do not implement or submit episode builders here. Episodes are built inside the in-house framework from accepted atom streams.
