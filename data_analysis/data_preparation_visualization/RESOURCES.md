# Resources — Data Preparation and Visualization

Ingested 2026-11-30 from the intranet project page (3556). 21 unique
rltoken links resolved in the authenticated Playwright context (the
DataCamp preprocessing guide is linked twice under two labels); labels
matched destinations (no mismatches to flag). Summaries are own words, no
verbatim longer than one sentence. Status markers: `summary` = page
content reviewed; `gist` = destination verified but page not fetched;
`paywall-risk` = free access unreliable.

## Read or watch

- **Exploratory Data Analysis** (CMU stats book, ch. 4)
  https://www.stat.cmu.edu/~hseltman/309/Book/chapter4.pdf
  Date: 2026-11-30 · status: gist
  Course-book chapter on EDA practice: numeric summaries, tables, and the
  standard plot families (histogram, box, scatter, QQ) as the way to find
  data errors and shape hypotheses before modeling.

- **A beginner's Guide to exploratory data analysis (EDA)** (Medium)
  https://medium.com/@pp1222001/a-beginners-guide-to-exploratory-data-analysis-eda-8ac6fce9f598
  Date: 2026-11-30 · status: paywall-risk
  Beginner walkthrough of the EDA loop on a small dataset: `info()`,
  `describe()`, missing-value checks, univariate plots, then bivariate
  relationships.

- **What is data preprocessing? Key steps and techniques** (TechTarget)
  https://www.techtarget.com/news/What-is-data-preprocessing-Key-steps-and-techniques/842637/
  Date: 2026-11-30 · status: gist
  News-style overview of the preprocessing pipeline: cleaning, integration,
  reduction, transformation — and why raw data must be reshaped before ML.

- **A Comprehensive Guide to Data Preprocessing** / **Data Preprocessing: A
  Complete Guide with Python Examples** (DataCamp — one link, two labels)
  https://www.datacamp.com/blog/data-preprocessing
  Date: 2026-11-30 · status: gist
  The canonical checklist behind Tasks 2–5 and 14–17: missing values,
  duplicates, type conversion, outliers, feature engineering, encoding and
  scaling, with pandas/sklearn code sketches.

- **ML | Data Preprocessing in Python** (GeeksforGeeks)
  https://www.geeksforgeeks.org/data-analysis/data-preprocessing-machine-learning-python/
  Date: 2026-11-30 · status: gist
  Code-first preprocessing tour (sklearn `SimpleImputer`, `LabelEncoder`,
  `StandardScaler`, `train_test_split`) mirroring the project's task
  sequence.

- **Introduction to Exploratory Data Analysis (EDA)** (Analytics Vidhya)
  https://www.analyticsvidhya.com/blog/2021/02/introduction-to-exploratory-data-analysis-eda/
  Date: 2026-11-30 · status: gist
  EDA stages and treatment of missing/outlier values; case-study style on a
  tabular dataset.

- **Univariate Data Visualizations With Illustrations in Python** (AV)
  https://www.analyticsvidhya.com/blog/2020/07/univariate-analysis-visualization-with-illustrations-in-python/
  Date: 2026-11-30 · status: gist
  Plot catalog for single features — bar/pie for categoricals, histogram/
  KDE/box for numerics — the vocabulary of Tasks 6–8.

- **Data Visualization with Python** (GeeksforGeeks)
  https://www.geeksforgeeks.org/data-visualization/python-data-visualization-tutorial/
  Date: 2026-11-30 · status: gist
  Matplotlib + seaborn tutorial index: figure/axes setup, plot types, and
  customization, used across the project's plotting tasks.

- **Basics of Data Visualisation in Python Using Matplotlib** (The Python Coding Book)
  https://thepythoncodingbook.com/basics-of-data-visualisation-in-python-using-matplotlib/
  Date: 2026-11-30 · status: gist
  Ground-up matplotlib mechanics: figure vs axes, `plot`/`scatter`/`bar`,
  labels/legends, and why the object-oriented API beats pyplot shortcuts.

- **Types of inferential tests** (Medium)
  https://medium.com/@syuangruwu1992/types-of-inferential-tests-t-test-anova-chi-squared-test-correlation-and-regression-8b37820b8c6f
  Date: 2026-11-30 · status: paywall-risk
  Decision map over t-test/ANOVA/chi-square/regression by data type and
  question — grounds Tasks 12–13's test selection.

