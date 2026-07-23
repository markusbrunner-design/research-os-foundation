#!/usr/bin/env python3
"""Minimal validator for Research OS Package Standard 1.0."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

SEMVER = re.compile(r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)$")
PACKAGE_ID = re.compile(r"^[a-z0-9][a-z0-9._-]*$")

MANIFEST_REQUIRED = {
    "format": str,
    "format_version": str,
    "id": str,
    "name": str,
    "version": str,
    "visibility": str,
    "default_language": str,
    "description": str,
}

SOURCE_REQUIRED = {
    "id": str,
    "title": str,
    "path": str,
    "language": str,
}


def load_json(path: Path, errors: list[str]) -> Any | None:
    try:
        raw = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        errors.append(f"{path.name}: file is not valid UTF-8")
        return None
    except OSError as exc:
        errors.append(f"{path.name}: cannot be read: {exc}")
        return None

    try:
        return json.loads(raw)
    except json.JSONDecodeError as exc:
        errors.append(
            f"{path.name}: invalid JSON at line {exc.lineno}, column {exc.colno}: {exc.msg}"
        )
        return None


def validate_required_fields(
    obj: dict[str, Any],
    required: dict[str, type],
    label: str,
    errors: list[str],
) -> None:
    for field, expected_type in required.items():
        if field not in obj:
            errors.append(f"{label}: missing required field '{field}'")
        elif not isinstance(obj[field], expected_type):
            errors.append(
                f"{label}: field '{field}' must be {expected_type.__name__}"
            )
        elif isinstance(obj[field], str) and not obj[field].strip():
            errors.append(f"{label}: field '{field}' must not be empty")


def validate_package(package_dir: Path) -> list[str]:
    errors: list[str] = []

    if not package_dir.exists():
        return [f"Package directory does not exist: {package_dir}"]
    if not package_dir.is_dir():
        return [f"Package path is not a directory: {package_dir}"]

    manifest_path = package_dir / "manifest.json"
    sources_path = package_dir / "sources.json"
    data_dir = package_dir / "data"

    if not manifest_path.is_file():
        errors.append("Missing required file: manifest.json")
    if not sources_path.is_file():
        errors.append("Missing required file: sources.json")
    if not data_dir.is_dir():
        errors.append("Missing required directory: data")

    if errors:
        return errors

    manifest = load_json(manifest_path, errors)
    sources = load_json(sources_path, errors)

    if isinstance(manifest, dict):
        validate_required_fields(
            manifest, MANIFEST_REQUIRED, "manifest.json", errors
        )

        if manifest.get("format") != "research-os-package":
            errors.append(
                "manifest.json: 'format' must be 'research-os-package'"
            )
        if manifest.get("format_version") != "1.0":
            errors.append("manifest.json: 'format_version' must be '1.0'")

        package_id = manifest.get("id")
        if isinstance(package_id, str) and not PACKAGE_ID.fullmatch(package_id):
            errors.append(
                "manifest.json: 'id' must use lowercase letters, numbers, dots, "
                "hyphens, or underscores"
            )

        version = manifest.get("version")
        if isinstance(version, str) and not SEMVER.fullmatch(version):
            errors.append(
                "manifest.json: 'version' must use semantic versioning "
                "(MAJOR.MINOR.PATCH)"
            )

        visibility = manifest.get("visibility")
        if isinstance(visibility, str) and visibility not in {"public", "private"}:
            errors.append(
                "manifest.json: 'visibility' must be 'public' or 'private'"
            )
    elif manifest is not None:
        errors.append("manifest.json: root value must be an object")

    if isinstance(sources, list):
        seen_ids: set[str] = set()
        seen_paths: set[str] = set()
        package_root = package_dir.resolve()

        for index, source in enumerate(sources):
            label = f"sources.json[{index}]"
            if not isinstance(source, dict):
                errors.append(f"{label}: entry must be an object")
                continue

            validate_required_fields(source, SOURCE_REQUIRED, label, errors)

            source_id = source.get("id")
            if isinstance(source_id, str):
                if source_id in seen_ids:
                    errors.append(f"{label}: duplicate source id '{source_id}'")
                seen_ids.add(source_id)

            source_path_value = source.get("path")
            if not isinstance(source_path_value, str) or not source_path_value:
                continue

            if source_path_value in seen_paths:
                errors.append(
                    f"{label}: duplicate source path '{source_path_value}'"
                )
            seen_paths.add(source_path_value)

            relative_path = Path(source_path_value)
            if relative_path.is_absolute():
                errors.append(f"{label}: source path must be relative")
                continue

            try:
                resolved = (package_dir / relative_path).resolve()
                resolved.relative_to(package_root)
            except ValueError:
                errors.append(f"{label}: source path leaves the package directory")
                continue

            if not resolved.is_file():
                errors.append(
                    f"{label}: referenced file does not exist: {source_path_value}"
                )
                continue

            try:
                resolved.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                errors.append(
                    f"{label}: referenced text file is not valid UTF-8: "
                    f"{source_path_value}"
                )
            except OSError as exc:
                errors.append(
                    f"{label}: referenced file cannot be read "
                    f"({source_path_value}): {exc}"
                )
    elif sources is not None:
        errors.append("sources.json: root value must be an array")

    return errors


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("Usage: python3 validator/validator.py <package-directory>")
        return 2

    package_dir = Path(argv[1])
    errors = validate_package(package_dir)

    if errors:
        print(f"INVALID: {package_dir}")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"VALID: {package_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
