#!/usr/bin/env python3
"""Run a compatibility smoke test for an atom detector project."""

from __future__ import annotations

import argparse
import subprocess
import sys
import tempfile
from pathlib import Path


REQUIRED_FILES = [
    "detector_manifest.yml",
    "model_card.md",
    "validation_report.md",
    "run_detector.sh",
    "schemas/atom_event.schema.json",
    "tools/validate_atom_events.py",
]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--project", default=".", help="Detector project root.")
    parser.add_argument("--sample-input", default=None, help="Sample local input path.")
    parser.add_argument("--dictionary-version", default="0.1.0")
    args = parser.parse_args()

    project = Path(args.project).resolve()
    missing = [item for item in REQUIRED_FILES if not (project / item).exists()]
    if missing:
        print(f"missing required files: {', '.join(missing)}", file=sys.stderr)
        return 1

    sample_input = args.sample_input or str(project / "examples" / "sample_input.placeholder")

    with tempfile.TemporaryDirectory() as tmp:
        output = Path(tmp) / "atom_events.jsonl"
        run_cmd = [
            str(project / "run_detector.sh"),
            "--input",
            sample_input,
            "--output",
            str(output),
            "--config",
            str(project / "configs" / "default.yml"),
            "--dictionary-version",
            args.dictionary_version,
        ]
        print("running detector smoke test...")
        subprocess.run(run_cmd, cwd=project, check=True)

        print("validating atom events...")
        validate_cmd = [sys.executable, str(project / "tools" / "validate_atom_events.py"), str(output)]
        subprocess.run(validate_cmd, cwd=project, check=True)

    print("ok: detector project compatibility smoke test passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
