# Copilot Instructions

## Overview

`paccomp` is a single-file Python CLI tool (`paccomp.py`) that compares two plain-text package list files and reports packages unique to each file and those in common.

## Running the tool

```bash
python paccomp.py <file_a> <file_b>
```

Each input file is a plain-text file with one package name per line. Blank lines are ignored.

## Key conventions

- All logic lives in `paccomp.py`; there is no package structure.
- `load_packages` returns a `set[str]` — package comparison is set-based (no ordering, no duplicates).
- Errors (e.g., missing files) are printed to `stderr` and exit with code `1`.
- Output sections are always printed in the order: only in A → only in B → common count, each sorted alphabetically.
- Type hints are used on all function signatures.
