"""Verify the raw Kaggle CSV before any analysis touches it.

Verification only: this script reads the raw file and asserts its shape,
completeness and category levels. It never cleans, recodes, drops or imputes
anything, and it writes nothing. Run it after downloading the dataset (see
``data/README.md``) and any time the raw file is replaced.

The R lane runs the same checks independently in ``biostat/R/00_verify_data.R``;
both must report identical facts.

Design notes
------------
- ``gender`` and ``smoking_history`` levels are reported **verbatim**, in the
  order pandas observes them, so that casing and the ``No Info`` marker stay
  visible. ``smoking_history == "No Info"`` is an *unknown* indicator, not a
  smoking status (see the data dictionary).
- Exits non-zero on any failed assertion so it works as a check in CI or a
  pre-analysis gate.

Usage
-----
    python ml/src/verify_data.py
    python ml/src/verify_data.py --raw path/to/diabetes_prediction_dataset.csv
"""
from __future__ import annotations

import argparse
import hashlib
import sys
from pathlib import Path

import pandas as pd

DEFAULT_RAW = "data/diabetes_prediction_dataset.csv"

EXPECTED_ROWS = 100_000
EXPECTED_COLS = 9
CATEGORICAL_COLUMNS = ["gender", "smoking_history"]

CHUNK_BYTES = 1 << 20


def sha256_file(path: Path) -> str:
    """SHA-256 of the file on disk, read in chunks."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(CHUNK_BYTES), b""):
            digest.update(chunk)
    return digest.hexdigest()


def rule(title: str) -> None:
    print(f"\n---- {title} " + "-" * max(0, 74 - len(title)))


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify the raw Kaggle CSV.")
    parser.add_argument("--raw", default=DEFAULT_RAW, help="Path to raw Kaggle CSV.")
    args = parser.parse_args()

    path = Path(args.raw)
    if not path.exists():
        print(f"FAIL: missing {path} - download it first (see data/README.md).")
        return 1

    failures: list[str] = []

    def check(condition: bool, message: str) -> None:
        if not condition:
            failures.append(message)
            print(f"  FAIL: {message}")

    print(f"Verifying {path}")
    df = pd.read_csv(path)

    # ---- Checksum ------------------------------------------------------------
    rule("SHA-256")
    checksum = sha256_file(path)
    print(f"  {checksum}")
    print(f"  reproduce: shasum -a 256 {path}")

    # ---- Shape ---------------------------------------------------------------
    rule("Shape")
    n_rows, n_cols = df.shape
    print(f"  rows: {n_rows:,}    columns: {n_cols}")
    check(n_rows == EXPECTED_ROWS, f"expected {EXPECTED_ROWS:,} rows, found {n_rows:,}")
    check(n_cols == EXPECTED_COLS, f"expected {EXPECTED_COLS} columns, found {n_cols}")

    print("  columns in file order:")
    for i, name in enumerate(df.columns, start=1):
        print(f"    {i}. {name}")

    # ---- Missing values ------------------------------------------------------
    rule("Missing values per column")
    missing = df.isna().sum()
    width = max(len(str(c)) for c in df.columns)
    for name, count in missing.items():
        print(f"  {str(name):<{width}}  {count}")
    check(
        bool((missing == 0).all()),
        f"expected zero missing values, found: {missing[missing > 0].to_dict()}",
    )

    # ---- Dtypes --------------------------------------------------------------
    rule("Dtype per column")
    for name, dtype in df.dtypes.items():
        print(f"  {str(name):<{width}}  {dtype}")

    # ---- Categorical levels, verbatim ---------------------------------------
    for column in CATEGORICAL_COLUMNS:
        rule(f"Observed levels of `{column}` (verbatim)")
        check(column in df.columns, f"expected a `{column}` column")
        if column not in df.columns:
            continue
        # sort=False keeps first-seen file order; no relabelling, no case folding.
        counts = df[column].value_counts(sort=False, dropna=False)
        level_width = max(len(repr(level)) for level in counts.index)
        for level, count in counts.items():
            print(f"  {repr(level):<{level_width}}  {count:>7,}")
        print(f"  ({len(counts)} distinct levels)")

    if "smoking_history" in df.columns:
        print(
            '\n  NOTE: "No Info" is an UNKNOWN marker, not a smoking status.\n'
            "        Never silently collapse it into `never`."
        )

    # ---- Verdict -------------------------------------------------------------
    rule("Result")
    if failures:
        print(f"  FAILED ({len(failures)} check(s)):")
        for message in failures:
            print(f"    - {message}")
        return 1

    print("  PASSED: all assertions hold.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
