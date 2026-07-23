# Research OS Foundation

Research OS Foundation defines the small, stable, public standard used by the Research OS ecosystem.

Research OS has exactly three repository types:

1. `research-os` — the application
2. `research-os-foundation` — the shared package standard, documentation, example, and validator
3. `research-os-package-*` — independent knowledge packages

No fourth repository type is permitted.

## Purpose

The Foundation exists to make knowledge packages easy to create, validate, exchange, and preserve.

It contains only:

- the permanent core principles
- the package standard
- contribution guidance
- one minimal example
- one small validator

The Foundation is not a framework, application, service, registry, or architecture experiment.

## Create a Package

1. Copy `examples/minimal-package`.
2. Edit `manifest.json`.
3. Edit `sources.json`.
4. Add UTF-8 source files under `data/`.
5. Run:

```bash
python3 validator/validator.py path/to/package
```

A valid package returns:

```text
VALID: path/to/package
```

## Repositories

- Application: `research-os`
- Foundation: `research-os-foundation`
- Knowledge packages: `research-os-package-*`

## Guiding Rule

> Research OS grows through knowledge, not through architecture.

See [CORE_PRINCIPLES.md](CORE_PRINCIPLES.md) for the permanent project constitution.
