# Collaborator Quickstart

This repository defines the public contract for atom detectors. You can build your detector in your own repository, language, and model stack as long as the released bundle follows this contract.

## 1. Choose An Atom

Pick one or more atoms from:

```text
docs/atom_dictionary.yml
```

Start small. A good first detector emits one atom with clear onset, offset, confidence, and quality flags.

## 2. Build In Your Own Repository

Your repository can contain training code, notebooks, experiment tracking, data loaders, and model weights. You own that repo and its maintenance.

This lab repo only cares about the release bundle and whether it passes acceptance tests.

## 3. Emit Atom Events

Your detector must write JSONL:

```json
{"event_type":"atom","atom_id":"audio_infant_cry","dictionary_version":"0.1.0","detector_id":"audio_infant_cry.example_stub","detector_version":"0.1.0","modality":"audio","t_start_s":1.2,"t_end_s":3.4,"value":true,"confidence":0.91,"intensity":0.74,"quality_flags":["audio_ok"],"privacy_level":"feature_only"}
```

Do not include raw media paths, waveform snippets, frame data, face crops, transcripts, or protected identifiers in the exported atom rows.

## 4. Package The Bundle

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

## 5. Validate Locally

At minimum, run your detector on a small non-protected fixture and confirm:

- output JSONL is valid JSON
- each row has required atom fields
- timestamps are relative, not wall-clock times
- no raw media or transcripts are exported
- metrics meet `docs/detector_acceptance_criteria.yml` or the release is clearly marked experimental

## 6. Submit For Integration

Send the in-house maintainer:

- detector bundle
- artifact checksum
- model card
- validation report
- sample output JSONL on a non-protected fixture

The private framework will run its own local acceptance tests and pin accepted versions in its internal detector registry.

## Scope Boundary

This public lab is atom-only. Do not implement or submit episode builders here. Episodes are built inside the in-house framework from accepted atom streams.
