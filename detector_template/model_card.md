# Model Card: {{DETECTOR_ID}}

## Summary

- Detector ID: `{{DETECTOR_ID}}`
- Detector version: `{{DETECTOR_VERSION}}`
- Dictionary version: `{{DICTIONARY_VERSION}}`
- Supported atom IDs: `{{ATOM_ID}}`
- Modality: `{{MODALITY}}`
- Contributor: TODO_NAME
- Date: {{CREATED_AT}}

## Intended Use

Describe this detector's intended use in the privacy-conscious in-crib monitoring framework.

## Atom Definition

Define the positive, negative, and uncertain boundaries for `{{ATOM_ID}}`.

## Model Or Algorithm

- Base model:
- Repository or paper:
- Input modality:
- Input sampling assumptions:
- Output fields:

## Training Data

| Dataset | Access level | Size | Labels | Notes |
|---|---|---:|---|---|
| TODO_DATASET | public/restricted/private/synthetic |  |  |  |

## Validation Data

Describe held-out data, public benchmark splits, synthetic fixtures, or manual gold labels.

## Metrics

| Metric | Value | Notes |
|---|---:|---|
| Precision |  |  |
| Recall |  |  |
| F1 |  |  |
| Onset MAE (s) |  |  |
| Offset MAE (s) |  |  |
| Calibration error |  |  |

## Known Failure Modes

- Low light:
- Occlusion:
- Background noise:
- Overlapping speech:
- Age/domain limitations:
- Device limitations:

## Privacy Behavior

| Question | Answer |
|---|---|
| Reads raw media? | yes |
| Retains raw media? | no |
| Exports raw media? | no |
| Exports face crops? | no |
| Exports speech transcripts? | no |
| Exports only atom rows? | yes |

## Artifact

- Artifact URI:
- SHA-256:
- License:
- Runtime requirements:

## Acceptance Notes

State whether this detector is experimental, baseline, accepted, deprecated, or blocked.
