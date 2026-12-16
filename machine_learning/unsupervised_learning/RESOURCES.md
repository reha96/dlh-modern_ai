# Resources — Unsupervised Learning

Ingested 2026-11-30 from the intranet project page (3699). All 33 rltoken
links resolved in the authenticated Playwright context; labels matched
destinations (no mismatches to flag). Summaries below are own words, no
verbatim longer than one sentence. Status markers: `summary` = page content
reviewed; `gist` = destination verified but page not fetched; `paywall-risk`
= free access unreliable.

## Read or watch

- **What is unsupervised learning?** (IBM Think Topics)
  https://www.ibm.com/think/topics/unsupervised-learning
  Date: 2026-11-30 · status: summary
  Broad taxonomy of unsupervised learning: clustering (exclusive/overlapping,
  hierarchical agglomerative vs. divisive, probabilistic/GMM), association
  rules (Apriori), and dimensionality reduction (PCA, SVD, autoencoders).
  Defines Ward/average/complete/single linkage — the exact menu Task 4 picks
  from — and closes with applications and the "no ground truth" challenges.

- **Importance of Feature Scaling** (sklearn example)
  https://scikit-learn.org/stable/auto_examples/preprocessing/plot_scaling_importance.html
  Date: 2026-11-30 · status: gist
  The canonical visual proof that unscaled features (here: "height" in cm vs
  "weight" in kg) shift and distort regularized/gradient-based models, and
  that scaling restores comparable behavior. Grounds Task 0's whole premise.

- **What Is Principal Components Analysis?** (365 Data Science tutorial)
  https://365datascience.com/tutorials/python-tutorials/principal-components-analysis/
  Date: 2026-11-30 · status: gist
  Beginner PCA walkthrough: standardize, compute covariance matrix and
  eigenvectors, rank by explained variance, project onto the top components.
  Pairs the linear-algebra view with the "keep 80% variance" intuition.

- **PCA: A Step-by-Step Explanation** (Built In)
  https://builtin.com/data-science/step-step-explanation-principal-component-analysis
  Date: 2026-11-30 · status: gist
  End-to-end PCA derivation by hand: centering, covariance, eigenvalues,
  scree plot reading, and projecting data. Useful for the "explain PCA
  without Google" objective.

- **In Depth: Principal Component Analysis** (VanderPlas, PDSH 05.09)
  https://jakevdp.github.io/PythonDataScienceHandbook/05.09-principal-component-analysis.html
  Date: 2026-11-30 · status: gist
  The reference chapter behind Task 1: PCA as eigendecomposition of the
  covariance matrix, `PCA.fit_transform`, choosing components by cumulative
  explained variance, and PCA-as-noise-filter / eigenfaces examples.

- **Principal Component Analysis (PCA) with Scikit-Learn** (KDnuggets)
  https://www.kdnuggets.com/2023/05/principal-component-analysis-pca-scikitlearn.html
  Date: 2026-11-30 · status: gist
  Practical sklearn recipe: `StandardScaler` → `PCA` → inspect
  `explained_variance_ratio_` → project; includes the biplot-style
  interpretation of loadings.

- **How to Get Superior Results with Fewer Dimensions?** (Towards Data Science)
  https://towardsdatascience.com/pca-principal-component-analysis-how-to-get-superior-results-with-fewer-dimensions-7a70e8ab798c/
  Date: 2026-11-30 · status: paywall-risk
  Medium/TDS article on PCA as feature extraction trade-off: how much
  variance to keep versus how much noise you drop, and why fewer, cleaner
  dimensions can beat raw features.

- **In Depth: k-Means Clustering** (VanderPlas, PDSH 05.11)
  https://jakevdp.github.io/PythonDataScienceHandbook/05.11-k-means.html
  Date: 2026-11-30 · status: gist
  The reference chapter behind Tasks 2–3: Lloyd's algorithm (expectation /
  maximization loop), k-means++ initialization, `KMeans.fit` semantics,
  elbow curve construction, and limits of the Euclidean-distance assumption.

- **Visualizing K-Means Clustering** (Naftali Harris interactive blog)
  https://www.naftaliharris.com/blog/visualizing-k-means-clustering/
  Date: 2026-11-30 · status: gist
  Step-by-step animated visualization of centroid updates on toy 2-D data,
  including how initialization and local minima change the result — the
  intuition behind seeding with `random_state`.

- **Introduction to k-Means Clustering with scikit-learn in Python** (DataCamp)
  https://www.datacamp.com/tutorial/k-means-clustering-python
  Date: 2026-11-30 · status: gist
  Applied tutorial: scale, choose k with elbow + silhouette, fit
  `sklearn.cluster.KMeans`, and interpret `labels_` / `cluster_centers_` on
  real tabular data.

