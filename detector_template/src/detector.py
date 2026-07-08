#!/usr/bin/env python3
"""Detector entrypoint.

Replace this stub with your trained model inference. Keep the command-line
interface and atom-event JSONL output contract stable.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path


ATOM_ID = "{{ATOM_ID}}"
MODALITY = "{{MODALITY}}"
DETECTOR_ID = "{{DETECTOR_ID}}"
DETECTOR_VERSION = "{{DETECTOR_VERSION}}"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, help="Local media or feature file.")
    parser.add_argument("--output", required=True, help="Output atom-events JSONL.")
    parser.add_argument("--config", required=False, default="configs/default.yml")
    parser.add_argument("--dictionary-version", required=True)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)

    # This placeholder emits a low-confidence negative event. Replace it with
    # real model output after training and validation.
    event = {
        "event_type": "atom",
        "atom_id": ATOM_ID,
        "dictionary_version": args.dictionary_version,
        "detector_id": DETECTOR_ID,
        "detector_version": DETECTOR_VERSION,
        "modality": MODALITY,
        "t_start_s": 0.0,
        "t_end_s": 1.0,
        "value": False,
        "confidence": 0.10,
        "intensity": 0.0,
        "quality_flags": ["template_stub", "not_a_real_model"],
        "privacy_level": "feature_only",
    }

    with output.open("w", encoding="utf-8") as f:
        f.write(json.dumps(event, sort_keys=True) + "\n")


if __name__ == "__main__":
    main()
