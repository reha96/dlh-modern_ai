# Resources — Tree-Based Models

Ingested 2026-11-30 from the intranet project page (3524). 26 unique
rltoken links resolved in the authenticated Playwright context (the spec
repeats three tokens under multiple labels). Labels matched destinations
(no mismatches to flag). Summaries are own words, no verbatim longer than
one sentence. Status markers: `summary` = page content reviewed; `gist` =
destination verified but page not fetched; `paywall-risk` = free access
unreliable.

## Read or watch

- **What is a decision tree?** (IBM Think)
  https://www.ibm.com/think/topics/decision-trees
  Date: 2026-11-30 · status: gist — concept intro: recursive splits,
  gini/entropy criteria, leaves, overfitting trade-off.

- **Understanding Tree-Based Machine Learning Methods** (Comet blog)
  https://www.comet.com/site/blog/understanding-tree-based-machine-learning-methods/
  Date: 2026-11-30 · status: gist — visual walk through decision trees,
  bagging and boosting mechanics.

- **Distinguish Between Tree-Based Machine Learning Models** (AV)
  https://www.analyticsvidhya.com/blog/2021/04/distinguish-between-tree-based-machine-learning-algorithms/
  Date: 2026-11-30 · status: gist — comparison of single trees, random
  forest and boosted trees by bias/variance behavior.

- **Tree Based Machine Learning Algorithms** (GeeksforGeeks — listed twice
  in the spec)
  https://www.geeksforgeeks.org/machine-learning/tree-based-machine-learning-algorithms/
  Date: 2026-11-30 · status: gist — survey of the tree family with sklearn
  snippets.

- **Decision Tree in Machine Learning** (GeeksforGeeks)
  https://www.geeksforgeeks.org/machine-learning/decision-tree-introduction-example/
  Date: 2026-11-30 · status: gist — worked toy example of building a tree
  by hand; intuition for Tasks 0–4.

- **Post pruning decision trees with cost complexity pruning** (sklearn
  example — in both Read-or-watch and References)
  https://scikit-learn.org/stable/auto_examples/tree/plot_cost_complexity_pruning.html
  Date: 2026-11-30 · status: summary — the exact `ccp_alpha` workflow
  behind Tasks 6–8: pruning path, alpha sweep, accuracy-vs-alpha curve.

- **Introduction to Random Forest** (DataHacker)
  https://datahacker.rs/012-machine-learning-introduction-to-random-forest/
  Date: 2026-11-30 · status: gist — bagging + random subspace intuition
  and a from-scratch demo.

- **Random Forest explained — a visual guide** (Towards Data Science)
  https://towardsdatascience.com/random-forest-explained-a-visual-guide-with-code-examples-9f736a6e1b3c/
  Date: 2026-11-30 · status: paywall-risk — illustrated explanation of
  ensembles, voting and out-of-bag estimates.

- **Random Forest Classifier – Sklearn Python Example** (AnalyticsSteps)
  https://www.analyticssteps.com/blogs/how-use-random-forest-classifier-machine-learning
  Date: 2026-11-30 · status: gist — end-to-end `RandomForestClassifier`
  usage example (Task 9).

- **Feature Importance with Random Forests** (GeeksforGeeks)
  https://www.geeksforgeeks.org/machine-learning/feature-importance-with-random-forests/
  Date: 2026-11-30 · status: gist — impurity-based importance and its
  pitfalls (Task 10).

- **Boosted Decision Trees** (in2p3 conference PDF)
  https://indico.in2p3.fr/event/36152/contributions/154431/attachments/95562/146419/BDTs_EASY_ML.pdf
  Date: 2026-11-30 · status: gist — lecture slides on gradient boosting
  for trees.

- **Bagging, Boosting and Stacking: Ensemble Learning** (AV)
  https://www.analyticsvidhya.com/blog/2023/01/ensemble-learning-methods-bagging-boosting-and-stacking/
  Date: 2026-11-30 · status: gist — the three ensemble strategies side by
  side.

- **What is boosting?** (IBM Think)
  https://www.ibm.com/think/topics/boosting
  Date: 2026-11-30 · status: gist — sequential error-correcting ensembles,
  AdaBoost/gradient boosting framing (Task 11).

- **Tree & Boosting Methods in Machine learning** (Medium)
  https://medium.com/@soumallya160/tree-boosting-methods-in-machine-learning-89db872db509
  Date: 2026-11-30 · status: paywall-risk — boosting variants (AdaBoost,
  GBT, XGBoost) overview.

