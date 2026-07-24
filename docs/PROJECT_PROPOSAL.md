# Silent Signals — Project Proposal

**A 1-month collaborative data-science project** · 4 weeks · ~12–15 hrs/wk each ·
2 students, paired tracks · Dataset: Diabetes 100k (Kaggle, free) · Python + R

---

## One dataset, two scientific personalities

Type 2 diabetes often develops silently — elevated HbA1c, rising blood glucose and BMI
long before a diagnosis. Using the **Diabetes Prediction Dataset** (100,000 clean patient
records on Kaggle), the pair investigates: *who is silently at risk, why, and how well can
we see it coming from a handful of routine clinical measurements?*

1. **Shared foundation.** Both students load the same clean Kaggle CSV, co-author one
   data dictionary, and agree on the target and feature encoding. No divergence until the
   ground truth is shared.
2. **Two lenses.** The ML student asks *"how accurately can we predict it?"* The
   biostatistics student asks *"what actually drives it, and by how much?"*
3. **One conclusion.** They merge findings into a joint report where *prediction meets
   explanation* — comparing an interpretable ML model against causal, confounding-aware
   inference.

> **Why this project is unusual.** Most student projects are solo Kaggle-style
> leaderboards. Here the two roles are structurally interdependent: the biostatistician's
> prevalence and confounding analysis sets the honest baseline the ML model must beat *and*
> explain, while the ML student's feature-importance output feeds the biostatistician's
> hypothesis list. Neither can write the final chapter alone.

## Central research questions

- What is the prevalence of diabetes overall and across age and BMI subgroups?
- Can a machine-learning model predict diabetes from routine measurements better than a
  simple clinical rule?
- Which factors are merely *predictive* vs. plausibly *causal*?
- How well would the model generalize beyond this narrow cohort — and what are the fairness
  implications?

## Why this dataset

- **Free & open** — one CSV on Kaggle, no credentialing.
- **Big enough to learn well** — 100,000 rows; well-tuned models reach ~96% accuracy.
- **Clean & beginner-friendly** — no missing values, no outlier scrubbing needed; 8 clear
  features + one target.
- **Real signals** — HbA1c, blood glucose, BMI, age, hypertension, heart disease, smoking
  history.

## The team

### 🤖 Student A — Machine Learning & Data Science · *The Predictor*

Owns the predictive pipeline: from feature engineering to a well-evaluated, interpretable
risk model that is stress-tested for bias — built end-to-end in scikit-learn.

- **Goal:** a well-validated model that beats a clinical baseline and can be clearly explained.
- Train/test split, k-fold cross-validation, and simple hyperparameter tuning.
- Logistic regression, decision trees, k-nearest neighbors, random forest.
- Evaluation (confusion matrix, precision/recall/F1, ROC-AUC), feature importance & a
  subgroup fairness audit.

### 🧬 Student B — Biostatistics · *The Investigator*

Owns the inferential pipeline: honest prevalence estimates, rigorous missing-data handling,
and confounding-aware association modeling.

- **Goal:** defensible estimates of prevalence and association (odds ratios with CIs).
- Prevalence & Table 1 across subgroups (sex, age, smoking).
- Logistic-regression associations, DAGs, confounding, multiple testing.
- Model diagnostics, goodness-of-fit, and sensitivity analysis.

### 🤝 How they stay coupled

- **Mon** — 15-min sync: agree on the week's shared artifact (data version, target def, feature list).
- **Wed** — Cross-review: A explains a model output; B pressure-tests it statistically.
- **Fri** — Merge to shared repo; update the joint README & log open questions.

## Tools & environment

A shared Git repo with two language lanes. Everything below is free.

| Tool | Role |
| --- | --- |
| Python 3.11+ | ML lane core |
| pandas / numpy | data wrangling |
| matplotlib / seaborn | data visualization |
| scikit-learn | models, CV, metrics |
| permutation importance | model interpretation |
| R 4.x | Biostat lane core |
| broom / car (R) | logistic regression |
| gtsummary (R) | Table 1 & models |
| dagitty | causal DAGs |
| Quarto | shared reporting |
| Git + GitHub | collaboration |
| Jupyter / RStudio | notebooks |

**Repo layout (shared):** `/data` (gitignored raw + a small cleaned parquet), `/dictionary`
(the co-authored data dictionary), `/ml` (Student A), `/biostat` (Student B), `/report`
(joint Quarto site), `/figures`. One `README.md` as the living lab notebook.

**ML toolkit note.** Student A's methods are drawn from the **AI4ALL** curriculum: an
accessible, ethics-forward, scikit-learn-based workflow — supervised classification,
standard evaluation, feature importance, and a fairness/bias audit — rather than heavyweight
tooling like gradient-boosting libraries or SHAP. The emphasis is on *understanding and
interrogating* a model, not maximizing a leaderboard.

## Four weeks, week by week

See [`MILESTONES.md`](MILESTONES.md) for the full week-by-week plan with per-lane tasks and
milestones.

## Skills each student walks away with

**🤖 Student A gains**
- Train/test split & leak-free cross-validation
- Core scikit-learn classifiers (logistic regression, trees, k-NN, random forest)
- Honest evaluation: confusion matrix, precision/recall/F1, ROC-AUC
- Model interpretation with feature & permutation importance
- Algorithmic fairness / bias & subgroup auditing
- Reproducible ML pipelines & model cards

**🧬 Student B gains**
- Descriptive epidemiology & Table 1
- Confounding & causal reasoning with DAGs
- Logistic regression & odds-ratio interpretation
- Multiple-testing correction
- Propensity-score / IPW causal estimation
- Publication-grade statistical reporting

**Shared meta-skills:** Git collaboration, reproducible research, reading and defining
variables from real-world documentation, scientific writing, and — most importantly —
translating between a predictive and an inferential worldview.

## Deliverables & rubric

See [`DELIVERABLES.md`](DELIVERABLES.md) and [`RUBRIC.md`](RUBRIC.md).

---

*Adapted from the Silent Signals project proposal. Dataset: Diabetes Prediction Dataset via
Kaggle (`kaggle.com/datasets/iammustafatz/diabetes-prediction-dataset`).*
