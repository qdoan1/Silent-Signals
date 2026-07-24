# Deliverables

What exists at the end of the four weeks.

| Deliverable | Owner | Format |
| --- | --- | --- |
| **Shared data dictionary** | 🟨 Joint | Markdown / CSV |
| **Cleaned analysis dataset** + pipeline | 🟨 Joint | Parquet + code |
| **Predictive model** + model card | 🟦 Student A | Notebook + PDF |
| **Fairness & interpretability report** | 🟦 Student A | Notebook + figures |
| **Adjusted association tables** (OR + CI) | 🟩 Student B | R + tables |
| **Odds-ratio forest plot** + model diagnostics | 🟩 Student B | R + figures |
| **Joint written report** | 🟨 Joint | Quarto site |
| **Presentation deck** (10 min) | 🟨 Joint | Slides |
| **Stretch: interactive risk demo** | 🟦 Student A | Streamlit / Shiny |

## Where each lives in the repo

- Data dictionary → `dictionary/data_dictionary.md`
- Cleaned dataset + pipeline → `data/diabetes_clean.parquet`, `ml/src/data_pipeline.py`
- Predictive model + model card → `ml/` (notebook) + `ml/model_card.md`
- Fairness & interpretability report → `ml/` notebook + `figures/`
- Adjusted association tables & forest plot → `biostat/` + `figures/`
- Joint report → `report/report.qmd` (rendered site)
- Slide deck → `report/` (Quarto reveal.js or slides)
