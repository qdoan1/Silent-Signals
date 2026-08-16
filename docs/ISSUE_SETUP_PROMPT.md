# Prompt — Set up the Silent Signals issue tracker

Copy everything below the line into Claude Code (run it from a clone of this repo, with
GitHub access to `qdoan1/silent-signals`).

---

You are setting up the GitHub issue tracker for `qdoan1/silent-signals`, a 4-week paired
data-science project. Read `README.md`, `CONTRIBUTING.md`, `docs/MILESTONES.md`,
`docs/PROJECT_PROPOSAL.md`, `docs/DELIVERABLES.md`, `docs/RUBRIC.md`,
`docs/RESEARCH_QUESTIONS.md`, `docs/COLLABORATION.md`, `dictionary/data_dictionary.md`,
`ml/README.md`, and `biostat/README.md` first so every issue you write matches the
project's own vocabulary and guardrails.

Then do all of the following.

## 1. People and lanes

There are exactly two students, and lane determines the assignee:

| Lane | GitHub user | Role |
| --- | --- | --- |
| **ML** (Student A · *The Predictor*, Python/scikit-learn, `ml/`) | `qdoan1` | assign every `lane: ml` issue |
| **Biostatistics** (Student B · *The Investigator*, R, `biostat/`) | `uyenhmar19` | assign every `lane: biostat` issue |
| **Joint** (shared artifacts: dictionary, cleaned data, report, deck) | **both** `qdoan1` and `uyenhmar19` | assign both |

Never assign an ML issue to `uyenhmar19` or a biostat issue to `qdoan1`.

## 2. Labels

Create these labels (idempotently — skip any that already exist), with sensible colors:

- Lane: `lane: ml` (blue), `lane: biostat` (green), `lane: joint` (yellow)
- Week: `week: 1`, `week: 2`, `week: 3`, `week: 4`
- Type: `type: task`, `type: milestone`, `type: stretch`
- Status: `status: ready` (green), `status: blocked` (red)
- Topic: `data`, `eda`, `modeling`, `evaluation`, `fairness`, `inference`, `causal`,
  `reporting`, `reproducibility`

## 3. Milestones

Create four GitHub milestones mirroring `docs/MILESTONES.md`, each with a due date one week
apart starting from the next Monday:

1. `Week 1 — Foundations: shared ground truth`
2. `Week 2 — Core methods: build the two engines`
3. `Week 3 — Advanced & rigorous: trust, fairness, causality`
4. `Week 4 — Integrate & communicate: tell one story`

Attach every issue to its week's milestone.

## 4. Issues

Create the issues below **in this exact order** so the numbers line up with the dependency
references (the repo currently has zero issues, so the first issue created will be `#1`).
Keys like `J1` / `ML4` / `BS7` are for your bookkeeping only — do **not** put them in the
titles. After creating each issue, record its real issue number and use those real numbers
in every dependency reference.

Each issue body must follow this template:

    ### Goal
    One or two sentences on what "done" means.

    ### Why it matters
    Tie it to the research question or rubric dimension it serves
    (see docs/RESEARCH_QUESTIONS.md and docs/RUBRIC.md).

    ### Tasks
    - [ ] concrete, checkable steps

    ### Definition of done
    - [ ] artifact committed at <path>
    - [ ] reviewed per CONTRIBUTING.md if it touches a shared artifact

    ### Dependencies
    Blocked by: #<n>, #<n>   (or "none")
    Blocks: #<n>, #<n>       (or "none")

    ### Guardrails
    Pull the relevant warnings from the lane README / docs/RUBRIC.md
    (recall not accuracy at ~8.5% positive; no preprocessing before the split;
    feature importance ≠ causal effect; `No Info` smoking = unknown;
    no tuning on the test set; ORs need CIs and confounding adjustment).

### Week 1 — Foundations (milestone 1, `week: 1`)

