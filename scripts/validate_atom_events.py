#!/usr/bin/env python3
"""Lightweight atom JSONL validator.

This is intentionally dependency-free. It checks the core atom-event contract
but does not replace full JSON Schema validation.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


REQUIRED = {
    "event_type",
    "atom_id",
    "dictionary_version",
    "detector_id",
    "detector_version",
    "modality",
    "t_start_s",
    "t_end_s",
    "value",
    "confidence",
    "quality_flags",
    "privacy_level",
}

BLOCKED_KEYS = {
    "raw_video",
    "raw_audio",
    "waveform",
    "frame",
    "frames",
    "face_crop",
    "face_crops",
    "transcript",
    "media_path",
    "file_path",
}


def validate_event(event: dict, line_no: int) -> list[str]:
    errors: list[str] = []
    missing = sorted(REQUIRED - set(event))
    if missing:
        errors.append(f"line {line_no}: missing required fields: {', '.join(missing)}")
    if event.get("event_type") != "atom":
        errors.append(f"line {line_no}: event_type must be 'atom'")
    if event.get("modality") not in {"audio", "visual", "multimodal", "quality"}:
        errors.append(f"line {line_no}: modality must be audio, visual, multimodal, or quality")
    if event.get("privacy_level") not in {"feature_only", "aggregate_only", "debug_clip_allowed"}:
        errors.append(f"line {line_no}: invalid privacy_level")
    confidence = event.get("confidence")
    if not isinstance(confidence, (int, float)) or not 0 <= confidence <= 1:
        errors.append(f"line {line_no}: confidence must be a number from 0 to 1")
    t_start = event.get("t_start_s")
    t_end = event.get("t_end_s")
    if not isinstance(t_start, (int, float)) or not isinstance(t_end, (int, float)):
        errors.append(f"line {line_no}: t_start_s and t_end_s must be numeric")
    elif t_end < t_start:
        errors.append(f"line {line_no}: t_end_s must be greater than or equal to t_start_s")
    if not isinstance(event.get("quality_flags"), list):
        errors.append(f"line {line_no}: quality_flags must be a list")
    blocked = sorted(BLOCKED_KEYS & set(event))
    if blocked:
        errors.append(f"line {line_no}: blocked exported keys found: {', '.join(blocked)}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("jsonl", help="Atom event JSONL file to validate.")
    args = parser.parse_args()

    path = Path(args.jsonl)
    all_errors: list[str] = []
    with path.open("r", encoding="utf-8") as f:
        for line_no, line in enumerate(f, start=1):
            line = line.strip()
            if not line:
                continue
            try:
                event = json.loads(line)
            except json.JSONDecodeError as exc:
                all_errors.append(f"line {line_no}: invalid JSON: {exc}")
                continue
            if not isinstance(event, dict):
                all_errors.append(f"line {line_no}: JSON line must be an object")
                continue
            all_errors.extend(validate_event(event, line_no))

    if all_errors:
        for error in all_errors:
            print(error, file=sys.stderr)
        return 1

    print(f"ok: {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
