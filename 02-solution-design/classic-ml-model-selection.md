# Classic ML model selection (scikit-learn)

`Status: draft` · **Source:** Ironhack Week 1, Day 3 (2 Dec 2026) — Scikit-learn & Deep Learning slides + scikit-learn algorithm cheat-sheet · **Last updated:** 2026-12-08

Interactive original: <https://scikit-learn.org/stable/machine_learning_map.html>

## Problem it solves
Picking a sensible first model for a prediction/classification problem on tabular or text data, instead of jumping to an LLM.

## Why non-generative AI still matters
It won't be the money-maker, but it's often the right answer: generative AI is **expensive, hard to maintain and unpredictable**; classic ML is cheaper and easier to control. It can also feed or guard a GenAI system.

Typical use cases: fraud detection · customer churn · loan approval · sales, energy and demand forecasting · customer segmentation · market basket analysis · quality inspection · medical/satellite image analysis.

**Consultant vs data scientist:** you don't need to know every model by heart. A data scientist is the food scientist who invents techniques; the AI consultant is the chef who knows which proven recipe fits the situation.

## When to use it / when NOT to use it
- ✅ Structured business data, a clear target to predict (churn, ticket category, demand)
- ❌ Open-ended text generation, summarising, conversation → use an LLM ([LLM architectures](llm-architectures.md))

## The two questions that decide everything
1. **Do you have a label?** Yes → supervised. No → unsupervised.
2. **Are you predicting a category or a quantity?** Category → classification/clustering. Quantity → regression/dimensionality reduction.

## Model families and the preprocessing they need
| Family | How it learns | Preprocessing |
|---|---|---|
| 📐 Distance/maths-based (KNN, SVM, KMeans) | Close points are similar | **Must** scale everything to the same range |
| 📈 Linear (linear/logistic regression, Lasso, Ridge) | `f(x) = ax + b` | Scale; handle correlated features (multicollinearity); dummies |
| 🌳 Tree-based (Random Forest, Gradient Boosting) | Splits data into "cuts" | Minimal — robust to scale and raw data |
| 🔧 Specialty (Naive Bayes, etc.) | Varies | Depends on the model |

All models learn some `f(x)`; they just learn it in different ways.

## Step 0 – Enough data?
Fewer than 50 samples → get more data first.

## Step 1 – Which family? (the 2×2)
| | Output is a category | Output is a number / not a category |
|---|---|---|
| **Supervised** (labelled data) | Classification | Regression |
| **Unsupervised** (no labels) | Clustering | Dimensionality reduction |

Decision order on the chart: predicting a category? → labelled data? → predicting a quantity? → just looking? → predicting structure (→ "tough luck").

## Classification (category + labelled data)
- **< 100K samples:** start with **Linear SVC**
  - Not working → **text data?**
    - Yes → **Naive Bayes**
    - No → **KNeighbors Classifier** → not working → **SVC / ensemble classifiers** (Random Forest, Gradient Boosting)
- **≥ 100K samples:** **SGD Classifier** → not working → **kernel approximation**

## Clustering (category, no labels)
- **Number of categories known:**
  - < 10K samples → **KMeans** → not working → **Spectral Clustering / GMM**
  - ≥ 10K samples → **MiniBatch KMeans**
- **Number of categories unknown:**
  - < 10K samples → **MeanShift / VBGMM**
  - ≥ 10K samples → tough luck

## Regression (predicting a quantity)
- **≥ 100K samples:** **SGD Regressor**
- **< 100K samples:**
  - Few features should be important? Yes → **Lasso / ElasticNet**
  - No → **Ridge Regression / SVR (linear kernel)** → not working → **SVR (rbf kernel) / ensemble regressors**

## Dimensionality reduction (just looking)
- Start with **Randomized PCA**
- Not working:
  - < 10K samples → **Isomap / Spectral Embedding** → not working → **LLE**
  - ≥ 10K samples → **kernel approximation**

## Gotchas
- Tree-based ensembles (Random Forest, Gradient Boosting) need little preprocessing (no scaling, few dummies) — a good first baseline on messy tabular business data.
- Linear models, SVMs, KNN and neural networks usually need scaling/normalising and dummy variables.
- Pattern: start simple, move right on the chart only if "not working".

## When the data isn't a table: deep learning
Images, text, audio ("what's in this picture?", "is this review positive?", "what song is this?") need neural networks.
- **Hugging Face** → use or adapt existing models (the consultant's default). **TensorFlow/PyTorch** → build from scratch (research/engineering).
- Vocabulary: **epoch** = one pass through all the data; **batch** = a small group of examples processed together; **learning rate** = step size (too small = slow, too big = overshoots).
- You'll rarely use the maths directly, but understanding it is what makes projects succeed.

## How to judge the model
→ [Evaluation metrics](evaluation-metrics.md)

## Code
- Lab W1D3 — KNN classifier (breast cancer, guided) and churn prediction (unguided): [`lab-sklearn-model-training`](https://github.com/sajesh-s/lab-sklearn-model-training) · [`breast_cancer_knn.ipynb`](https://github.com/sajesh-s/lab-sklearn-model-training/blob/main/breast_cancer_knn.ipynb) · [`churn_prediction.ipynb`](https://github.com/sajesh-s/lab-sklearn-model-training/blob/main/churn_prediction.ipynb)
