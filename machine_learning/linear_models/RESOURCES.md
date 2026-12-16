# Resources — Linear Models

Ingested 2026-11-30 from the intranet project page (3548). All 31
rltoken links resolved in the authenticated Playwright context (one retry
needed for the IBM logistic-regression link). Label→destination notes:
"Machine Learning and Linear Models" lands on the Dataiku blog index, not
an article; "Logistic function" points to a sklearn calibration-curve
example rather than a logistic-function reference — both flagged below.
Summaries are own words, no verbatim longer than one sentence. Status
markers: `summary` = page content reviewed; `gist` = destination verified
but page not fetched; `paywall-risk` = free access unreliable.

## Read or watch

- **Linear Classification and Regression** (mlcourse.ai topic 4)
  https://mlcourse.ai/book/topic04/topic4_linear_models_part2_logit_likelihood_learning.html
  Date: 2026-11-30 · status: gist
  Course chapter on the linear family: OLS/regularized regression plus
  logistic regression derived from likelihood — the theory behind Tasks 0–5.

- **How to choose different types of linear classifiers** (Educative)
  https://www.educative.io/answers/how-to-choose-different-types-of-linear-classifiers
  Date: 2026-11-30 · status: gist
  Selection guide across logistic regression, SVM and perceptron-style
  classifiers by data size, separability and interpretability needs.

- **Linear Machine Learning Algorithms: An Overview** (KDnuggets)
  https://www.kdnuggets.com/2022/07/linear-machine-learning-algorithms-overview.html
  Date: 2026-11-30 · status: gist
  Survey of linear regression, ridge/lasso, logistic regression and SVMs
  with strengths/weaknesses — the project's map in article form.

- **Machine Learning and Linear Models** (Dataiku blog)
  https://www.dataiku.com/blog
  Date: 2026-11-30 · status: gist (label mismatch: resolves to the blog
  index, not a specific article)
  Intended as a Dataiku piece on linear models in ML workflows; the
  resolved destination is the generic blog landing page.

- **Linear Regression in Machine Learning** (Analytics Vidhya)
  https://www.analyticsvidhya.com/blog/2021/10/everything-you-need-to-know-about-linear-regression/
  Date: 2026-11-30 · status: gist
  Linear regression from assumptions through fitting, evaluation and
  pitfalls (multicollinearity, heteroscedasticity) with Python examples.

- **A Comprehensive Overview of Regression Evaluation Metrics** (NVIDIA dev blog)
  https://developer.nvidia.com/blog/a-comprehensive-overview-of-regression-evaluation-metrics/
  Date: 2026-11-30 · status: gist
  MSE/RMSE/MAE/R² (and relatives) with guidance on when each metric
  misleads — grounds Task 1's metric set.

- **Evaluation Metrics in Regression** (Medium)
  https://medium.com/@venugopal.adep/evaluation-metrics-in-regression-b6f3949ea448
  Date: 2026-11-30 · status: paywall-risk
  Compact regression-metric refresher with formulas and interpretation.

- **Ridge Regression** (GeoStatsGuy ML demos book)
  https://geostatsguy.github.io/MachineLearningDemos_Book/MachineLearning_ridge_regression.html
  Date: 2026-11-30 · status: gist
  Interactive-style demo of L2 regularization: shrinking coefficients,
  picking alpha via cross-validation, and the bias-variance trade-off.

- **LASSO Regression** (GeoStatsGuy ML demos book)
  https://geostatsguy.github.io/MachineLearningDemos_Book/MachineLearning_LASSO_regression.html
  Date: 2026-11-30 · status: gist
  Companion demo for L1 regularization — sparse solutions and automatic
  feature selection via coefficient zeroing.

- **An introduction to explainable AI with Shapley values** (SHAP docs)
  https://shap.readthedocs.io/en/latest/example_notebooks/overviews/An%20introduction%20to%20explainable%20AI%20with%20Shapley%20values.html
  Date: 2026-11-30 · status: gist
  SHAP's own overview: game-theoretic attribution, expected-value baseline,
  and how per-feature contributions sum to the prediction.

- **Practical guide to SHAP analysis** (PMC article)
  https://pmc.ncbi.nlm.nih.gov/articles/PMC11513550/
  Date: 2026-11-30 · status: gist
  Applied SHAP workflow paper: choosing explainers, reading
  beeswarm/bar/dependence plots, and reporting practice.

- **What is logistic regression?** (IBM Think)
  https://www.ibm.com/think/topics/logistic-regression
  Date: 2026-11-30 · status: gist
  Conceptual intro: sigmoid link, decision boundary at 0.5, use cases in
  classification, and logistic vs. linear regression.

- **Regression for Classification** (MLU-Explain)
  https://mlu-explain.github.io/logistic-regression/
  Date: 2026-11-30 · status: gist
  Visual derivation of logistic regression — linear score through the
  sigmoid, log-loss, and the resulting decision boundary.

- **Plot Decision Boundary in Logistic Regression** (SciPython blog)
  https://scipython.com/blog/plotting-the-decision-boundary-of-a-logistic-regression-model/
  Date: 2026-11-30 · status: gist
  Recipe for drawing the 0.5-probability contour of a fitted logistic
  model over a 2-D feature grid.

- **What are support vector machines (SVMs)?** (IBM Think)
  https://www.ibm.com/think/topics/support-vector-machine
  Date: 2026-11-30 · status: gist
  SVM concepts: maximum-margin hyperplane, support vectors, kernels and
  soft margins.

- **Support Vector Machine (SVM) — complete guide** (AV)
  https://www.analyticsvidhya.com/blog/2021/10/support-vector-machinessvm-a-complete-guide-for-beginners/
  Date: 2026-11-30 · status: gist
  Beginner SVM walkthrough with sklearn `SVC` code, kernel choice and
  parameter tuning.

