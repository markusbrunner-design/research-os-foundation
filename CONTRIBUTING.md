# Contributing

Research OS Foundation values simple, practical contributions.

## Before Contributing

Read:

- `CORE_PRINCIPLES.md`
- `PACKAGE_STANDARD.md`

Any contribution that adds unnecessary architecture or introduces a fourth repository type will be rejected.

## Improve the Foundation

Foundation changes should be rare.

Good contributions include:

- correcting an error
- clarifying an unclear rule
- simplifying documentation
- fixing the validator
- improving the minimal example without making it larger

## Create a Knowledge Package

1. Copy `examples/minimal-package`.
2. Rename and edit the package metadata.
3. Add source files under `data/`.
4. Run the validator.
5. Publish public packages in a repository named `research-os-package-*`.

Private packages must remain private.

## Validate

```bash
python3 validator/validator.py path/to/package
```

## Pull Requests

A pull request should:

- solve one clear problem
- remain small
- preserve backward compatibility when possible
- avoid new dependencies unless strictly necessary
- comply with the three-repository-type maximum

Simplicity is preferred over sophistication.
