# ML Lane — Student A · *The Predictor*

Owns the predictive pipeline end-to-end in scikit-learn: from a reproducible preprocessing
pipeline to a well-evaluated, interpretable risk model that is stress-tested for bias.

> **Goal:** a well-validated model that beats a clinical baseline and can be clearly explained.

## Environment

Python 3.11+. Core stack: `pandas`, `numpy`, `matplotlib`, `seaborn`, `scikit-learn`,
`pyarrow`, `jupyter`.

There are **two** dependency files and they do different jobs:

| File | Role | Use it when |
| --- | --- | --- |
| `requirements.txt` | **Source of truth** for direct dependencies — human-readable floors (`pandas>=2.0`) with comments | You are adding or updating a dependency |
| `requirements-lock.txt` | The exact package set, transitive deps included, from a verified run | You want to reproduce the verified environment precisely |

### Exact reproduction (recommended for the other lane / a fresh machine)

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements-lock.txt
python ml/src/verify_env.py
```

### Updating dependencies

Edit `requirements.txt` (never loosen a floor just to make an install pass), then:

```bash
pip install -r requirements.txt
python ml/src/verify_env.py          # must pass before you regenerate the lock
pip freeze > requirements-lock.txt   # then restore the header comment block
```

The lock file carries a header recording the Python version, platform and date it was
generated. Keep that header when regenerating — it is what makes the pin auditable.

### Verifying

`ml/src/verify_env.py` is the one-command check. It asserts Python 3.11+, prints every
core package's version, reports the optional extras without failing when they are absent,
round-trips a DataFrame through parquet (the handoff the biostat lane depends on), fits a
toy `LogisticRegression`, and confirms `data_pipeline.py` imports from a clean env. It
exits non-zero on any failure.

```bash
python ml/src/verify_env.py
```

**Verified 2026-08-17** on Python 3.12.13 (Darwin arm64, macOS 26.5.2):

| Package | Version |
| --- | --- |
| pandas | 3.0.5 |
| numpy | 2.5.2 |
| matplotlib | 3.11.1 |
| seaborn | 0.13.2 |
| scikit-learn | 1.9.0 |
| pyarrow | 24.0.0 |
| notebook (jupyter) | 7.6.2 |
| kaggle *(optional)* | 2.2.4 |
| streamlit *(optional)* | 1.61.1 |

## Layout

```
ml/
├── README.md
├── model_card.md            # freeze the final model's card here (Week 4)
├── src/
│   └── data_pipeline.py     # reproducible load + preprocess (shared cleaned parquet)
└── notebooks/
    ├── 01_eda.ipynb         # Week 1 — predictor-focused EDA + baseline
    ├── 02_models.ipynb      # Week 2 — LR / tree / k-NN / RF with k-fold CV
    └── 03_tuning_fairness.ipynb  # Week 3 — tuning, interpretation, fairness audit
```

Create the notebooks as you reach each week — the filenames above are the agreed convention.

## Week-by-week (ML lane)

- **Week 1** — reproducible loading + preprocessing pipeline (functions, not copy-paste);
  predictor-focused EDA (distributions, correlations, leakage hunt); train/test split +
  naïve baseline (majority-class + logistic regression).
- **Week 2** — feature engineering (encode `gender` & `smoking_history`, age/BMI bands,
  scale); train & compare logistic regression, decision tree, k-NN, random forest with
  clean k-fold CV; evaluate with confusion matrix, precision/recall/F1, ROC-AUC; establish
  a clinical baseline to beat.
- **Week 3** — `GridSearchCV` tuning; final selection on the untouched test set; model
  interpretation (tree importances, LR coefficients, permutation importance); fairness &
  bias audit across sex / age band / smoking status; error analysis on false negatives;
  optional k-means for risk subgroups.
- **Week 4** — freeze the model, export the **model card** (`model_card.md`); optional
  Streamlit risk-score demo.

## Guardrails (don't get burned)

- **Check recall**, not just accuracy — the target is only ~8.5% positive.
- Fit encoders/scalers **inside CV or after the split** — never before (leakage).
- Feature importance ≠ causal effect.
- `smoking_history == "No Info"` means *unknown*, not a value.
- Tune on a validation fold, never on the test set.
