# paccomp

A small personal utility to compare package lists between two Arch Linux machines, making it easy to spot what's installed on one system but not the other — and keep both in sync.

## Motivation

When maintaining multiple Arch Linux systems (e.g. a desktop and a laptop), it's easy for the installed package sets to drift apart over time. `paccomp` solves this by comparing two exported package lists and clearly showing what each system has that the other doesn't.

## Usage

### 1. Export your package lists

On each machine, run:

```bash
pacman -Qqe > packages.txt
```

Copy both files to the same location (or transfer one from the remote machine via `scp`, `rsync`, etc.).

### 2. Compare them

```bash
python paccomp.py packages_machine_a.txt packages_machine_b.txt
```

### Example output

```
Only in 'packages_machine_a.txt' (3):
  - discord
  - steam
  - wine

Only in 'packages_machine_b.txt' (2):
  - libreoffice-fresh
  - thunderbird

Common packages: 312
```

## Requirements

- Python 3.10+
- No external dependencies

## Notes

- Input files should contain one package name per line (the format produced by `pacman -Qqe`).
- Blank lines are ignored.
- Errors (e.g. missing files) are printed to `stderr` and exit with code `1`.
