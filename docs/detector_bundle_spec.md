# Detector Bundle Specification

Every released atom detector should be delivered as a bundle that can be tested without access to the collaborator's full training repository.

## Required Files

```text
detector_bundle/
  detector_manifest.yml
  model_card.md
  validation_report.md
  run_detector.sh
  configs/
  src/ or package/container reference
```

## Required Command

```bash
./run_detector.sh \
  --input /path/to/local/media_or_feature_file \
  --output /path/to/output/atom_events.jsonl \
  --config configs/default.yml \
  --dictionary-version 0.1.0
```

The command may call Python, R, MATLAB, a compiled binary, a container, or a cloud-free local package. It must not require protected in-house code.

## Required Output

The output is JSONL. Each line must validate against:

```text
schemas/atom_event.schema.json
```

Required fields include:

- `event_type`
- `atom_id`
- `dictionary_version`
- `detector_id`
- `detector_version`
- `modality`
- `t_start_s`
- `t_end_s`
- `value`
- `confidence`
- `quality_flags`
- `privacy_level`

## Privacy Requirements

The bundle may read raw media locally if needed, but the exported output must be feature-only.

Blocked exported content:

- raw frames
- raw waveforms
- face crops
- speech transcripts
- protected media paths
- direct subject identifiers

## Failure Behavior

Detectors should fail closed:

- low confidence for unclear events
- quality flags for poor audio/video
- no confident label when the input is out of domain
- non-zero exit code for unrecoverable runtime failure

## Versioning

Use detector versions that identify both atom and model family:

```text
audio_infant_cry.beats_icsd.0.1.0
visual_limb_motion.optical_flow.0.1.0
```

If only model weights improve, update the detector version. If the atom definition changes, the dictionary version must change.
