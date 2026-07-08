# Model Card: <detector_id>

## Summary

- Detector ID:
- Detector version:
- Dictionary version:
- Supported atom IDs:
- Modality:
- Contributor:
- Date:

## Intended Use

Describe the atom detector's intended use in the privacy-conscious in-crib monitoring framework.

## Atom Definitions

List each atom this detector emits and the exact positive/negative/uncertain boundaries.

## Model Or Algorithm

- Base model:
- Repository or paper:
- Input modality:
- Input sampling assumptions:
- Output fields:

## Training Data

| Dataset | Access level | Size | Labels | Notes |
|---|---|---:|---|---|
|  | public/restricted/private/synthetic |  |  |  |

## Validation Data

Describe held-out data, manual gold labels, synthetic fixtures, or public benchmark split.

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
| Reads raw media? | yes/no |
| Retains raw media? | yes/no |
| Exports raw media? | yes/no |
| Exports face crops? | yes/no |
| Exports speech transcripts? | yes/no |
| Exports only atom rows? | yes/no |

## Artifact

- Artifact URI:
- SHA-256:
- License:
- Runtime requirements:

## Acceptance Notes

State whether this detector is experimental, baseline, accepted, deprecated, or blocked.
