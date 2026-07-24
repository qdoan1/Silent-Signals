# Model Card — Silent Signals Diabetes Risk Model

_Fill this in when the model is frozen in Week 4. Template below._

## Model details
- **Model type:** _(e.g. random forest / logistic regression)_
- **Version / date:** _TBD_
- **Owner:** Student A (ML lane)
- **Training data:** Diabetes Prediction Dataset (Kaggle), 100,000 rows, ~8.5% positive.

## Intended use
- **Intended:** educational demonstration of predictive risk modeling and how it compares
  to inferential analysis.
- **Out of scope:** clinical decision-making. This is a cross-sectional teaching dataset,
  not a validated clinical tool.

## Metrics (on the untouched test set)
| Metric | Value |
| --- | --- |
| Accuracy | _TBD_ |
| Precision | _TBD_ |
| Recall | _TBD_ |
| F1 | _TBD_ |
| ROC-AUC | _TBD_ |

> Report **recall** prominently — accuracy is misleading at ~8.5% positive.

## Subgroup performance (fairness audit)
| Subgroup | Accuracy | Precision | Recall |
| --- | --- | --- | --- |
| Sex: Female / Male | _TBD_ | _TBD_ | _TBD_ |
| Age band | _TBD_ | _TBD_ | _TBD_ |
| Smoking status | _TBD_ | _TBD_ | _TBD_ |

## Interpretation
- Top features by permutation importance: _TBD_
- Comparison to the biostat lane's adjusted odds ratios: _TBD_

## Caveats & limitations
- Cross-sectional data; associations are not causal.
- Dataset provenance limits real-world generalizability.
- Feature importance is not a causal effect.