| Key | Title | Lane | Blocked by |
| --- | --- | --- | --- |
| J1 | Download and verify the Kaggle diabetes dataset (100k rows, no missing values) | joint | — |
| J2 | Agree the target definition (`diabetes`) and record the ~8.5% class balance | joint | J1 |
| J3 | Co-author the shared data dictionary (`dictionary/data_dictionary.md`) | joint | J1, J2 |
| J4 | Set up both environments and the Mon/Wed/Fri rhythm + living log in README | joint | — |
| J5 | Build the shared cleaning pipeline → `data/diabetes_clean.parquet` (`ml/src/data_pipeline.py`) | ml | J3 |
| ML1 | Reproducible load + preprocessing functions (no copy-paste) | ml | J3 |
| ML2 | Predictor-focused EDA + leakage hunt (`ml/notebooks/01_eda.ipynb`) | ml | ML1, J5 |
| ML3 | Train/test split strategy + naïve baselines (majority class, logistic regression) | ml | ML1 |
| BS1 | Table 1: cohort description, diabetic vs. non-diabetic (`biostat/R/01_table1.R`) | biostat | J3, J5 |
| BS2 | Prevalence overall and by sex, age band, and smoking status | biostat | J3, J5 |
| BS3 | Epidemiology EDA + first DAG sketch of plausible confounders | biostat | J3 |
| M1 | **Milestone 1** — shared dataset + dictionary committed; one EDA figure each at the Friday sync | joint | J3, J5, ML2, ML3, BS1, BS2, BS3 |

### Week 2 — Core methods (milestone 2, `week: 2`)

| Key | Title | Lane | Blocked by |
| --- | --- | --- | --- |
| ML4 | Feature engineering: encode `gender`/`smoking_history`, age bands, BMI categories, scaling — all inside the pipeline | ml | M1 |
| ML5 | Train and compare logistic regression, decision tree, k-NN, random forest with clean k-fold CV (`ml/notebooks/02_models.ipynb`) | ml | ML4 |
| ML6 | Evaluation suite under class imbalance: confusion matrix, precision/recall/F1, ROC-AUC | ml | ML5 |
| ML7 | Establish the clinical baseline the model must beat | ml | ML3 |
| BS4 | Unadjusted logistic associations per candidate risk factor (`biostat/R/02_associations.R`) | biostat | M1 |
| BS5 | DAG-guided confounding adjustment | biostat | BS3, BS4 |
| BS6 | Multiple-testing control (FDR / Bonferroni) across the risk-factor panel | biostat | BS4 |
| BS7 | Adjusted odds-ratio table with 95% confidence intervals | biostat | BS5, BS6 |
| J6 | Wednesday cross-review: reconcile top ML features vs. significant adjusted factors | joint | ML6, BS7 |
| M2 | **Milestone 2** — v1 predictive model with CV scores + adjusted association table, both in the repo | joint | ML6, ML7, BS7, J6 |

### Week 3 — Advanced & rigorous (milestone 3, `week: 3`)

| Key | Title | Lane | Blocked by |
| --- | --- | --- | --- |
| ML8 | `GridSearchCV` tuning + final model selection on the untouched test set (`ml/notebooks/03_tuning_fairness.ipynb`) | ml | M2 |
| ML9 | Model interpretation: tree importances, LR coefficients, permutation importance | ml | ML8 |
| ML10 | Fairness & bias audit across sex, age band, smoking status | ml | ML8 |
| ML11 | Error analysis: confusion matrix and false negatives — who does the model miss? | ml | ML8 |
| ML12 | *(stretch)* k-means clustering to explore natural risk subgroups | ml | ML4 |
| BS8 | Final multivariable logistic model + calibration / Hosmer–Lemeshow (`biostat/R/03_final_model.R`) | biostat | M2 |
| BS9 | Adjusted odds-ratio forest plot | biostat | BS8 |
| BS10 | Effect modification: does the HbA1c–diabetes association differ by age or BMI? | biostat | BS8 |
| BS11 | *(stretch)* Causal estimate for BMI via propensity score / IPW | biostat | BS8 |
| J7 | Joint synthesis: ML feature importance vs. adjusted odds ratios — agree, or explain the gap | joint | ML9, BS9 |
| M3 | **Milestone 3** — tuned model with fairness & interpretation report; final adjusted model with forest plot; joint comparison figure | joint | ML8, ML9, ML10, ML11, BS8, BS9, BS10, J7 |

### Week 4 — Integrate & communicate (milestone 4, `week: 4`)

