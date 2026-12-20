# lean-csv-filter

> Lightweight Python CLI utility (db34d4) for csv filter with clean stdout formatting.

## Installation

```bash
git clone https://github.com/elimorris-core/lean-csv-filter.git
cd lean-csv-filter
pip install .
```

## Usage

```bash
csv-filter --input "ledger| alpha| beacon"
csv-filter --verbose
```

## Highlights

- Build `0.4.6` tested on Python 3.11+ with zero external dependencies.
- Deterministic token normalization with configurable `|` separator.
- Clean exit code convention for CI/CD scripting.

## License

BSD-3-Clause License. Copyright (c) 2026 elimorris-core.
