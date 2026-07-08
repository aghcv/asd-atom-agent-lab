#!/usr/bin/env python3
"""Minimal atom detector stub.

This is not a real model. It demonstrates the required command-line shape and
atom-event JSONL output format.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path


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

    event = {
        "event_type": "atom",
        "atom_id": "audio_infant_cry",
        "dictionary_version": args.dictionary_version,
        "detector_id": "audio_infant_cry.example_stub",
        "detector_version": "0.1.0",
        "modality": "audio",
        "t_start_s": 0.0,
        "t_end_s": 1.0,
        "value": False,
        "confidence": 0.10,
        "intensity": 0.0,
        "quality_flags": ["example_stub", "not_a_real_model"],
        "privacy_level": "feature_only",
    }

    with output.open("w", encoding="utf-8") as f:
        f.write(json.dumps(event, sort_keys=True) + "\n")


if __name__ == "__main__":
    main()