- **Determine the optimal value of K in K-Means Clustering - ML** (GeeksforGeeks)
  https://www.geeksforgeeks.org/machine-learning/ml-determine-the-optimal-value-of-k-in-k-means-clustering/
  Date: 2026-11-30 · status: gist
  Survey of k-selection: elbow (inertia) and silhouette methods with code
  sketches — the two series Task 3 returns side by side.

- **Elbow Method vs. Silhouette Score: which is better?** (GeeksforGeeks)
  https://www.geeksforgeeks.org/machine-learning/elbow-method-vs-silhouette-score-which-is-better/
  Date: 2026-11-30 · status: gist
  Comparison of the two k-selection criteria: the elbow is cheap but
  subjective ("where does it bend?"), silhouette is quantitative but costs
  a fit per k — motivating returning both series.

- **Revisiting k-Means: 3 Approaches to Make It Work Better** (Machine Learning Mastery)
  https://machinelearningmastery.com/revisiting-k-means-3-approaches-to-make-it-work-better/
  Date: 2026-11-30 · status: gist
  Practical hardening of vanilla k-means: smarter initialization
  (k-means++), multiple restarts, and feature scaling — the reasons the
  sklearn defaults already behave well.

- **Elbow Method for optimal value of k in KMeans** (GeeksforGeeks)
  https://www.geeksforgeeks.org/machine-learning/elbow-method-for-optimal-value-of-k-in-kmeans/
  Date: 2026-11-30 · status: gist
  Focused elbow-method recipe: compute `inertia_` for a k range, plot, and
  read the point of maximum curvature as the cluster count.

- **What is Agglomerative clustering?** (Educative answers)
  https://www.educative.io/answers/what-is-agglomerative-clustering
  Date: 2026-11-30 · status: gist
  Concise definition of bottom-up hierarchical clustering: start with n
  singleton clusters, merge the closest pair per a linkage criterion until
  the desired count; contrast with divisive (top-down) approaches.

- **Implementing Agglomerative Clustering using Sklearn** (GeeksforGeeks)
  https://www.geeksforgeeks.org/machine-learning/implementing-agglomerative-clustering-using-sklearn/
  Date: 2026-11-30 · status: gist
  API-level walkthrough of `AgglomerativeClustering`: `n_clusters`,
  `linkage` choices (ward/average/complete/single), fitting, and reading
  `labels_` — closely mirrors Task 4's function body.

- **Agglomerative clustering with and without structure in Scikit Learn** (GeeksforGeeks)
  https://www.geeksforgeeks.org/machine-learning/agglomerative-clustering-with-and-without-structure-in-scikit-learn/
  Date: 2026-11-30 · status: gist
  Shows the effect of connectivity constraints: unstructured ward clustering
  versus a graph-constrained variant that respects neighborhood structure.

- **How to Combine PCA and K-means Clustering in Python?** (365 Data Science)
  https://365datascience.com/tutorials/python-tutorials/pca-k-means/
  Date: 2026-11-30 · status: gist
  The two-stage pipeline Task 4 formalizes: reduce with PCA first (often to
  2–3 components for visualization), then cluster the reduced data; argues
  noise removal improves cluster separation.

- **Agglomerative Clustering (Dendrograms & PCA)** (Kaggle notebook)
  https://www.kaggle.com/code/hasanaltunay/agglomerative-clustering-dendrograms-pca
  Date: 2026-11-30 · status: gist
  Notebook pairing `AgglomerativeClustering` labels with
  `scipy.cluster.hierarchy.dendrogram` on PCA-reduced data — the same
  pairing as Task 4's two mains.

- **Clustering and PCA from Sklearn** (Medium)
  https://medium.com/@jackiee.jecksom/clustering-and-principal-component-analysis-pca-from-sklearn-c8ea5fed6648
  Date: 2026-11-30 · status: paywall-risk
  Personal write-up chaining sklearn PCA into K-Means and hierarchical
  clustering on a small dataset; mostly a code walkthrough.

## References

- **load_wine** — https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_wine.html
  Date: 2026-11-30 · status: summary — the 178×13, 3-class dataset every main in this project runs on.
- **Preprocessing data** — https://scikit-learn.org/stable/modules/preprocessing.html
  Date: 2026-11-30 · status: summary — sklearn's scaling/centering toolkit; `preprocessing.scale` (Task 0) lives here.