- **XGBoost vs LightGBM: How Are They Different** (GeeksforGeeks)
  https://www.geeksforgeeks.org/machine-learning/lightgbm-vs-xgboost-which-algorithm-is-better/
  Date: 2026-11-30 · status: gist — growth policy and speed/memory
  trade-offs between the two gradient-boosting libraries (Task 11).

- **Tree-based Methods** (Hastie MOOC slides)
  https://hastie.su.domains/MOOC-Slides/trees.pdf
  Date: 2026-11-30 · status: gist — lecture slides: CART, pruning theory,
  bagging/random forests/boosting from the ESL authors.

## References

- **DecisionTreeClassifier** — https://scikit-learn.org/stable/modules/generated/sklearn.tree.DecisionTreeClassifier.html
  Date: 2026-11-30 · status: summary — Tasks 0–8's estimator.
- **fit / predict / cost_complexity_pruning_path** (same page anchors) —
  Date: 2026-11-30 · status: summary — the three APIs the tasks call
  (Tasks 1, 3, 6).
- **classification_report** — https://scikit-learn.org/stable/modules/generated/sklearn.metrics.classification_report.html
  Date: 2026-11-30 · status: summary — Task 4's evaluation output.
- **GridSearchCV** — https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.GridSearchCV.html
  Date: 2026-11-30 · status: summary — hyperparameter search used with
  pruning/boosting.
- **RandomForestClassifier** — https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.RandomForestClassifier.html
  Date: 2026-11-30 · status: summary — Tasks 9–10's ensemble.
- **sklearn.ensemble** — https://scikit-learn.org/stable/api/sklearn.ensemble.html
  Date: 2026-11-30 · status: summary — module overview (bagging/forest/boosting).
- **xgboost.XGBClassifier** — https://xgboost.readthedocs.io/en/latest/python/python_api.html#xgboost.XGBClassifier
  Date: 2026-11-30 · status: summary — Task 11's first boosting library.
- **lightgbm.LGBMClassifier** — https://lightgbm.readthedocs.io/en/latest/pythonapi/lightgbm.LGBMClassifier.html
  Date: 2026-11-30 · status: summary — Task 11's second boosting library.

## Potential New Sources

- **Decision Trees & Random Forests** (AI Engineering from Scratch, Phase 2)
  https://aiengineeringfromscratch.com/learn/ml-fundamentals/decision-trees
  Date: 2026-12-11 · status: summary — builds decision tree splits (Gini /
  entropy) and bagged random forests from scratch in runnable Python
  (Tasks 0–4, 9–10).

- **Ensemble Methods: Boosting, Bagging, Stacking** (AI Engineering from Scratch, Phase 2)
  https://aiengineeringfromscratch.com/learn/ml-fundamentals/ensemble-methods
  Date: 2026-12-11 · status: summary — contrasts bagging, boosting (AdaBoost /
  gradient boosting), and stacking with runnable Python code (Task 11).

- **Hands-On Machine Learning with Scikit-Learn, Keras, and TensorFlow (2nd Ed., 2019) — Aurélien Géron: Ch. 6 & Ch. 7**
  https://github.com/ageron/handson-ml2
  Date: 2026-12-15 · status: summary — Chapter 6 (*Decision Trees*,
  pp. 175–188) covers CART, `Gini Impurity or Entropy?`, `Regularization
  Hyperparameters` (pruning controls), and regression trees (Tasks 0–8).
  Chapter 7 (*Ensemble Learning and Random Forests*, pp. 189–212) covers
  `Bagging and Pasting`, `Out-of-Bag Evaluation`, `Random Forests`,
  `Extra-Trees`, `Feature Importance`, `Boosting` (`AdaBoost` & `Gradient
  Boosting`), and `Stacking` (Tasks 9–11).

## NotebookLM mirror

- **DS-PT 3524 Tree-Based Models**
  https://notebook.google.com/notebook/74e1df11-baf6-4e7e-9d56-7721b013d14b
  (ID `74e1df11-baf6-4e7e-9d56-7721b013d14b`) ↔ intranet project **3524**.
  Notebook pre-existed (2026-10-15, 30 sources). Verified 2026-11-30 and
  topped up with the 2 missing links — TDS "Random Forest explained" and
  Medium "Tree & Boosting Methods" — 32 sources.
