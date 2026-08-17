"""Verify the ML lane's Python environment from a clean checkout.

Reproducibility (15%) starts with "it runs on the other person's machine". This
script proves the lane's stack is actually usable — not just that the packages
import, but that the two things the shared pipeline rests on really work: the
parquet round-trip that carries the cleaned dataset between lanes, and a
scikit-learn fit.

Design notes
------------
- **Core** packages (the uncommented top block of ``requirements.txt``) are
  required; a missing one is a failure.
- **Optional** packages (``kaggle``, ``streamlit``) are reported present/absent
  but never fail the run — they are marked optional in ``requirements.txt`` and
  must stay that way.
- The parquet smoke test writes to a temp dir, never into ``data/``.
- Exits non-zero on any failure, so it doubles as a check.

Usage
-----
    python ml/src/verify_env.py
"""
from __future__ import annotations

import importlib
import os
import sys
import tempfile
from pathlib import Path

# Keep matplotlib headless — this script may run over SSH or in CI.
os.environ.setdefault("MPLBACKEND", "Agg")

MIN_PYTHON = (3, 11)

# Import name -> name as it appears in requirements.txt.
CORE_PACKAGES = {
    "pandas": "pandas",
    "numpy": "numpy",
    "matplotlib": "matplotlib",
    "seaborn": "seaborn",
    "sklearn": "scikit-learn",
    "pyarrow": "pyarrow",
    # requirements.txt asks for the `jupyter` metapackage; `notebook` is the
    # importable piece of it, so that is what we import and version here.
    "notebook": "notebook",
}

OPTIONAL_PACKAGES = {
    "kaggle": "kaggle",
    "streamlit": "streamlit",
}

failures: list[str] = []


def fail(message: str) -> None:
    failures.append(message)
    print(f"  FAIL: {message}")


def rule(title: str) -> None:
    print(f"\n---- {title} " + "-" * max(0, 74 - len(title)))


def version_of(module) -> str:
    """Best-effort version string for an imported module."""
    version = getattr(module, "__version__", None)
    if version:
        return str(version)
    # Some distributions (notably jupyter's metapackages) expose no __version__.
    try:
        from importlib.metadata import version as dist_version

        return dist_version(CORE_PACKAGES.get(module.__name__, module.__name__))
    except Exception:
        return "unknown"


def check_python() -> None:
    rule("Interpreter")
    print(f"  {sys.version.splitlines()[0]}")
    print(f"  executable: {sys.executable}")
    if sys.version_info < MIN_PYTHON:
        fail(
            f"Python {MIN_PYTHON[0]}.{MIN_PYTHON[1]}+ required, "
            f"found {sys.version_info.major}.{sys.version_info.minor}"
        )


def check_core() -> dict[str, object]:
    rule("Core packages (required)")
    width = max(len(name) for name in CORE_PACKAGES.values())
    loaded: dict[str, object] = {}

    for import_name, dist_name in CORE_PACKAGES.items():
        try:
            module = importlib.import_module(import_name)
        except ImportError as exc:
            print(f"  {dist_name:<{width}}  MISSING")
            fail(f"core package `{dist_name}` failed to import: {exc}")
            continue
        loaded[import_name] = module
        print(f"  {dist_name:<{width}}  {version_of(module)}")

    return loaded


def check_optional() -> None:
    rule("Optional packages (absence is not a failure)")
    width = max(len(name) for name in OPTIONAL_PACKAGES.values())

    for import_name, dist_name in OPTIONAL_PACKAGES.items():
        try:
            module = importlib.import_module(import_name)
        except ImportError:
            print(f"  {dist_name:<{width}}  absent  (optional)")
            continue
        print(f"  {dist_name:<{width}}  {version_of(module)}")


def smoke_test_parquet(loaded: dict[str, object]) -> None:
    """Round-trip a DataFrame through parquet — the cross-lane handoff."""
    rule("Smoke test: pandas -> parquet -> pandas")
    if "pandas" not in loaded or "pyarrow" not in loaded:
        fail("cannot run the parquet smoke test without pandas and pyarrow")
        return

    pd = loaded["pandas"]
    original = pd.DataFrame(
        {"id": [1, 2, 3], "hba1c": [5.1, 6.4, 7.2], "label": ["a", "b", "c"]}
    )

    # Temp dir, never data/ — this is throwaway, not an artifact.
    with tempfile.TemporaryDirectory() as tmp:
        target = Path(tmp) / "silent_signals_smoke.parquet"
        try:
            original.to_parquet(target, engine="pyarrow", index=False)
            round_tripped = pd.read_parquet(target, engine="pyarrow")
        except Exception as exc:
            fail(f"parquet round-trip raised {type(exc).__name__}: {exc}")
            return

    print(f"  wrote + read back {len(round_tripped)} rows x {len(round_tripped.columns)} cols")
    if original.equals(round_tripped):
        print("  round-trip is identical to the original")
    else:
        fail("parquet round-trip did not return identical data")


def smoke_test_sklearn(loaded: dict[str, object]) -> None:
    """Fit a real model, so we know the stack computes and not just imports."""
    rule("Smoke test: sklearn LogisticRegression")
    if "sklearn" not in loaded:
        fail("cannot run the sklearn smoke test without scikit-learn")
        return

    try:
        from sklearn.linear_model import LogisticRegression

        X = [[0.0], [1.0], [2.0], [3.0]]
        y = [0, 0, 1, 1]
        model = LogisticRegression().fit(X, y)
        predictions = [int(p) for p in model.predict(X)]
    except Exception as exc:
        fail(f"sklearn fit raised {type(exc).__name__}: {exc}")
        return

    print(f"  fitted on {len(X)} toy rows; predictions: {predictions}")
    if predictions == y:
        print("  separable toy problem recovered correctly")
    else:
        fail(f"sklearn did not fit the toy problem (got {predictions}, want {y})")


def check_pipeline_importable() -> None:
    """The existing shared pipeline must import from a clean env."""
    rule("Shared pipeline importable")
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    try:
        import data_pipeline
    except Exception as exc:
        fail(f"could not import ml/src/data_pipeline.py: {type(exc).__name__}: {exc}")
        return

    print(f"  TARGET             {data_pipeline.TARGET}")
    print(f"  NUMERIC_FEATURES   {data_pipeline.NUMERIC_FEATURES}")
    print(f"  BINARY_FEATURES    {data_pipeline.BINARY_FEATURES}")
    print(f"  CATEGORICAL_FEATURES {data_pipeline.CATEGORICAL_FEATURES}")
    print(f"  FEATURES           {len(data_pipeline.FEATURES)} total")


def main() -> int:
    print("Verifying the Silent Signals ML lane environment")

    check_python()
    loaded = check_core()
    check_optional()
    smoke_test_parquet(loaded)
    smoke_test_sklearn(loaded)
    check_pipeline_importable()

    rule("Result")
    if failures:
        print(f"  FAILED ({len(failures)} check(s)):")
        for message in failures:
            print(f"    - {message}")
        return 1

    print("  PASSED: Python environment ready.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
