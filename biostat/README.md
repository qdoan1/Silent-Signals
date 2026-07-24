# Biostat Lane — Student B · *The Investigator*

Owns the inferential pipeline in R: honest prevalence estimates, confounding-aware
association modeling, and publication-grade statistical reporting.

> **Goal:** defensible estimates of prevalence and association (odds ratios with CIs).

## Environment

R 4.x. Install the packages:

```r
install.packages(c(
  "tidyverse",   # data wrangling + ggplot2
  "gtsummary",   # Table 1 and regression tables
  "broom",       # tidy model output
  "car",         # regression diagnostics (VIF, etc.)
  "dagitty",     # causal DAGs
  "arrow",       # read the shared cleaned parquet
  "forestplot"   # odds-ratio forest plot (or use ggplot2)
))
```

Optional (Week 3 causal stretch): `WeightIt`, `MatchIt`, `survey` for propensity-score / IPW.

## Layout

```
biostat/
├── README.md
└── R/
    ├── 01_table1.R          # Week 1 — Table 1 + prevalence by subgroup
    ├── 02_associations.R    # Week 2 — logistic regression, ORs + 95% CIs, FDR
    └── 03_final_model.R      # Week 3 — final multivariable model, forest plot, diagnostics
```

Create each script as you reach that week — `01_table1.R` is provided as a starter.

## Week-by-week (Biostat lane)

- **Week 1** — Table 1 (diabetic vs. non-diabetic); prevalence overall and by sex, age band,
  smoking status; epidemiology-focused EDA + a first DAG sketch of plausible confounders.
- **Week 2** — logistic-regression associations for each candidate risk factor; explicit
  confounding adjustment guided by the DAG; multiple-testing control (FDR / Bonferroni);
  odds ratios with 95% CIs.
- **Week 3** — final multivariable logistic model; calibration & goodness-of-fit
  (Hosmer–Lemeshow); adjusted odds-ratio forest plot; effect modification (does the
  HbA1c–diabetes association differ by age or BMI?); optional causal estimate (PS / IPW)
  for one exposure such as BMI.
- **Week 4** — statistical methods appendix (specification, assumptions, sensitivity
  checks); publication-quality tables (Table 1, adjusted associations, forest plot).

## Guardrails

- An odds ratio without confounding adjustment is not a causal effect.
- Correct for multiple testing across the risk-factor panel.
- Treat `smoking_history == "No Info"` as *unknown*, not a status.
- Check model assumptions and calibration before trusting the estimates.
