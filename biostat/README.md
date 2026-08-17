# Biostat Lane — Student B · *The Investigator*

Owns the inferential pipeline in R: honest prevalence estimates, confounding-aware
association modeling, and publication-grade statistical reporting.

> **Goal:** defensible estimates of prevalence and association (odds ratios with CIs).

## Environment

R 4.x. One command, from the repo root:

```bash
Rscript biostat/R/00_setup.R
```

That installs anything missing, loads every package, prints the version table, and
round-trips a parquet file through `arrow` to prove the cross-lane handoff works. It
exits non-zero on failure, so it doubles as a check.

The packages (as listed below) are `tidyverse`, `gtsummary`, `broom`, `car`, `dagitty`,
`arrow` and `forestplot`.

### Why a pinned snapshot

`00_setup.R` installs from a **dated CRAN snapshot**, not a rolling mirror:

```
https://packagemanager.posit.co/cran/2026-08-03
```

A rolling mirror gives each student whatever CRAN happens to hold that day, so the two
laptops silently drift apart — exactly the failure mode the reproducibility self-check in
[`docs/RUBRIC.md`](../docs/RUBRIC.md) is about. Bump the snapshot date deliberately, in a
PR, and tell the other lane.

### System libraries (macOS)

R packages here compile from source, and three of them need C libraries that macOS does
not ship. Without them `tidyverse` and `car` **fail to install**:

```bash
brew install harfbuzz fribidi nlopt
```

- `harfbuzz` + `fribidi` → `textshaping` → `ragg` → `tidyverse`
- `nlopt` → `nloptr` → `lme4` → `pbkrtest` → `car`

Install these *before* running `00_setup.R`. On Linux the equivalents are
`libharfbuzz-dev libfribidi-dev libnlopt-dev`.

Optional (Week 3 causal stretch): `WeightIt`, `MatchIt`, `survey` for propensity-score / IPW.

### Verified versions

**Verified 2026-08-17** — R 4.6.1 (2026-06-24), aarch64-apple-darwin25.4.0, macOS Tahoe
26.5.2, via `Rscript biostat/R/00_setup.R` (exit 0).

| Package | Version |
| --- | --- |
| tidyverse | 2.0.0 |
| gtsummary | 2.5.1 |
| broom | 1.0.13 |
| car | 3.1.5 |
| dagitty | 0.3.4 |
| arrow | 25.0.0 |
| forestplot | 3.2.0 |

The `arrow` parquet round-trip passed, so the ML lane's `pyarrow` → biostat `arrow`
handoff for `data/diabetes_clean.parquet` is proven, not assumed.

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
