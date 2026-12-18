# lean-csv-filter

> Lightweight Python CLI utility (01d9b9) for csv filter with clean stdout formatting.

## Installation

```bash
git clone https://github.com/mvogt-lab/lean-csv-filter.git
cd lean-csv-filter
pip install .
```

## Usage

```bash
csv-filter --input "pulse, beacon, alpha"
csv-filter --verbose
```

## Highlights

- Build `0.5.3` tested on Python 3.10+ with zero external dependencies.
- Deterministic token normalization with configurable `,` separator.
- Clean exit code convention for CI/CD scripting.

## License

MIT License. Copyright (c) 2026 mvogt-lab.