| Key | Title | Lane | Blocked by |
| --- | --- | --- | --- |
| J8 | Write the joint Quarto report: intro → data → prediction → inference → synthesis → limitations (`report/report.qmd`) | joint | M3 |
| J9 | Design the headline "prediction meets explanation" figure | joint | J7 |
| J10 | Write the honest limitations section (cross-sectional design, provenance, generalizability) | joint | M3 |
| J11 | Build the slide deck and rehearse the 10-minute talk (`report/slides.qmd`) | joint | J8, J9 |
| ML13 | Freeze the model and complete the model card (`ml/model_card.md`) | ml | ML8, ML10, ML11 |
| ML14 | *(stretch)* Streamlit / Shiny interactive risk-score demo | ml | ML13 |
| BS12 | Statistical methods appendix (specification, assumptions, sensitivity checks) | biostat | BS8, BS10 |
| BS13 | Publication-quality tables: Table 1, adjusted associations, forest plot | biostat | BS1, BS7, BS9 |
| J12 | Reproducibility pass + rubric self-check: `main` runs raw CSV → final figures in one command | joint | J8, J10, J11, ML13, BS12, BS13 |
| FINAL | **Final** — published Quarto site, slide deck, clean repo with README, model card, methods appendix | joint | J12 |

### Stretch goals (`type: stretch`, no milestone)

| Key | Title | Lane | Blocked by |
| --- | --- | --- | --- |
| ST1 | Validate on a second dataset (Pima or CDC BRFSS) to test generalization | ml | ML8 |
| ST2 | Compare a `HistGradientBoostingClassifier` against the core models | ml | ML5 |
| ST3 | Handle class imbalance deliberately (class weights / SMOTE) and measure the recall effect | ml | ML5 |
| ST4 | E-value sensitivity analysis for unmeasured confounding | biostat | BS8 |

Label the four milestone-gate issues (M1, M2, M3, FINAL) `type: milestone`, the stretch
issues `type: stretch`, and everything else `type: task`.

## 5. Wire up the dependency graph

For every issue:

1. Fill the `Blocked by:` / `Blocks:` lines in the body with the **real** issue numbers, so
   the graph is readable in both directions. `Blocked by:` is the machine-readable source of
   truth — keep the exact format `Blocked by: #12, #15` on one line.
2. Also register GitHub's native issue dependencies (`blocked by` / `blocks`) if the API is
   available to you; treat it as a mirror of the text, not a replacement.
3. Make M1, M2, M3, and FINAL **parent issues** with their blockers as sub-issues, so each
   milestone gate shows a live progress bar.
4. Write `docs/ISSUE_GRAPH.md` containing a Mermaid `graph LR` of the whole dependency
   graph, with one subgraph per week, nodes colored by lane, and a legend mapping every node
   to its issue number and assignee.

## 6. Lock blocked issues

An issue is **blocked** while *any* of its `Blocked by:` prerequisites is still open, and
**ready** once all of them are closed. Enforce this:

- For each blocked issue: apply `status: blocked`, remove `status: ready`, and **lock** it
  (no lock reason). Post one comment listing exactly which open prerequisites are holding it,
  so a locked issue always explains itself.
- For each ready issue: apply `status: ready`, remove `status: blocked`, and **unlock** it.
- Apply this once now, at creation time — so on day one only J1, J4, ML1-after-J3's chain
  roots, and the other dependency-free issues are unlocked, and everything downstream is
  locked.

Then automate it so it stays true, by committing
`.github/workflows/issue-dependency-lock.yml`:

- Triggers: `issues` (`closed`, `reopened`, `edited`), plus `schedule` (hourly) and
  `workflow_dispatch`.
- Permissions: `issues: write`.
- Logic: fetch all open issues, parse each body's `Blocked by:` line, look up the state of
  every referenced issue, then lock + `status: blocked` if any prerequisite is open, or
  unlock + `status: ready` if none are. When an issue transitions blocked → ready, comment
  `🔓 Unblocked — all prerequisites are closed. @<assignee> this is ready to start.`
- Make it idempotent: no comment, no label churn, and no lock/unlock API call when the state
  is already correct.
- Use `actions/github-script@v7` with `GITHUB_TOKEN`; do not add third-party actions.

## 7. Finish up

- Work on the branch `claude/project-setup-issue-deps-vu6lmn`, commit
  `docs/ISSUE_GRAPH.md` and the workflow with a descriptive message, and push with
  `git push -u origin claude/project-setup-issue-deps-vu6lmn`. Do not open a pull request
  unless asked.
- Add a row to the README living log noting that the issue tracker and dependency graph are
  set up.
- Report back a table of every issue: number, title, lane, assignee, milestone, blocked-by,
  and lock state — plus a short list of the issues that are unlocked and ready to start on
  day one.