- **5 Statistical Tests Every Data Scientist Should Know** (AV)
  https://www.analyticsvidhya.com/blog/2024/07/statistical-tests-every-data-scientist-should-know/
  Date: 2026-11-30 · status: gist
  Practical refresher on z/t/chi-square/ANOVA/F tests with assumptions and
  when each applies.

- **P-Value, T-test, Chi-Square test, ANOVA — When to use Which Strategy?** (Medium)
  https://medium.datadriveninvestor.com/p-value-t-test-chi-square-test-anova-when-to-use-which-strategy-32907734aa0e
  Date: 2026-11-30 · status: paywall-risk
  Strategy chooser for hypothesis tests with p-value interpretation cautions.

## References

- **Pandas** — https://pandas.pydata.org/docs/index.html
  Date: 2026-11-30 · status: summary — docs home for the project's core library.
- **Pandas: DataFrame** — https://pandas.pydata.org/docs/reference/frame.html
  Date: 2026-11-30 · status: summary — API for `describe`, `isna`, `duplicated`, `dropna`, `groupby` (Tasks 0–11).
- **Pandas: General functions** — https://pandas.pydata.org/docs/reference/general_functions.html
  Date: 2026-11-30 · status: summary — `to_numeric`, `get_dummies`, concat helpers (Tasks 2, 15).
- **Matplotlib** — https://matplotlib.org/stable/
  Date: 2026-11-30 · status: summary — plotting library behind every figure task.
- **matplotlib.pyplot** — https://matplotlib.org/stable/api/pyplot_summary.html
  Date: 2026-11-30 · status: summary — `subplot`, `hist`, `boxplot`, `tight_layout` calls used in Tasks 6–11.
- **seaborn** — https://seaborn.pydata.org/
  Date: 2026-11-30 · status: summary — `heatmap`, `barplot`, KDE overlays (Tasks 8–11).
- **Statistical functions (scipy.stats)** — https://docs.scipy.org/doc/scipy/reference/stats.html
  Date: 2026-11-30 · status: summary — `chi2_contingency`, `ttest_ind` for Tasks 12–13.
- **sklearn.preprocessing** — https://scikit-learn.org/stable/api/sklearn.preprocessing.html
  Date: 2026-11-30 · status: summary — `LabelEncoder`, `OrdinalEncoder`, `StandardScaler` (Tasks 16).
- **sklearn.model_selection** — https://scikit-learn.org/stable/api/sklearn.model_selection.html
  Date: 2026-11-30 · status: summary — `train_test_split` with stratify (Task 17).

## Potential New Sources

- **Data Preprocessing — Oddly Satisfying Deep Learning from Scratch (1.1)**
  https://pythonandml.github.io/dlbook/content/preliminaries/data_preprocessing.html
  Date: 2026-12-11 · status: summary — hands-on Python walkthrough of feature
  scaling (min-max, standardization) and categorical encoding (label/one-hot)
  with worked code, aligning with Tasks 14–16.

- **Feature Engineering & Selection** (AI Engineering from Scratch, Phase 2)
  https://aiengineeringfromscratch.com/learn/ml-fundamentals/feature-engineering
  Date: 2026-12-11 · status: summary — hands-on Python lesson on crafting,
  transforming, and selecting tabular features prior to modeling (Tasks
  14–16 companion).

- **Hands-On Machine Learning with Scikit-Learn, Keras, and TensorFlow (2nd Ed., 2019) — Aurélien Géron: Ch. 2**
  https://github.com/ageron/handson-ml2
  Date: 2026-12-15 · status: summary — Chapter 2 (*End-to-End Machine Learning
  Project*, pp. 47–72) walks through `Take a Quick Look at the Data Structure`,
  `Create a Test Set` (stratified splitting), `Discover and Visualize the Data`
  (histograms, scatter plots, correlations, attribute combinations), and
  `Prepare the Data for Machine Learning Algorithms` (`Data Cleaning`,
  `Handling Text and Categorical Attributes`, `Feature Scaling`,
  `Transformation Pipelines`)—directly mirroring Tasks 0–17.

## NotebookLM mirror

- **DS-PT 3556 Data Prep and Viz**
  https://notebook.google.com/notebook/bf89e0d0-493a-4247-9233-e8cd07395515
  (ID `bf89e0d0-493a-4247-9233-e8cd07395515`) ↔ intranet project **3556**.
  Notebook pre-existed (2026-10-15, 23 sources: project spec upload + all
  links above except the Medium beginner's EDA guide + Feynman extra).
  Topped up 2026-11-30 with the missing Medium guide — 24 sources.
