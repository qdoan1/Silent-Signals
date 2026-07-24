# Four-Week Plan

**Legend:** 🟨 Joint / shared · 🟦 Student A · ML · 🟩 Student B · Biostat

---

## Week 1 — Foundations: Shared ground truth
*Acquire, explore, and understand the data together before splitting off.*

**🟨 Joint work**
- **Download** the Diabetes Prediction Dataset from Kaggle (one clean CSV: 100,000 patients, 8 features).
- **Agree on the target together:** the `diabetes` column (1 = diabetes, 0 = not) — and confirm how each feature is defined.
- **Co-author the data dictionary:** variable, type, units, and the encoding for the two categoricals (`gender`, `smoking_history`) — verify together that there are no missing values.
- Note the **class balance** (~8.5% positive) up front — it drives every later metric choice.
- Set up the shared repo, environments, and the Monday/Wed/Fri rhythm.

**🟦 Student A · ML**
- Build a reproducible **data-loading + preprocessing pipeline** (encode categoricals, scale — functions, not copy-paste).
- EDA focused on **predictors**: distributions, correlations, leakage hunt — visualized with matplotlib/seaborn.
- Draft the **train/test split** strategy and a naïve baseline (majority-class + logistic regression).

**🟩 Student B · Biostat**
- Build **Table 1**: describe the cohort and compare diabetic vs. non-diabetic groups.
- Compute the **prevalence** of diabetes overall and by sex, age band, and smoking status.
- EDA focused on **epidemiology**: plausible confounders and a first DAG sketch.

> **Milestone 1:** Shared analysis dataset + data dictionary committed; each student presents one EDA figure at the Friday sync.

---

## Week 2 — Core methods: Build the two engines
*Tracks diverge: a predictive baseline vs. an inferential baseline.*

**🟦 Student A · ML**
- Feature engineering: encode `gender` & `smoking_history`, add age bands / BMI categories, scale numeric features.
- Train & compare **logistic regression, decision tree, k-NN, and random forest** with clean k-fold cross-validation.
- Evaluate deliberately with a **confusion matrix, precision, recall, F1, and ROC-AUC** given class imbalance.
- Establish a **clinical baseline** to beat (e.g. a simple rule / existing risk score).

**🟩 Student B · Biostat**
- **Logistic regression:** associations between diabetes and each candidate risk factor.
- Handle **confounding** explicitly using the DAG; adjust models accordingly.
- **Multiple-testing** control (FDR / Bonferroni) across the risk-factor panel.
- Report **odds ratios with 95% confidence intervals**.

**🟨 Joint checkpoint**
- Compare feature lists: which variables the model leans on vs. which the biostatistician finds significant.
- Reconcile disagreements — is a "top feature" real signal, confounded, or leakage?

> **Milestone 2:** A working v1 predictive model (with CV scores) and a table of adjusted associations (odds ratios + CIs), both in the repo.

---

## Week 3 — Advanced & rigorous: Depth — trust, fairness, and causality
*Make each engine defensible — then connect them.*

**🟦 Student A · ML**
- **Hyperparameter tuning** with `GridSearchCV`; final model selection on the untouched test set.
- **Model interpretation:** tree feature importances, logistic-regression coefficients, and permutation importance.
- **Fairness & bias audit:** compare accuracy, precision, and recall across sex, age band, and smoking-status subgroups.
- **Error analysis:** inspect the confusion matrix and false negatives — who does the model miss, and why does it matter?
- Optional: **k-means clustering** to explore natural risk subgroups in the data.

**🟩 Student B · Biostat**
- Build the **final multivariable logistic model**; check calibration & goodness-of-fit (Hosmer–Lemeshow).
- Produce an adjusted **odds-ratio forest plot** across all risk factors.
- **Effect modification:** does the HbA1c–diabetes association differ by age or BMI?
- Optional: a **causal estimate** (propensity-score / IPW) for one key exposure (e.g. BMI).

**🟨 Joint synthesis**
- Do the ML model's most important features match the biostatistician's significant risk factors? (a shared validation!)
- Where they disagree — is it confounding, an interaction, or an artifact of encoding?

> **Milestone 3:** Final tuned model with a fairness & interpretation report; final adjusted logistic model with an odds-ratio forest plot. A joint figure comparing ML feature importance to adjusted odds ratios.

---

## Week 4 — Integrate & communicate: Tell one story
*Package the science into a report, a site, and a talk.*

**🟨 Joint work**
- Write the **joint report** in Quarto: intro → data → prediction → inference → synthesis → limitations.
- Design a headline **"prediction meets explanation"** figure comparing both approaches.
- Write an honest **limitations** section (cross-sectional design, dataset provenance, generalizability).
- Build a short **slide deck** and rehearse a 10-minute presentation.

**🟦 Student A · ML**
- Freeze the model, export a **model card** (intended use, metrics, subgroup performance, caveats).
- Optional stretch: a tiny **Streamlit / Shiny risk-score demo**.

**🟩 Student B · Biostat**
- Write the **statistical methods appendix** (model specification, assumptions, sensitivity checks).
- Produce publication-quality tables (Table 1, adjusted association table, odds-ratio forest plot).

> **Final:** Published Quarto site + slide deck + clean repo with README, model card, and methods appendix. A joint 10-minute presentation.

---

## Stretch goals
- Validate on a second diabetes dataset (e.g. Pima or the CDC BRFSS indicators) to test generalization.
- Try a gradient-boosting classifier (scikit-learn `HistGradientBoosting`) and compare it to the core models.
- Handle class imbalance deliberately (class weights or SMOTE) and measure the effect on recall.
- Sensitivity analysis for unmeasured confounding (E-value).

## Common pitfalls to coach on
- Trusting 96% accuracy on an ~8.5%-positive target — **check recall!**
- Encoding or scaling before the train/test split → **leakage**.
- Reading feature importance as a causal effect.
- Forgetting the "No Info" smoking category means *unknown*, not a value.
- Tuning on the test set instead of a validation fold.
