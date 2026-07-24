"""Reproducible data loading + preprocessing for the Silent Signals ML lane.

This is the *shared* pipeline that turns the raw Kaggle CSV into a small cleaned
analysis dataset. Both lanes read the same cleaned parquet so the ground truth
never diverges.

Design notes
------------
- Loading and light cleaning happen here. **Leakage-sensitive** steps (fitting
  encoders/scalers) belong inside a scikit-learn ``Pipeline`` fit on training
  data only — see ``build_preprocessor`` — NOT baked into the saved parquet.
- ``smoking_history == "No Info"`` is an explicit *unknown* indicator, not a real
  smoking status (see the data dictionary).

Usage
-----
    python ml/src/data_pipeline.py \
        --raw data/diabetes_prediction_dataset.csv \
        --out data/diabetes_clean.parquet
"""
from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd

TARGET = "diabetes"
NUMERIC_FEATURES = ["age", "bmi", "HbA1c_level", "blood_glucose_level"]
BINARY_FEATURES = ["hypertension", "heart_disease"]
CATEGORICAL_FEATURES = ["gender", "smoking_history"]
FEATURES = NUMERIC_FEATURES + BINARY_FEATURES + CATEGORICAL_FEATURES


def load_raw(csv_path: str | Path) -> pd.DataFrame:
    """Load the raw Kaggle CSV and validate the expected columns are present."""
    df = pd.read_csv(csv_path)
    expected = set(FEATURES + [TARGET])
    missing = expected - set(df.columns)
    if missing:
        raise ValueError(f"Raw data is missing expected columns: {sorted(missing)}")
    return df


def clean(df: pd.DataFrame) -> pd.DataFrame:
    """Light, leakage-free cleaning shared by both lanes.

    The Kaggle dataset has no missing values, so this mostly enforces types and
    documents intent. Add derived variables (age bands, BMI categories) here only
    after both students agree on the cut points in the data dictionary.
    """
    df = df.copy()

    # Normalise categorical text.
    df["gender"] = df["gender"].astype("category")
    df["smoking_history"] = df["smoking_history"].astype("category")

    # Explicit unknown indicator for smoking (do NOT collapse into "never").
    df["smoking_unknown"] = (df["smoking_history"] == "No Info").astype(int)

    # Sanity checks.
    assert df[TARGET].isin([0, 1]).all(), "target must be binary 0/1"
    assert not df[FEATURES].isna().any().any(), "unexpected missing values in features"

    return df


def build_preprocessor():
    """Return a leakage-safe scikit-learn ColumnTransformer.

    Fit this **inside cross-validation / on the training split only**. Kept next to
    the cleaning code so both notebooks import the same definition.
    """
    from sklearn.compose import ColumnTransformer
    from sklearn.preprocessing import OneHotEncoder, StandardScaler

    return ColumnTransformer(
        transformers=[
            ("num", StandardScaler(), NUMERIC_FEATURES),
            ("cat", OneHotEncoder(handle_unknown="ignore"), CATEGORICAL_FEATURES),
        ],
        remainder="passthrough",  # keeps binary features as-is
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--raw", required=True, help="Path to raw Kaggle CSV.")
    parser.add_argument("--out", required=True, help="Path for cleaned parquet output.")
    args = parser.parse_args()

    df = clean(load_raw(args.raw))
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(out, index=False)

    pos_rate = df[TARGET].mean()
    print(f"Wrote {len(df):,} rows -> {out}")
    print(f"Positive (diabetes) rate: {pos_rate:.1%}")


if __name__ == "__main__":
    main()