- **StandardScaler** — https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.StandardScaler.html
  Date: 2026-11-30 · status: summary — the estimator form of the z-scoring `scale()` performs.
- **Decomposing signals in components** — https://scikit-learn.org/stable/modules/decomposition.html
  Date: 2026-11-30 · status: summary — module overview where `decomposition.PCA` (Task 1) sits.
- **PCA** — https://scikit-learn.org/stable/modules/generated/sklearn.decomposition.PCA.html
  Date: 2026-11-30 · status: summary — API for `n_components` int/float/None semantics and `explained_variance_ratio_`.
- **PCA.fit_transform** — https://scikit-learn.org/stable/modules/generated/sklearn.decomposition.PCA.html#sklearn.decomposition.PCA.fit_transform
  Date: 2026-11-30 · status: summary — the exact call Task 1 wraps.
- **Clustering** — https://scikit-learn.org/stable/modules/clustering.html
  Date: 2026-11-30 · status: summary — sklearn's clustering guide; trade-offs table for KMeans vs Agglomerative.
- **KMeans** — https://scikit-learn.org/stable/modules/generated/sklearn.cluster.KMeans.html
  Date: 2026-11-30 · status: summary — constructor defaults (`n_init`, `algorithm`) behind Task 2's fitted model.
- **KMeans.fit** — https://scikit-learn.org/stable/modules/generated/sklearn.cluster.KMeans.html#sklearn.cluster.KMeans.fit
  Date: 2026-11-30 · status: summary — computes `labels_`, `cluster_centers_`, `inertia_` used in Tasks 2–3.
- **silhouette_score** — https://scikit-learn.org/stable/modules/generated/sklearn.metrics.silhouette_score.html
  Date: 2026-11-30 · status: summary — mean per-sample silhouette; needs ≥ 2 clusters, hence Task 3's k range start.
- **A demo of K-Means clustering on handwritten digits** — https://scikit-learn.org/stable/auto_examples/cluster/plot_kmeans_digits.html
  Date: 2026-11-30 · status: summary — sklearn gallery example running the elbow/silhouette comparison on real data.
- **Selecting the number of clusters with silhouette analysis** — https://scikit-learn.org/stable/auto_examples/cluster/plot_kmeans_silhouette_analysis.html
  Date: 2026-11-30 · status: summary — the per-cluster silhouette plot recipe Task 3's series feeds.
- **AgglomerativeClustering** — https://scikit-learn.org/stable/modules/generated/sklearn.cluster.AgglomerativeClustering.html
  Date: 2026-11-30 · status: summary — API for Task 4: `linkage='ward'` requires Euclidean metric; no `random_state` parameter.

## Potential New Sources

- **Unsupervised Learning: K-Means, DBSCAN** (AI Engineering from Scratch, Phase 2)
  https://aiengineeringfromscratch.com/learn/ml-fundamentals/unsupervised-learning
  Date: 2026-12-11 · status: summary — builds K-Means and DBSCAN from scratch
  in runnable Python (Pyodide), contrasting centroid partitioning with
  density-based clustering (Tasks 2–3 companion).

- **Hands-On Machine Learning with Scikit-Learn, Keras, and TensorFlow (2nd Ed., 2019) — Aurélien Géron: Ch. 8 & Ch. 9**
  https://github.com/ageron/handson-ml2
  Date: 2026-12-15 · status: summary — Chapter 8 (*Dimensionality Reduction*,
  pp. 219–226) covers `PCA` in Scikit-Learn (`Explained Variance Ratio`,
  `Choosing the Right Number of Dimensions`, Task 1), and Chapter 9
  (*Unsupervised Learning Techniques*, pp. 235–274) covers `K-Means` (inertia,
  k-means++, elbow & silhouette analysis, Tasks 2–3), `DBSCAN`, `Other
  Clustering Algorithms` (incl. agglomerative clustering, Task 4), and
  `Gaussian Mixtures`.

## NotebookLM mirror

- **DS-PT 3699 Unsupervised Learning**
  https://notebook.google.com/notebook/480900a5-62a8-427c-9a6d-043bc4d8eb9c
  (ID `480900a5-62a8-427c-9a6d-043bc4d8eb9c`) ↔ intranet project **3699**.
  Verified 2026-10-15 notebook pre-existed (36 sources) covering 32/33
  sources above (incl. the project spec upload; Medium/TDS items uploaded
  as markdown). Topped up 2026-11-30 with the one missing source, Medium
  "Clustering and PCA from Sklearn" — 37 sources. Title convention observed
  in the notebook list: `DS-PT <project_id> <Name>`.
