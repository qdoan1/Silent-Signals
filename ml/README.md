# ML Lane — Student A · *The Predictor*

Owns the predictive pipeline end-to-end in scikit-learn: from a reproducible preprocessing
pipeline to a well-evaluated, interpretable risk model that is stress-tested for bias.

> **Goal:** a well-validated model that beats a clinical baseline and can be clearly explained.

## Environment

Python 3.11+. From the repo root:

```bash
pip install -r requirements.txt
```

Core stack: `pandas`, `numpy`, `matplotlib`, `seaborn`, `scikit-learn`.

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
