# Choosing evaluation metrics (classic ML)

`Status: draft` · **Source:** Ironhack Week 1, Day 3 — Scikit-learn & Deep Learning (2 Dec 2026) · **Last updated:** 2026-12-08

## Problem it solves
"Is the model good?" depends on what a mistake costs the client. Pick the metric with the client *before* training, and report it in business terms.

## Classification
```
Is the dataset balanced (roughly 50/50)?
├─ YES → Accuracy
└─ NO → What's worse?
    ├─ Missing true cases (false negatives) → Recall
    ├─ False alarms (false positives)       → Precision
    └─ Both matter equally                  → F1 score
```
Add **AUC-ROC** when you need to tune the decision threshold.

## Regression
```
Do you have outliers?
├─ NO  → RMSE (standard)
└─ YES → Are they errors/noise?  → MAE
         Are they real & important? → RMSE
Explaining to executives? → add R² ("the model explains X% of the variation")
```
MAE = average absolute error (robust to outliers). RMSE punishes big errors more. MAPE = percentage error, easy for clients.

## Worked examples
| Use case | Primary | Secondary | Why |
|---|---|---|---|
| Email spam filter | Precision | Recall | Never block important email |
| Disease screening | Recall | Precision | Never miss a sick person |
| Loan default | F1 | AUC-ROC | Both errors are costly |
| House prices | RMSE | MAPE | Standard + client-friendly % |
| Sales forecasting | MAE | R² | Robust to odd days + exec summary |

## Red flags
- 99% accuracy on imbalanced data → probably useless (predicts the majority class)
- R² = 1.0 → likely overfitting / leakage
- High precision, low recall → missing many cases
- RMSE ≫ MAE → significant outliers

**Always report more than one metric.**

## Code
- Lab W1D3 — KNN on breast cancer + Telco churn: [`breast_cancer_knn.ipynb`](https://github.com/sajesh-s/lab-sklearn-model-training/blob/main/breast_cancer_knn.ipynb), [`churn_prediction.ipynb`](https://github.com/sajesh-s/lab-sklearn-model-training/blob/main/churn_prediction.ipynb)

## Gotchas
- **Check which class is "positive".** In sklearn's breast cancer data 0 = malignant, so default precision/recall measure *benign*. Use `pos_label`.
- **Don't tune on the test set** (e.g. picking K for KNN) — use cross-validation on the training set.
- Churn data is imbalanced — accuracy alone misleads; report recall for churners.

## Related
- [Classic ML model selection](classic-ml-model-selection.md)
