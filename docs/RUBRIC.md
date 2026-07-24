# Evaluation Rubric

| Dimension | What "excellent" looks like | Weight |
| --- | --- | --- |
| **Reproducibility** | Anyone can rerun from raw data to final figures with one command. | 15% |
| **Methodological rigor** | No leakage; class imbalance handled honestly; assumptions checked and stated. | 25% |
| **Depth per track** | ML: solid evaluation + fairness + interpretation. Biostat: confounding + adjusted inference done right. | 25% |
| **Integration** | The two lenses genuinely inform each other in the final synthesis. | 20% |
| **Communication** | Clear report, honest limitations, compelling headline figure & talk. | 15% |

## Self-check before submission

- [ ] `main` runs end-to-end from raw CSV to final figures.
- [ ] Recall (not just accuracy) is reported and discussed given the ~8.5% positive rate.
- [ ] All preprocessing happens *inside* cross-validation / after the train-test split.
- [ ] Feature importance is never described as a causal effect without adjustment.
- [ ] The "No Info" smoking category is treated as *unknown*, not a value.
- [ ] Odds ratios are reported with 95% CIs and confounding adjustment is documented.
- [ ] Limitations section is honest about the cross-sectional design and generalizability.
