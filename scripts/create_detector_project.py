#!/usr/bin/env python3
"""Create a collaborator-owned atom detector project from the starter template."""

from __future__ import annotations

import argparse
import re
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path


VALID_ATOM_ID = re.compile(r"^[a-z][a-z0-9_]*$")
VALID_DETECTOR_ID = re.compile(r"^[a-z][a-z0-9_.-]*$")
VALID_VERSION = re.compile(r"^[0-9]+\.[0-9]+\.[0-9]+$")


def read_dictionary_metadata(repo_root: Path, atom_id: str) -> tuple[str | None, str | None]:
    """Return dictionary version and modality if they can be read without YAML deps."""

    dictionary = repo_root / "docs" / "atom_dictionary.yml"
    if not dictionary.exists():
        return None, None

    version: str | None = None
    modality: str | None = None
    lines = dictionary.read_text(encoding="utf-8").splitlines()

    for line in lines:
        match = re.match(r'^dictionary_version:\s*"?([^"]+)"?\s*$', line)
        if match:
            version = match.group(1)
            break

    for idx, line in enumerate(lines):
        if line.strip() != f"- atom_id: {atom_id}":
            continue
        for candidate in lines[idx + 1 :]:
            stripped = candidate.strip()
            if stripped.startswith("- atom_id:"):
                break
            match = re.match(r"^modality:\s*([a-z_]+)\s*$", stripped)
            if match:
                modality = match.group(1)
                break
        break

    return version, modality


def infer_modality(atom_id: str) -> str:
    if atom_id.startswith("audio_"):
        return "audio"
    if atom_id.startswith("visual_"):
        return "visual"
    if atom_id.startswith("quality_"):
        return "quality"
    return "multimodal"


def validate_args(args: argparse.Namespace) -> list[str]:
    errors: list[str] = []
    if not VALID_ATOM_ID.match(args.atom_id):
        errors.append("--atom-id must use lowercase letters, numbers, and underscores")
    if not VALID_DETECTOR_ID.match(args.detector_id):
        errors.append("--detector-id must use lowercase letters, numbers, underscores, dots, and hyphens")
    if not VALID_VERSION.match(args.detector_version):
        errors.append("--detector-version must look like 0.1.0")
    if args.dictionary_version and not VALID_VERSION.match(args.dictionary_version):
        errors.append("--dictionary-version must look like 0.1.0")
    if args.modality and args.modality not in {"audio", "visual", "multimodal", "quality"}:
        errors.append("--modality must be audio, visual, multimodal, or quality")
    return errors


def replace_placeholders(path: Path, replacements: dict[str, str]) -> None:
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return

    for key, value in replacements.items():
        text = text.replace(f"{{{{{key}}}}}", value)
    path.write_text(text, encoding="utf-8")


def copy_support_files(repo_root: Path, out_dir: Path) -> None:
    support_files = {
        repo_root / "schemas" / "atom_event.schema.json": out_dir / "schemas" / "atom_event.schema.json",
        repo_root / "schemas" / "detector_manifest.schema.json": out_dir / "schemas" / "detector_manifest.schema.json",
        repo_root / "scripts" / "validate_atom_events.py": out_dir / "tools" / "validate_atom_events.py",
        repo_root / "scripts" / "check_detector_project.py": out_dir / "tools" / "check_detector_project.py",
        repo_root / "scripts" / "package_detector_bundle.py": out_dir / "tools" / "package_detector_bundle.py",
        repo_root / "docs" / "detector_acceptance_criteria.yml": out_dir
        / "docs"
        / "detector_acceptance_criteria.yml",
        repo_root / "docs" / "detector_bundle_spec.md": out_dir / "docs" / "detector_bundle_spec.md",
    }

    for source, destination in support_files.items():
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, destination)


def make_executable(path: Path) -> None:
    if path.exists():
        path.chmod(path.stat().st_mode | 0o111)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Create a self-contained atom detector repository from detector_template/."
    )
    parser.add_argument("--atom-id", required=True, help="Atom ID from docs/atom_dictionary.yml.")
    parser.add_argument("--detector-id", required=True, help="Detector ID, for example audio_infant_cry.my_lab.")
    parser.add_argument("--out", required=True, help="Output directory for the generated detector repository.")
    parser.add_argument("--modality", default=None, help="Override inferred modality.")
    parser.add_argument("--detector-version", default="0.1.0")
    parser.add_argument("--dictionary-version", default=None)
    parser.add_argument("--force", action="store_true", help="Replace an existing output directory.")
    args = parser.parse_args()

    errors = validate_args(args)
    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        return 2

    repo_root = Path(__file__).resolve().parents[1]
    template = repo_root / "detector_template"
    out_dir = Path(args.out).resolve()

    if not template.exists():
        print(f"missing template directory: {template}", file=sys.stderr)
        return 1
    if out_dir.exists() and not out_dir.is_dir():
        print(f"output path exists and is not a directory: {out_dir}", file=sys.stderr)
        return 1
    if out_dir.exists():
        has_entries = any(out_dir.iterdir())
        if has_entries and not args.force:
            print(f"output directory is not empty: {out_dir}", file=sys.stderr)
            print("rerun with --force to replace it", file=sys.stderr)
            return 1
        if args.force or not has_entries:
            shutil.rmtree(out_dir)

    dictionary_version, dictionary_modality = read_dictionary_metadata(repo_root, args.atom_id)
    dictionary_version = args.dictionary_version or dictionary_version or "0.1.0"
    modality = args.modality or dictionary_modality or infer_modality(args.atom_id)
    created_at = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    shutil.copytree(template, out_dir)
    copy_support_files(repo_root, out_dir)

    replacements = {
        "ATOM_ID": args.atom_id,
        "DETECTOR_ID": args.detector_id,
        "MODALITY": modality,
        "DETECTOR_VERSION": args.detector_version,
        "DICTIONARY_VERSION": dictionary_version,
        "CREATED_AT": created_at,
    }

    for path in out_dir.rglob("*"):
        if path.is_file():
            replace_placeholders(path, replacements)

    make_executable(out_dir / "run_detector.sh")
    make_executable(out_dir / "src" / "detector.py")
    for tool in (out_dir / "tools").glob("*.py"):
        make_executable(tool)

    print(f"created detector project: {out_dir}")
    print(f"atom_id: {args.atom_id}")
    print(f"detector_id: {args.detector_id}")
    print(f"modality: {modality}")
    print()
    print("next steps:")
    print(f"  cd {out_dir}")
    print("  make smoke")
    print("  make bundle")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
