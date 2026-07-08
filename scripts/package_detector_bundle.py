#!/usr/bin/env python3
"""Package an atom detector project into a release bundle."""

from __future__ import annotations

import argparse
import hashlib
import shutil
import sys
import zipfile
from pathlib import Path


REQUIRED_FILES = [
    "detector_manifest.yml",
    "model_card.md",
    "validation_report.md",
    "run_detector.sh",
]

OPTIONAL_DIRS = ["configs", "src", "schemas", "tools", "models", "weights"]


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def add_path(zip_file: zipfile.ZipFile, root: Path, path: Path) -> None:
    if path.is_dir():
        for child in sorted(path.rglob("*")):
            if child.is_file():
                zip_file.write(child, child.relative_to(root))
    elif path.is_file():
        zip_file.write(path, path.relative_to(root))


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--project", default=".", help="Detector project root.")
    parser.add_argument("--out", default="dist", help="Output directory.")
    parser.add_argument("--name", default=None, help="Bundle stem. Defaults to project directory name.")
    args = parser.parse_args()

    project = Path(args.project).resolve()
    out_dir = Path(args.out).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    missing = [item for item in REQUIRED_FILES if not (project / item).exists()]
    if missing:
        print(f"missing required files: {', '.join(missing)}", file=sys.stderr)
        return 1

    stem = args.name or project.name
    bundle = out_dir / f"{stem}.zip"
    if bundle.exists():
        bundle.unlink()

    with zipfile.ZipFile(bundle, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for item in REQUIRED_FILES:
            add_path(zf, project, project / item)
        for item in OPTIONAL_DIRS:
            path = project / item
            if path.exists():
                add_path(zf, project, path)

    checksum = sha256_file(bundle)
    checksum_path = out_dir / f"{stem}.sha256"
    checksum_path.write_text(f"{checksum}  {bundle.name}\n", encoding="utf-8")

    print(f"bundle: {bundle}")
    print(f"sha256: {checksum}")
    print(f"checksum_file: {checksum_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
