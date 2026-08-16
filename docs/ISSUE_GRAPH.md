# Issue Dependency Graph

The whole tracker for [`qdoan1/Silent-Signals`](https://github.com/qdoan1/Silent-Signals/issues) in one picture: **47 issues**, four weekly milestone gates, and every blocking relationship between them.

An arrow **A → B** means *A blocks B* — B cannot start until A is closed. The `Blocked by:` line in each issue body is the machine-readable source of truth; [`.github/workflows/issue-dependency-lock.yml`](../.github/workflows/issue-dependency-lock.yml) reads it hourly and locks or unlocks each issue accordingly.

**Shapes** — `[ ]` task · `{{ }}` milestone gate · `( )` stretch goal. **Colours** — blue = ML lane (`qdoan1`), green = biostat lane (`uyenhmar19`), yellow = joint (both).

```mermaid
graph LR
  subgraph week1["Week 1 — Foundations: shared ground truth"]
    direction LR
    J1["#1 Download and verify the Kaggle diabetes dataset"]
    J2["#2 Agree the target definition (diabetes) and record the ~…"]
    J3["#3 Co-author the shared data dictionary"]
    J4["#4 Set up both environments and the Mon/Wed/Fri rhythm + l…"]
    J5["#5 Build the shared cleaning pipeline → data/diabetes_clea…"]
    ML1["#6 Reproducible load + preprocessing functions"]
    ML2["#7 Predictor-focused EDA + leakage hunt"]
    ML3["#8 Train/test split strategy + naïve baselines"]
    BS1["#9 Table 1: cohort description, diabetic vs. non-diabetic"]
    BS2["#10 Prevalence overall and by sex, age band, and smoking st…"]
    BS3["#11 Epidemiology EDA + first DAG sketch of plausible confou…"]
    M1{{"#12 Milestone 1 — shared dataset + dictionary committed; on…"}}
  end
  subgraph week2["Week 2 — Core methods: build the two engines"]
    direction LR
    ML4["#13 Feature engineering: encode gender/smoking_history, age…"]
    ML5["#14 Train and compare logistic regression, decision tree, k…"]
    ML6["#15 Evaluation suite under class imbalance: confusion matri…"]
    ML7["#16 Establish the clinical baseline the model must beat"]
    BS4["#17 Unadjusted logistic associations per candidate risk factor"]
    BS5["#18 DAG-guided confounding adjustment"]
    BS6["#19 Multiple-testing control (FDR / Bonferroni) across the…"]
    BS7["#20 Adjusted odds-ratio table with 95% confidence intervals"]
    J6["#21 Wednesday cross-review: reconcile top ML features vs. s…"]
    M2{{"#22 Milestone 2 — v1 predictive model with CV scores + adju…"}}
  end
  subgraph week3["Week 3 — Advanced &amp; rigorous: trust, fairness, causality"]
    direction LR
    ML8["#23 GridSearchCV tuning + final model selection on the unto…"]
    ML9["#24 Model interpretation: tree importances, LR coefficients…"]
    ML10["#25 Fairness &amp; bias audit across sex, age band, smoking status"]
    ML11["#26 Error analysis: confusion matrix and false negatives…"]
    ML12(["#27 k-means clustering to explore natural risk subgroups"])
    BS8["#28 Final multivariable logistic model + calibration / Hosm…"]
    BS9["#29 Adjusted odds-ratio forest plot"]
    BS10["#30 Effect modification: does the HbA1c–diabetes associatio…"]
    BS11(["#31 Causal estimate for BMI via propensity score / IPW"])
    J7["#32 Joint synthesis: ML feature importance vs. adjusted odd…"]
    M3{{"#33 Milestone 3 — tuned model with fairness &amp; interpretatio…"}}
  end
  subgraph week4["Week 4 — Integrate &amp; communicate: tell one story"]
    direction LR
    J8["#34 Write the joint Quarto report: intro → data → predictio…"]
    J9["#35 Design the headline 'prediction meets explanation' figure"]
    J10["#36 Write the honest limitations section"]
    J11["#37 Build the slide deck and rehearse the 10-minute talk"]
    ML13["#38 Freeze the model and complete the model card"]
    ML14(["#39 Streamlit / Shiny interactive risk-score demo"])
    BS12["#40 Statistical methods appendix"]
    BS13["#41 Publication-quality tables: Table 1, adjusted associati…"]
    J12["#42 Reproducibility pass + rubric self-check: main runs raw…"]
    FINAL{{"#43 Final — published Quarto site, slide deck, clean repo w…"}}
  end
  subgraph stretch["Stretch goals (no milestone)"]
    direction LR
    ST1(["#44 Validate on a second dataset (Pima or CDC BRFSS) to tes…"])
    ST2(["#45 Compare a HistGradientBoostingClassifier against the co…"])
    ST3(["#46 Handle class imbalance deliberately (class weights / SM…"])
    ST4(["#47 E-value sensitivity analysis for unmeasured confounding"])
  end

  J1 --> J2
  J1 --> J3
  J2 --> J3
  J3 --> J5
  J3 --> ML1
  ML1 --> ML2
  J5 --> ML2
  ML1 --> ML3
  J3 --> BS1
  J5 --> BS1
  J3 --> BS2
  J5 --> BS2
  J3 --> BS3
  J3 --> M1
  J5 --> M1
  ML2 --> M1
  ML3 --> M1
  BS1 --> M1
  BS2 --> M1
  BS3 --> M1
  M1 --> ML4
  ML4 --> ML5
  ML5 --> ML6
  ML3 --> ML7
  M1 --> BS4
  BS3 --> BS5
  BS4 --> BS5
  BS4 --> BS6
  BS5 --> BS7
  BS6 --> BS7
  ML6 --> J6
  BS7 --> J6
  ML6 --> M2
  ML7 --> M2
  BS7 --> M2
  J6 --> M2
  M2 --> ML8
  ML8 --> ML9
  ML8 --> ML10
  ML8 --> ML11
  ML4 --> ML12
  M2 --> BS8
  BS8 --> BS9
  BS8 --> BS10
  BS8 --> BS11
  ML9 --> J7
  BS9 --> J7
  ML8 --> M3
  ML9 --> M3
  ML10 --> M3
  ML11 --> M3
  BS8 --> M3
  BS9 --> M3
  BS10 --> M3
  J7 --> M3
  M3 --> J8
  J7 --> J9
  M3 --> J10
  J8 --> J11
  J9 --> J11
  ML8 --> ML13
  ML10 --> ML13
  ML11 --> ML13
  ML13 --> ML14
  BS8 --> BS12
  BS10 --> BS12
  BS1 --> BS13
  BS7 --> BS13
  BS9 --> BS13
  J8 --> J12
  J10 --> J12
  J11 --> J12
  ML13 --> J12
  BS12 --> J12
  BS13 --> J12
  J12 --> FINAL
  ML8 --> ST1
  ML5 --> ST2
  ML5 --> ST3
  BS8 --> ST4

  classDef ml fill:#dbeafe,stroke:#1d76db,stroke-width:1px,color:#0b2545;
  classDef biostat fill:#dcfce7,stroke:#0e8a16,stroke-width:1px,color:#052e16;
  classDef joint fill:#fef9c3,stroke:#b58900,stroke-width:1px,color:#3b2f00;
  classDef gate stroke-width:3px;
  class J5,ML1,ML2,ML3,ML4,ML5,ML6,ML7,ML8,ML9,ML10,ML11,ML12,ML13,ML14,ST1,ST2,ST3 ml;
  class BS1,BS2,BS3,BS4,BS5,BS6,BS7,BS8,BS9,BS10,BS11,BS12,BS13,ST4 biostat;
  class J1,J2,J3,J4,M1,J6,M2,J7,M3,J8,J9,J10,J11,J12,FINAL joint;
  class M1,M2,M3,FINAL gate;
```

## Legend — every node, its issue number and its assignee

| Node | Issue | Title | Lane | Assignee(s) | Milestone | Blocked by | Blocks |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `J1` | [#1](https://github.com/qdoan1/Silent-Signals/issues/1) | Download and verify the Kaggle diabetes dataset (100k rows, no missing values) | 🤝 Joint | `@qdoan1`, `@uyenhmar19` | Week 1 | none | #2, #3 |
| `J2` | [#2](https://github.com/qdoan1/Silent-Signals/issues/2) | Agree the target definition (`diabetes`) and record the ~8.5% class balance | 🤝 Joint | `@qdoan1`, `@uyenhmar19` | Week 1 | #1 | #3 |
| `J3` | [#3](https://github.com/qdoan1/Silent-Signals/issues/3) | Co-author the shared data dictionary (`dictionary/data_dictionary.md`) | 🤝 Joint | `@qdoan1`, `@uyenhmar19` | Week 1 | #1, #2 | #5, #6, #9, #10, #11, #12 |
| `J4` | [#4](https://github.com/qdoan1/Silent-Signals/issues/4) | Set up both environments and the Mon/Wed/Fri rhythm + living log in README | 🤝 Joint | `@qdoan1`, `@uyenhmar19` | Week 1 | none | none |
| `J5` | [#5](https://github.com/qdoan1/Silent-Signals/issues/5) | Build the shared cleaning pipeline → `data/diabetes_clean.parquet` (`ml/src/data_pipeline.py`) | 🤖 ML · Student A | `@qdoan1` | Week 1 | #3 | #7, #9, #10, #12 |
| `ML1` | [#6](https://github.com/qdoan1/Silent-Signals/issues/6) | Reproducible load + preprocessing functions (no copy-paste) | 🤖 ML · Student A | `@qdoan1` | Week 1 | #3 | #7, #8 |
| `ML2` | [#7](https://github.com/qdoan1/Silent-Signals/issues/7) | Predictor-focused EDA + leakage hunt (`ml/notebooks/01_eda.ipynb`) | 🤖 ML · Student A | `@qdoan1` | Week 1 | #6, #5 | #12 |
| `ML3` | [#8](https://github.com/qdoan1/Silent-Signals/issues/8) | Train/test split strategy + naïve baselines (majority class, logistic regression) | 🤖 ML · Student A | `@qdoan1` | Week 1 | #6 | #12, #16 |
| `BS1` | [#9](https://github.com/qdoan1/Silent-Signals/issues/9) | Table 1: cohort description, diabetic vs. non-diabetic (`biostat/R/01_table1.R`) | 🧬 Biostat · Student B | `@uyenhmar19` | Week 1 | #3, #5 | #12, #41 |
| `BS2` | [#10](https://github.com/qdoan1/Silent-Signals/issues/10) | Prevalence overall and by sex, age band, and smoking status | 🧬 Biostat · Student B | `@uyenhmar19` | Week 1 | #3, #5 | #12 |
| `BS3` | [#11](https://github.com/qdoan1/Silent-Signals/issues/11) | Epidemiology EDA + first DAG sketch of plausible confounders | 🧬 Biostat · Student B | `@uyenhmar19` | Week 1 | #3 | #12, #18 |
| `M1` | [#12](https://github.com/qdoan1/Silent-Signals/issues/12) | Milestone 1 — shared dataset + dictionary committed; one EDA figure each at the Friday sync | 🤝 Joint | `@qdoan1`, `@uyenhmar19` | Week 1 | #3, #5, #7, #8, #9, #10, #11 | #13, #17 |
| `ML4` | [#13](https://github.com/qdoan1/Silent-Signals/issues/13) | Feature engineering: encode `gender`/`smoking_history`, age bands, BMI categories, scaling — all inside the pipeline | 🤖 ML · Student A | `@qdoan1` | Week 2 | #12 | #14, #27 |
| `ML5` | [#14](https://github.com/qdoan1/Silent-Signals/issues/14) | Train and compare logistic regression, decision tree, k-NN, random forest with clean k-fold CV (`ml/notebooks/02_models.ipynb`) | 🤖 ML · Student A | `@qdoan1` | Week 2 | #13 | #15, #45, #46 |
| `ML6` | [#15](https://github.com/qdoan1/Silent-Signals/issues/15) | Evaluation suite under class imbalance: confusion matrix, precision/recall/F1, ROC-AUC | 🤖 ML · Student A | `@qdoan1` | Week 2 | #14 | #21, #22 |
| `ML7` | [#16](https://github.com/qdoan1/Silent-Signals/issues/16) | Establish the clinical baseline the model must beat | 🤖 ML · Student A | `@qdoan1` | Week 2 | #8 | #22 |
| `BS4` | [#17](https://github.com/qdoan1/Silent-Signals/issues/17) | Unadjusted logistic associations per candidate risk factor (`biostat/R/02_associations.R`) | 🧬 Biostat · Student B | `@uyenhmar19` | Week 2 | #12 | #18, #19 |
| `BS5` | [#18](https://github.com/qdoan1/Silent-Signals/issues/18) | DAG-guided confounding adjustment | 🧬 Biostat · Student B | `@uyenhmar19` | Week 2 | #11, #17 | #20 |
| `BS6` | [#19](https://github.com/qdoan1/Silent-Signals/issues/19) | Multiple-testing control (FDR / Bonferroni) across the risk-factor panel | 🧬 Biostat · Student B | `@uyenhmar19` | Week 2 | #17 | #20 |
| `BS7` | [#20](https://github.com/qdoan1/Silent-Signals/issues/20) | Adjusted odds-ratio table with 95% confidence intervals | 🧬 Biostat · Student B | `@uyenhmar19` | Week 2 | #18, #19 | #21, #22, #41 |
| `J6` | [#21](https://github.com/qdoan1/Silent-Signals/issues/21) | Wednesday cross-review: reconcile top ML features vs. significant adjusted factors | 🤝 Joint | `@qdoan1`, `@uyenhmar19` | Week 2 | #15, #20 | #22 |
| `M2` | [#22](https://github.com/qdoan1/Silent-Signals/issues/22) | Milestone 2 — v1 predictive model with CV scores + adjusted association table, both in the repo | 🤝 Joint | `@qdoan1`, `@uyenhmar19` | Week 2 | #15, #16, #20, #21 | #23, #28 |
| `ML8` | [#23](https://github.com/qdoan1/Silent-Signals/issues/23) | `GridSearchCV` tuning + final model selection on the untouched test set (`ml/notebooks/03_tuning_fairness.ipynb`) | 🤖 ML · Student A | `@qdoan1` | Week 3 | #22 | #24, #25, #26, #33, #38, #44 |
| `ML9` | [#24](https://github.com/qdoan1/Silent-Signals/issues/24) | Model interpretation: tree importances, LR coefficients, permutation importance | 🤖 ML · Student A | `@qdoan1` | Week 3 | #23 | #32, #33 |
| `ML10` | [#25](https://github.com/qdoan1/Silent-Signals/issues/25) | Fairness & bias audit across sex, age band, smoking status | 🤖 ML · Student A | `@qdoan1` | Week 3 | #23 | #33, #38 |
| `ML11` | [#26](https://github.com/qdoan1/Silent-Signals/issues/26) | Error analysis: confusion matrix and false negatives — who does the model miss? | 🤖 ML · Student A | `@qdoan1` | Week 3 | #23 | #33, #38 |
| `ML12` | [#27](https://github.com/qdoan1/Silent-Signals/issues/27) | k-means clustering to explore natural risk subgroups | 🤖 ML · Student A | `@qdoan1` | Week 3 | #13 | none |
| `BS8` | [#28](https://github.com/qdoan1/Silent-Signals/issues/28) | Final multivariable logistic model + calibration / Hosmer–Lemeshow (`biostat/R/03_final_model.R`) | 🧬 Biostat · Student B | `@uyenhmar19` | Week 3 | #22 | #29, #30, #31, #33, #40, #47 |
| `BS9` | [#29](https://github.com/qdoan1/Silent-Signals/issues/29) | Adjusted odds-ratio forest plot | 🧬 Biostat · Student B | `@uyenhmar19` | Week 3 | #28 | #32, #33, #41 |
| `BS10` | [#30](https://github.com/qdoan1/Silent-Signals/issues/30) | Effect modification: does the HbA1c–diabetes association differ by age or BMI? | 🧬 Biostat · Student B | `@uyenhmar19` | Week 3 | #28 | #33, #40 |
| `BS11` | [#31](https://github.com/qdoan1/Silent-Signals/issues/31) | Causal estimate for BMI via propensity score / IPW | 🧬 Biostat · Student B | `@uyenhmar19` | Week 3 | #28 | none |
| `J7` | [#32](https://github.com/qdoan1/Silent-Signals/issues/32) | Joint synthesis: ML feature importance vs. adjusted odds ratios — agree, or explain the gap | 🤝 Joint | `@qdoan1`, `@uyenhmar19` | Week 3 | #24, #29 | #33, #35 |
| `M3` | [#33](https://github.com/qdoan1/Silent-Signals/issues/33) | Milestone 3 — tuned model with fairness & interpretation report; final adjusted model with forest plot; joint comparison figure | 🤝 Joint | `@qdoan1`, `@uyenhmar19` | Week 3 | #23, #24, #25, #26, #28, #29, #30, #32 | #34, #36 |
| `J8` | [#34](https://github.com/qdoan1/Silent-Signals/issues/34) | Write the joint Quarto report: intro → data → prediction → inference → synthesis → limitations (`report/report.qmd`) | 🤝 Joint | `@qdoan1`, `@uyenhmar19` | Week 4 | #33 | #37, #42 |
| `J9` | [#35](https://github.com/qdoan1/Silent-Signals/issues/35) | Design the headline "prediction meets explanation" figure | 🤝 Joint | `@qdoan1`, `@uyenhmar19` | Week 4 | #32 | #37 |
| `J10` | [#36](https://github.com/qdoan1/Silent-Signals/issues/36) | Write the honest limitations section (cross-sectional design, provenance, generalizability) | 🤝 Joint | `@qdoan1`, `@uyenhmar19` | Week 4 | #33 | #42 |
| `J11` | [#37](https://github.com/qdoan1/Silent-Signals/issues/37) | Build the slide deck and rehearse the 10-minute talk (`report/slides.qmd`) | 🤝 Joint | `@qdoan1`, `@uyenhmar19` | Week 4 | #34, #35 | #42 |
| `ML13` | [#38](https://github.com/qdoan1/Silent-Signals/issues/38) | Freeze the model and complete the model card (`ml/model_card.md`) | 🤖 ML · Student A | `@qdoan1` | Week 4 | #23, #25, #26 | #39, #42 |
| `ML14` | [#39](https://github.com/qdoan1/Silent-Signals/issues/39) | Streamlit / Shiny interactive risk-score demo | 🤖 ML · Student A | `@qdoan1` | Week 4 | #38 | none |
| `BS12` | [#40](https://github.com/qdoan1/Silent-Signals/issues/40) | Statistical methods appendix (specification, assumptions, sensitivity checks) | 🧬 Biostat · Student B | `@uyenhmar19` | Week 4 | #28, #30 | #42 |
| `BS13` | [#41](https://github.com/qdoan1/Silent-Signals/issues/41) | Publication-quality tables: Table 1, adjusted associations, forest plot | 🧬 Biostat · Student B | `@uyenhmar19` | Week 4 | #9, #20, #29 | #42 |
| `J12` | [#42](https://github.com/qdoan1/Silent-Signals/issues/42) | Reproducibility pass + rubric self-check: `main` runs raw CSV → final figures in one command | 🤝 Joint | `@qdoan1`, `@uyenhmar19` | Week 4 | #34, #36, #37, #38, #40, #41 | #43 |
| `FINAL` | [#43](https://github.com/qdoan1/Silent-Signals/issues/43) | Final — published Quarto site, slide deck, clean repo with README, model card, methods appendix | 🤝 Joint | `@qdoan1`, `@uyenhmar19` | Week 4 | #42 | none |
| `ST1` | [#44](https://github.com/qdoan1/Silent-Signals/issues/44) | Validate on a second dataset (Pima or CDC BRFSS) to test generalization | 🤖 ML · Student A | `@qdoan1` | — | #23 | none |
| `ST2` | [#45](https://github.com/qdoan1/Silent-Signals/issues/45) | Compare a `HistGradientBoostingClassifier` against the core models | 🤖 ML · Student A | `@qdoan1` | — | #14 | none |
| `ST3` | [#46](https://github.com/qdoan1/Silent-Signals/issues/46) | Handle class imbalance deliberately (class weights / SMOTE) and measure the recall effect | 🤖 ML · Student A | `@qdoan1` | — | #14 | none |
| `ST4` | [#47](https://github.com/qdoan1/Silent-Signals/issues/47) | E-value sensitivity analysis for unmeasured confounding | 🧬 Biostat · Student B | `@uyenhmar19` | — | #28 | none |

## Ready on day one

Everything else is locked until its prerequisites close.

- [#1](https://github.com/qdoan1/Silent-Signals/issues/1) — Download and verify the Kaggle diabetes dataset (100k rows, no missing values) (`@qdoan1`, `@uyenhmar19`)
- [#4](https://github.com/qdoan1/Silent-Signals/issues/4) — Set up both environments and the Mon/Wed/Fri rhythm + living log in README (`@qdoan1`, `@uyenhmar19`)

## How the gates work

The four milestone gates are **parent issues**: their blockers are registered as GitHub sub-issues, so each gate shows a live progress bar as the week's work closes.

- [#12](https://github.com/qdoan1/Silent-Signals/issues/12) **Milestone 1** ← #3, #5, #7, #8, #9, #10, #11
- [#22](https://github.com/qdoan1/Silent-Signals/issues/22) **Milestone 2** ← #15, #16, #20, #21
- [#33](https://github.com/qdoan1/Silent-Signals/issues/33) **Milestone 3** ← #23, #24, #25, #26, #28, #29, #30, #32
- [#43](https://github.com/qdoan1/Silent-Signals/issues/43) **Final** ← #42

