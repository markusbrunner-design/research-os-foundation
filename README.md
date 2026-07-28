# Research OS Foundation

**Release:** 2.0.0 — Final Platform Freeze  
**Package format:** Research OS Package Standard 1.0

Research OS Foundation defines the small, stable, content-neutral package standard used by Research OS and Research OS Packages.

The project consists permanently of exactly three parts:

1. **Research OS** — the application
2. **Research OS Foundation** — the package standard and validator
3. **Research OS Packages** — independent knowledge packages

## Scope

The Foundation contains only:

- the permanent core principles
- the package standard
- the package validator
- one synthetic minimal example
- release history and license

It contains no application UI, no knowledge, no concrete people, works, religions, scientific domains, package names, or content-specific rules.

## Validate a Package

```bash
python3 validator/validator.py examples/minimal-package
```

The validator also accepts `.zip` and `.rpk` archives:

```bash
python3 validator/validator.py path/to/package.rpk
```

A valid package returns:

```text
VALID: <package>
```

## Stability

Foundation 2.0.0 is the final frozen Foundation release. The package format remains `1.0` for compatibility with existing packages. Future Foundation changes are limited to corrections that do not alter the architecture or package model.

> Research OS grows through knowledge, not through architecture.


## Foundation 2.0.1
This release documents the Package Quality Specification (PQS). The package format, validator expectations and importer behaviour remain unchanged.
