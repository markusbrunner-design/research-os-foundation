# Changelog

## 2.0.1
- Added non-normative/editorial Package Quality Specification (PQS). No package format changes. No importer changes.

# Changelog

## 2.0.0 — 2026-07-23

Final frozen release of Research OS Foundation.

### Finalized

- Canonical package layout with `manifest.json`, `sources.json`, `relations.json`, `citations.json`, and `data/`.
- Content-neutral package rules and validator behavior.
- Validation of directories, ZIP archives, and RPK archives.
- Cross-reference checks for sources, relations, and citation anchors.
- Optional SHA-256 and byte-length integrity checks.
- Synthetic minimal reference package.

### Removed

- Contribution workflow from the frozen Foundation.
- Validator documentation nested inside `validator/`.

### Stability

- Foundation release 2.0.0 freezes Package Standard format `1.0`.
- No architectural or package-model changes are planned after this release.

## 1.0.0 — 2026-07-23

Initial stable Foundation release.
