# Research OS Package Validator

The dependency-free validator checks Research OS Package Standard 1.0 as finalized by Foundation 2.0.0.

## Requirements

- Python 3.9 or newer
- no third-party dependencies

## Usage

Directory:

```bash
python3 validator/validator.py examples/minimal-package
```

Archive:

```bash
python3 validator/validator.py package.zip
python3 validator/validator.py package.rpk
```

A valid package exits with code `0`. An invalid package exits with code `1` and lists all detected errors. Incorrect command usage exits with code `2`.

The validator checks canonical files, metadata types, identifiers, semantic versions, source paths, UTF-8 text, optional hashes and byte lengths, relation references, and citation anchor references.
