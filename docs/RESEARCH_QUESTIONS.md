# Research Questions

The project is organized around four central questions. Each maps to a lane (or both) and
a concrete deliverable.

| # | Question | Primary lane | Answered by |
| - | --- | --- | --- |
| 1 | What is the **prevalence** of diabetes overall and across age and BMI subgroups? | 🧬 Biostat | Table 1 + prevalence estimates by subgroup |
| 2 | Can a **machine-learning model predict** diabetes from routine measurements better than a simple clinical rule? | 🤖 ML | Cross-validated model vs. clinical baseline (ROC-AUC, recall) |
| 3 | Which factors are merely **predictive** vs. plausibly **causal**? | 🤝 Joint | ML feature importance vs. confounding-adjusted odds ratios |
| 4 | How well would the model **generalize** beyond this cohort — and what are the **fairness** implications? | 🤖 ML (+ Joint) | Subgroup fairness audit; optional external-dataset validation |

## Framing

Type 2 diabetes develops silently: HbA1c, blood glucose, and BMI drift upward long before a
diagnosis. The unifying question:

> **Who is silently at risk, why, and how well can we see it coming from a handful of
> routine clinical measurements?**

## How the two lenses converge

- The biostatistician establishes the **honest baseline** — the true prevalence and which
  associations survive confounding adjustment.
- The ML student builds a model that must **beat that baseline and explain itself**.
- In synthesis, we ask: *do the model's most important features match the significant,
  adjusted risk factors?* Agreement is a shared validation; disagreement points to
  confounding, interaction, or an encoding artifact.
