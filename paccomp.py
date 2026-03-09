#!/usr/bin/env python3

import argparse
import sys
from pathlib import Path


def load_packages(filepath: str) -> set[str]:
    path = Path(filepath)
    if not path.exists():
        print(f"Error: file '{filepath}' not found.", file=sys.stderr)
        sys.exit(1)
    packages = {line.strip() for line in path.read_text().splitlines() if line.strip()}
    return packages


def compare_packages(file_a: str, file_b: str) -> None:
    packages_a = load_packages(file_a)
    packages_b = load_packages(file_b)

    common = packages_a & packages_b
    only_in_a = packages_a - common
    only_in_b = packages_b - common

    print(f"\nOnly in '{file_a}' ({len(only_in_a)}):")
    for pkg in sorted(only_in_a):
        print(f"  - {pkg}")

    print(f"\nOnly in '{file_b}' ({len(only_in_b)}):")
    for pkg in sorted(only_in_b):
        print(f"  - {pkg}")

    print(f"\nCommon packages: {len(common)}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Compare two package list files and show differences."
    )
    parser.add_argument("file_a", help="First package list file")
    parser.add_argument("file_b", help="Second package list file")
    args = parser.parse_args()

    compare_packages(args.file_a, args.file_b)


if __name__ == "__main__":
    main()
