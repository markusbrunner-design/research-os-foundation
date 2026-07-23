# Research OS Package Standard

Version 1.0

This document defines the complete minimum standard for a Research OS knowledge package.

The standard is intentionally small.

## 1. Package Layout

A package must use this structure:

```text
package/
├── manifest.json
├── sources.json
└── data/
    └── source-files...
```

Optional package documentation may be included as `README.md`.

No other file is required.

## 2. Repository Naming

Public package repositories must use:

```text
research-os-package-<name>
```

Examples:

```text
research-os-package-christian-sources
research-os-package-josephus
```

Private packages may use the same naming pattern locally.

## 3. `manifest.json`

The manifest describes the package.

Required fields:

```json
{
  "format": "research-os-package",
  "format_version": "1.0",
  "id": "example.minimal",
  "name": "Minimal Example Package",
  "version": "1.0.0",
  "visibility": "public",
  "default_language": "en",
  "description": "A minimal valid Research OS package."
}
```

### Field Rules

- `format` must be `research-os-package`.
- `format_version` must be `1.0`.
- `id` must be a stable lowercase identifier using letters, numbers, dots, hyphens, or underscores.
- `name` is the human-readable package name.
- `version` must use semantic versioning: `MAJOR.MINOR.PATCH`.
- `visibility` must be `public` or `private`.
- `default_language` must use a short language code such as `en`, `de`, `la`, `el`, or `he`.
- `description` must briefly explain the package.

Optional fields:

- `license`
- `homepage`
- `maintainers`
- `created`
- `updated`

## 4. `sources.json`

`sources.json` must contain a JSON array.

Each source requires:

```json
{
  "id": "example-source",
  "title": "Example Source",
  "path": "data/example.txt",
  "language": "en"
}
```

Required source fields:

- `id`
- `title`
- `path`
- `language`

Optional source fields may include:

- `author`
- `work`
- `date`
- `edition`
- `translator`
- `publisher`
- `place`
- `year`
- `license`
- `source_url`
- `citation`
- `notes`

### Source Rules

- Each `id` must be unique inside the package.
- Each `path` must be unique inside the package.
- Each path must be relative.
- Each path must remain inside the package directory.
- Each referenced file must exist.
- Text files must be valid UTF-8.
- Source metadata must describe the source accurately.
- Unknown information must be omitted or clearly marked as unknown; it must not be invented.

## 5. Source Files

Source files belong under `data/`.

UTF-8 plain text is the preferred archival format.

Source texts must preserve the original wording as closely as possible.

Permitted technical corrections include:

- clear OCR errors
- broken line wrapping
- incorrect word separation caused by scanning
- obvious scan artifacts

The following are not permitted unless explicitly documented as editorial content:

- modernization
- paraphrasing
- silent rewriting
- changing the author's meaning

Page markers, chapter markers, or equivalent citation anchors should be preserved whenever available.

## 6. Public and Private Packages

Public and private packages use the same structure.

A public package must declare:

```json
"visibility": "public"
```

A private package must declare:

```json
"visibility": "private"
```

Private packages must not be included in public repositories or public releases.

## 7. Versioning

Package versions use semantic versioning.

- `PATCH`: metadata corrections, OCR corrections, or other compatible fixes
- `MINOR`: new sources or compatible metadata additions
- `MAJOR`: incompatible package-format or content-organization changes

The package format version is independent from the package content version.

## 8. Validation

Run:

```bash
python3 validator/validator.py path/to/package
```

A package is valid when the validator returns exit code `0`.

A package is invalid when the validator returns a non-zero exit code and lists the errors.

## 9. Simplicity Rule

Package-specific needs should be represented through optional metadata fields or ordinary files.

They must not create new repository types, architectural layers, services, or mandatory subsystems.

When in doubt, keep the package simpler.