## References

- **sklearn Linear Models** — https://scikit-learn.org/stable/modules/linear_model.html
  Date: 2026-11-30 · status: summary — module guide covering OLS, Ridge, Lasso, logistic regression.
- **LinearRegression** — https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LinearRegression.html
  Date: 2026-11-30 · status: summary — Task 0's estimator.
- **Regression metrics** — https://scikit-learn.org/stable/api/sklearn.metrics.html#regression-metrics
  Date: 2026-11-30 · status: summary — `mean_squared_error`, `mean_absolute_error`, `r2_score` for Task 1.
- **Ridge** — https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.Ridge.html
  Date: 2026-11-30 · status: summary — Task 2's L2 estimator (`alpha` semantics).
- **Lasso** — https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.Lasso.html
  Date: 2026-11-30 · status: summary — Task 3's L1 estimator.
- **shap** — https://github.com/shap/shap
  Date: 2026-11-30 · status: summary — library home for Task 4.
- **shap.Explainer** — https://shap.readthedocs.io/en/latest/generated/shap.Explainer.html
  Date: 2026-11-30 · status: summary — auto-explainer API used in Task 4.
- **beeswarm plot** — https://shap.readthedocs.io/en/latest/example_notebooks/api_examples/plots/beeswarm.html
  Date: 2026-11-30 · status: summary — `shap.summary_plot` output reading.
- **bar plot** — https://shap.readthedocs.io/en/latest/example_notebooks/api_examples/plots/bar.html
  Date: 2026-11-30 · status: summary — global feature-importance bar chart.
- **LogisticRegression** — https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LogisticRegression.html
  Date: 2026-11-30 · status: summary — Task 5's classifier (`C`, solvers, multi_class).
- **Logistic function** — https://scikit-learn.org/stable/auto_examples/calibration/plot_calibration_curve.html
  Date: 2026-11-30 · status: gist (label mismatch: calibration-curve
  example, not a logistic-function reference) — useful anyway for reading
  predicted probabilities.
- **1.4. Support Vector Machines** — https://scikit-learn.org/stable/modules/svm.html#svm-classification
  Date: 2026-11-30 · status: summary — sklearn SVM user guide for Task 6.
- **SVC** — https://scikit-learn.org/stable/modules/generated/sklearn.svm.SVC.html
  Date: 2026-11-30 · status: summary — Task 6's estimator, kernel parameter.
- **Plot classification boundaries with different SVM kernels** — https://scikit-learn.org/stable/auto_examples/svm/plot_svm_kernels.html
  Date: 2026-11-30 · status: summary — kernel comparison gallery example.
- **Plot different SVM classifiers in the iris dataset** — https://scikit-learn.org/stable/auto_examples/svm/plot_iris_svc.html
  Date: 2026-11-30 · status: summary — decision-region plotting reference.

## Potential New Sources

- **Performance Metrics for ML and DL models — Oddly Satisfying Deep Learning from Scratch (1.2)**
  https://pythonandml.github.io/dlbook/content/preliminaries/performance_metrics.html
  Date: 2026-12-11 · status: summary — comprehensive Python-backed guide to
  regression metrics (MSE, RMSE, MAE, R²) and classification metrics
  (confusion matrix, precision, recall, F1, ROC-AUC), aligning with Tasks 1
  and 5.

- **Linear Regression from Scratch** (AI Engineering from Scratch, Phase 2)
  https://aiengineeringfromscratch.com/learn/ml-fundamentals/linear-regression
  Date: 2026-12-11 · status: summary — derives OLS, gradient descent, and
  regularized linear regression from scratch in runnable Python (Tasks 0–3).

- **Logistic Regression & Classification** (AI Engineering from Scratch, Phase 2)
  https://aiengineeringfromscratch.com/learn/ml-fundamentals/logistic-regression
  Date: 2026-12-11 · status: summary — sigmoid probability modeling, log-loss,
  and decision boundaries from scratch in Python (Task 5).

- **Support Vector Machines** (AI Engineering from Scratch, Phase 2)
  https://aiengineeringfromscratch.com/learn/ml-fundamentals/support-vector-machines
  Date: 2026-12-11 · status: summary — maximum-margin hyperplanes, hinge
  loss, and kernel trick explained with runnable Python code (Task 6).

- **Hands-On Machine Learning with Scikit-Learn, Keras, and TensorFlow (2nd Ed., 2019) — Aurélien Géron: Ch. 3, Ch. 4 & Ch. 5**
  https://github.com/ageron/handson-ml2
  Date: 2026-12-15 · status: summary — Chapter 3 covers classification
  `Performance Measures` (Confusion Matrix, Precision/Recall, ROC, pp. 88–100);
  Chapter 4 (*Training Models*, pp. 111–152) covers `Linear Regression`,
  `Regularized Linear Models` (`Ridge`, `Lasso`, `Elastic Net`, pp. 134–141),
  and `Logistic Regression` / `Softmax Regression` (pp. 142–151); Chapter 5
  (*Support Vector Machines*, pp. 153–174; Appendix C pp. 761–764) covers
  linear, soft-margin, and kernelized SVMs (Tasks 0–6).

## NotebookLM mirror

- **DS-PT 3548 Linear Models**
  https://notebook.google.com/notebook/96bbb8b7-ddd1-4a8f-9721-8a28a34557ba
  (ID `96bbb8b7-ddd1-4a8f-9721-8a28a34557ba`) ↔ intranet project **3548**.
  Notebook pre-existed (2026-10-15, 33 sources ≈ 31 links above + project
  spec upload + Feynman extra); verified 2026-11-30, no top-up needed.
