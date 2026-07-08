# Validation Report: {{DETECTOR_ID}} {{DETECTOR_VERSION}}

## Summary

- Atom ID(s): `{{ATOM_ID}}`
- Dictionary version: `{{DICTIONARY_VERSION}}`
- Detector version: `{{DETECTOR_VERSION}}`
- Validation date: {{CREATED_AT}}
- Evaluator: TODO_NAME

## Dataset

| Dataset | Access level | Split | N clips/files | N positive events | N negative windows |
|---|---|---|---:|---:|---:|
| TODO_DATASET | public/restricted/private/synthetic |  |  |  |  |

## Label Source

Describe whether labels came from public annotations, manual annotation, adjudicated labels, or synthetic labels.

## Metrics

| Metric | Value | Notes |
|---|---:|---|
| Precision |  |  |
| Recall |  |  |
| F1 |  |  |
| AUROC |  | optional |
| AUPRC |  | optional |
| Onset MAE (s) |  | event detectors |
| Offset MAE (s) |  | event detectors |
| Calibration error |  | optional |

## Confusion Cases

List common false positives and false negatives.

## Quality Stratification

Report performance by relevant quality bins, such as low light, occlusion, background noise, overlapping speech, or poor camera angle.

## Privacy Check

| Check | Pass/Fail | Notes |
|---|---|---|
| No raw frames exported |  |  |
| No raw waveforms exported |  |  |
| No face crops exported |  |  |
| No speech transcripts exported |  |  |
| Output validates against schema |  |  |
| Artifact checksum recorded |  |  |

## Acceptance Recommendation

Choose one: accept as baseline, accept as experimental, needs more validation, or reject for now.

Rationale:
