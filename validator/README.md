# Package Validator

The validator checks whether a folder follows Research OS Package Standard 1.0.

## Requirements

- Python 3.9 or newer
- no third-party dependencies

## Usage

From the Foundation repository:

```bash
python3 validator/validator.py examples/minimal-package
```

Valid result:

```text
VALID: examples/minimal-package
```

Invalid packages return a non-zero exit code and list all detected errors.
