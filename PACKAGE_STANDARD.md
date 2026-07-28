# Research OS Package Standard

**Format version:** 1.0  
**Frozen by:** Research OS Foundation 2.0.0

This document defines the complete package format implemented by Research OS 2.0.0.

## 1. Canonical Layout

```text
package/
├── manifest.json
├── sources.json
├── relations.json
├── citations.json
└── data/
    └── source-files...
```

Optional documentation files such as `README.md`, `LICENSE.md`, and `CHANGELOG.md` may be included.

A package may be distributed as a directory, `.zip`, or `.rpk` archive. An archive may contain the package directly or inside one top-level directory.

## 2. `manifest.json`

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
  "description": "A synthetic minimal package."
}
```

Rules:

- `format` is exactly `research-os-package`.
- `format_version` is exactly `1.0`.
- `id` is stable and uses lowercase letters, numbers, dots, hyphens, or underscores.
- `version` uses `MAJOR.MINOR.PATCH`.
- `visibility` is `public` or `private`.
- `default_language` is a short language identifier.
- `description` is non-empty.

Additional metadata is allowed. Implementations must ignore unknown fields they do not use.

## 3. `sources.json`

`sources.json` is an array. Every source requires:

```json
{
  "id": "SRC-0001",
  "title": "Synthetic Example",
  "path": "data/example.txt",
  "language": "en"
}
```

Rules:

- source IDs are unique within the package;
- paths are unique, relative, remain inside the package, and refer to existing files;
- text sources are UTF-8;
- additional source metadata is allowed;
- `sha256`, when present, is a lowercase SHA-256 digest and must match the referenced file;
- `byte_length`, when present, must match the referenced file size.

## 4. `relations.json`

`relations.json` is an array. It may be empty.

Each relation requires:

```json
{
  "id": "REL-0001",
  "subject_id": "SRC-0001",
  "predicate": "related_to",
  "object": {
    "source_id": "SRC-0002"
  }
}
```

Rules:

- relation IDs are unique;
- `subject_id` refers to a source ID in `sources.json`;
- `predicate` is non-empty;
- `object` may be a string, number, boolean, object, or array, but not `null`;
- an `object.source_id`, when present, refers to a source ID in `sources.json`;
- an optional `evidence.source_id`, when present, refers to a source ID in `sources.json`;
- additional relation metadata is allowed.

## 5. `citations.json`

`citations.json` is an object containing an `anchors` array. The array may be empty.

Minimal form:

```json
{
  "schema_version": "1.0",
  "anchors": []
}
```

Each anchor requires:

```json
{
  "id": "SRC-0001:p0001",
  "source_id": "SRC-0001",
  "kind": "paragraph",
  "start_line": 1,
  "end_line": 1
}
```

Rules:

- anchor IDs are unique;
- `source_id` refers to a source in `sources.json`;
- `kind` is non-empty;
- line numbers are positive integers and `end_line` is not smaller than `start_line`;
- `text_sha256`, when present, is a lowercase SHA-256 digest;
- additional citation metadata is allowed.

## 6. Compatibility

Implementations must:

- reject missing canonical files;
- reject malformed JSON and broken references;
- ignore unknown optional fields;
- preserve package content when importing;
- apply no content-specific logic.

The package format is frozen at `1.0`. Foundation release version `2.0.0` finalizes this standard without changing the format identifier used by existing packages.


## 7. Package Quality Specification (PQS)

The following rules define the editorial quality standard for packages. They do **not** change the package format and require no importer changes.

### PQS-1 Compatibility
Packages must remain fully compatible with the canonical package format. No additional mandatory files or importer behaviour may be required.

### PQS-2 Extension Principle
Quality improvements belong inside package content. Foundation and the package format remain unchanged.

### PQS-3 Reference Principle
When equivalent primary content already exists in another package, packages should reference that content instead of duplicating it.

### PQS-4 Source Attribution
Editorial summaries should preserve traceability to their originating source(s). Comparisons are allowed, but author positions should remain distinguishable.

### PQS-5 Knowledge Unit
Each file under `data/` should represent one coherent semantic topic.

### PQS-6 Relations
Semantic links should be represented through `relations.json` rather than proprietary side files.

### PQS-7 Stable Identifiers
Published identifiers should remain stable across package updates.

### PQS-8 Gold Certification
A package may designate itself as a Gold Standard package only after satisfying both the canonical package format and these PQS editorial guidelines.
