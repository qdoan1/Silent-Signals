# Silent Signals

> A 1-month paired data-science project. Two students, one public health dataset,
> two complementary lenses — a predictive engine and rigorous inference — converging
> on a single evidence-based story about **who is silently at risk for type 2 diabetes**.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

---

## The big idea

Type 2 diabetes often develops silently — elevated HbA1c, rising blood glucose and
BMI long before a diagnosis. Using the [Diabetes Prediction Dataset](https://www.kaggle.com/datasets/iammustafatz/diabetes-prediction-dataset)
(100,000 clean patient records on Kaggle), the pair investigates:

> *Who is silently at risk, why, and how well can we see it coming from a handful
> of routine clinical measurements?*

The two roles are structurally interdependent:

- 🤖 **Student A — Machine Learning.** *"How accurately can we predict it?"* Owns the
  predictive pipeline end-to-end in scikit-learn, stress-tested for bias.
- 🧬 **Student B — Biostatistics.** *"What actually drives it, and by how much?"* Owns
  the inferential pipeline: honest prevalence estimates and confounding-aware
  association modeling in R.

The biostatistician's prevalence and confounding analysis sets the honest baseline the
ML model must beat *and* explain, while the ML student's feature-importance output feeds
the biostatistician's hypothesis list. **Neither can write the final chapter alone.**

## Central research questions

1. What is the prevalence of diabetes overall and across age and BMI subgroups?
2. Can a machine-learning model predict diabetes from routine measurements better than a
   simple clinical rule?
3. Which factors are merely *predictive* vs. plausibly *causal*?
4. How well would the model generalize beyond this cohort — and what are the fairness
   implications?

## Repository layout

```
Silent-Signals/
├── data/          # raw CSV (gitignored) + small cleaned parquet — see data/README.md
├── dictionary/    # the co-authored data dictionary (shared ground truth)
├── ml/            # Student A — scikit-learn predictive pipeline (Python)
├── biostat/       # Student B — inferential / epidemiology pipeline (R)
├── report/        # joint Quarto report site
├── figures/       # exported figures shared across lanes
└── docs/          # proposal, plan, rubric, collaboration rhythm
```

## Getting started

1. **Get the data** — follow [`data/README.md`](data/README.md) to download the Kaggle CSV.
2. **Python (ML lane)** — `pip install -r requirements.txt` (Python 3.11+).
3. **R (Biostat lane)** — install the packages listed in [`biostat/README.md`](biostat/README.md).
4. **Read** [`dictionary/data_dictionary.md`](dictionary/data_dictionary.md) — the shared
   contract for the target and every feature.

## Documentation

| Doc | What's inside |
| --- | --- |
| [Project proposal](docs/PROJECT_PROPOSAL.md) | The full vision, in detail |
| [4-week plan](docs/MILESTONES.md) | Week-by-week tasks and milestones |
| [Research questions](docs/RESEARCH_QUESTIONS.md) | The questions we're answering |
| [Collaboration rhythm](docs/COLLABORATION.md) | Mon/Wed/Fri sync cadence |
| [Deliverables](docs/DELIVERABLES.md) | What exists at the end |
| [Rubric](docs/RUBRIC.md) | How the project is judged |
| [Issue graph](docs/ISSUE_GRAPH.md) | Every issue, its lane and its dependencies |
| [Data dictionary](dictionary/data_dictionary.md) | Every variable, defined |

## Living lab notebook

Use the section below as a running log. Add dated entries at the Friday sync.

<!-- LOG:START -->
### Week 0 — Setup
- `YYYY-MM-DD` — Repo scaffolded; environments and Mon/Wed/Fri rhythm agreed.
- `2026-08-16` — Issue tracker set up: 47 issues across the four weekly milestones, assigned by
  lane (ML → `@qdoan1`, biostat → `@uyenhmar19`, joint → both), wired into a dependency graph
  ([`docs/ISSUE_GRAPH.md`](docs/ISSUE_GRAPH.md)). Blocked issues are locked until their
  prerequisites close; `.github/workflows/issue-dependency-lock.yml` keeps that in sync.
  Ready to start: [#1](https://github.com/qdoan1/Silent-Signals/issues/1) (get the data) and
  [#4](https://github.com/qdoan1/Silent-Signals/issues/4) (environments + rhythm).
<!-- LOG:END -->

---

*Dataset: Diabetes Prediction Dataset via Kaggle (`kaggle.com/datasets/iammustafatz/diabetes-prediction-dataset`).
Swap the dataset (Pima, CDC BRFSS, Framingham) to re-theme without changing the structure.*
