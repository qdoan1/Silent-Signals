# Data Dictionary — Diabetes Prediction Dataset

**Source:** [Kaggle · iammustafatz/diabetes-prediction-dataset](https://www.kaggle.com/datasets/iammustafatz/diabetes-prediction-dataset)
**Rows:** 100,000 patients · **Columns:** 8 features + 1 target · **Missing values:** none

This is the **co-authored, shared source of truth**. Both lanes must agree here before any
divergent analysis. Changes require a PR reviewed by both students.

## Target

| Variable | Type | Values | Notes |
| --- | --- | --- | --- |
| `diabetes` | binary int | `1` = has diabetes, `0` = does not | The prediction target and the outcome for inference. **Class balance ≈ 8.5% positive** — imbalanced; drives every metric choice. |

## Features

| Variable | Type | Units / encoding | Notes |
| --- | --- | --- | --- |
| `gender` | categorical | `Female`, `Male`, `Other` | Categorical — encode explicitly. `Other` is rare; decide handling together. |
| `age` | numeric | years | Continuous; consider **age bands** for subgroup / epidemiology work. |
| `hypertension` | binary int | `1` = yes, `0` = no | Comorbidity. |
| `heart_disease` | binary int | `1` = yes, `0` = no | Comorbidity. |
| `smoking_history` | categorical | `never`, `No Info`, `current`, `former`, `ever`, `not current` | ⚠️ **`No Info` means *unknown*, not a smoking status** — do not treat it as a real category value without noting it. |
| `bmi` | numeric | kg/m² | Body mass index; consider **BMI categories** (underweight/normal/overweight/obese). |
| `HbA1c_level` | numeric | % | Glycated hemoglobin — average blood sugar over ~2–3 months. Strong signal. |
| `blood_glucose_level` | numeric | mg/dL | Current blood glucose. Strong signal — watch for it dominating the model. |

## Agreed encoding conventions

- **Categoricals** (`gender`, `smoking_history`) are one-hot / dummy encoded. Encoding is
  fit **inside** cross-validation or **after** the train/test split — never before (leakage).
- **Numeric scaling** (for k-NN, logistic regression) is likewise fit on training data only.
- **`smoking_history == "No Info"`** is retained as its own explicit "unknown" indicator,
  not collapsed into `never`.
- Derived variables (age bands, BMI categories) are documented here when added, with their
  exact cut points.

## Derived variables

_Add rows as the shared pipeline introduces them._

| Variable | Derived from | Definition / cut points | Added by |
| --- | --- | --- | --- |
| `age_band` | `age` | e.g. `<30, 30–44, 45–59, 60+` (confirm together) | TBD |
| `bmi_category` | `bmi` | `<18.5, 18.5–24.9, 25–29.9, ≥30` | TBD |

## Provenance & caveats

- **Cross-sectional** dataset — captures a snapshot, not longitudinal progression. No causal
  claims from raw associations without explicit adjustment (and even then, cautiously).
- Dataset provenance is a Kaggle upload; treat generalizability to real clinical populations
  as a limitation to state in the report.
