# Unsupervised Learning

Sklearn-based tour of the unsupervised toolkit on the wine dataset: feature
standardization, PCA dimensionality reduction, K-Means clustering with k
selection, and Ward-linkage agglomerative hierarchical clustering.

---

## Learning Objectives

| # | Concept |
|---|---------|
| 1 | What is unsupervised learning? |
| 2 | How does unsupervised learning differ from supervised learning? |
| 3 | Why is it important to standardize data before applying clustering algorithms? |
| 4 | What is dimensionality reduction and why is it useful? |
| 5 | What is PCA and how does it help with dimensionality reduction? |
| 6 | What is explained variance in PCA and why does it matter? |
| 7 | What is K-Means clustering and how does it work? |
| 8 | What are cluster centroids? |
| 9 | What is the Elbow Method and what is it used for? |
| 10 | How do you evaluate the quality of clusters? |
| 11 | What does the Silhouette Score indicate about clusters? |
| 12 | What is hierarchical (Agglomerative) clustering? |
| 13 | What is a dendrogram and how can it help interpret clusters? |
| 14 | What are linkage methods in hierarchical clustering? |
| 15 | How can you visualize clusters in reduced dimensions? |
| 16 | How can dimensionality reduction affect clustering results? |

---

## Task-by-Task Reference

### Task 0 — Feature Standardization (`0-standardize.py`)

**Challenge:** Wine features span wildly different scales (proline in the
hundreds, flavanoids under 6), which distorts every distance- and
variance-based method downstream.

**Approach:** One call to `sklearn.preprocessing.scale(X, axis=0)` returns
the z-scored matrix: each column centered on its mean and divided by its
standard deviation, shape preserved.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `preprocessing.scale(X, axis=0)` | Column-wise standardization to zero mean / unit variance in one step |

> **Key takeaway:** Standardize before anything that measures distance —
> otherwise the largest-scale feature silently dominates the model.

---

### Task 1 — Dimensionality Reduction with PCA (`1-pca.py`)

**Challenge:** One function must cover all three PCA regimes — fixed component
count (`int`), minimum explained variance (`float` in (0, 1)), and full
decomposition (`None`) — and still expose the fitted model for inspection.

**Approach:** `decomposition.PCA(n_components, random_state)` accepts all
three `n_components` types natively, so the function just calls
`fit_transform` and returns both the transformed data and the fitted PCA
instance (whose `explained_variance_ratio_` drives the scree/cumulative
plots in the mains).

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `decomposition.PCA` | Linear projection onto orthogonal variance-maximizing components |
| `n_components` as int / float / None | Component count vs. variance floor vs. keep-all |
| `pca.explained_variance_ratio_` | Per-component variance share; cumsum gives the 80%-variance knee |

> **Key takeaway:** PCA's `n_components` is polymorphic — a float is a
> variance budget, not a count.

---

### Task 2 — Clustering with K-Means (`2-k_means.py`)

**Challenge:** Downstream tasks need the *fitted* model — labels for coloring
scatter plots, centroids for marking them — not just predictions.

**Approach:** Build `cluster.KMeans(n_clusters, random_state)` and `.fit(X)`
in one expression, returning the estimator itself so callers can read
`labels_` and `cluster_centers_` (and later `inertia_`).

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `cluster.KMeans(...).fit(X)` | Fit-and-return pattern exposing the full trained estimator |
| `model.labels_` / `model.cluster_centers_` | Cluster assignment per sample / cluster positions |

> **Key takeaway:** Return the fitted estimator, not just its output — the
> model object is the API for everything that follows.

---

### Task 3 — Choosing the Optimal K for K-Means (`3-optimal_k.py`)

**Challenge:** Produce the two diagnostic series every k-selection method
needs — inertia for the Elbow Method and silhouette scores for cluster
quality — over k = 2 … `max_clusters`, using only the project's own
`K_Means` wrapper.

**Approach:** Loop k from 2 to `max_clusters`, fit via `K_Means`, then
collect `model.inertia_` and `metrics.silhouette_score(X, model.labels_)`.
k starts at 2 because silhouette is undefined for a single cluster. On the
standardized wine data the silhouette peaks at k = 3 — matching the three
wine classes.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `model.inertia_` | Within-cluster sum of squares; the Elbow Method's y-axis |
| `metrics.silhouette_score(X, labels)` | Cohesion vs. separation in [-1, 1]; higher is better |
| Elbow vs. silhouette comparison | Bend of inertia vs. argmax of silhouette |

> **Key takeaway:** Inertia always decreases with k — only the silhouette
> (or the elbow's bend) tells you where to stop.

---

### Task 4 — Agglomerative Hierarchical Clustering (`4-agglomerative.py`)

**Challenge:** Combine three stages in one function — optional PCA
reduction, Ward-linkage agglomerative clustering, and silhouette evaluation
that must gracefully return `None` when `n_clusters == 1`.

**Approach:** Reuse `Apply_PCA` from Task 1 when `use_pca_data=True`,
cluster the resulting matrix (or the original X) with
`AgglomerativeClustering(n_clusters, linkage='ward')`, and compute the
silhouette only for `n_clusters > 1`. The second main pairs the fitted
labels with `scipy.cluster.hierarchy.linkage`/`dendrogram` to visualize the
merge tree.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `cluster.AgglomerativeClustering(linkage='ward')` | Bottom-up clustering minimizing within-cluster variance |
| `use_pca_data` toggle | A/B clustering on PCA-reduced vs. original data |
| Conditional silhouette (`None` for k = 1) | A valid score needs at least two clusters |
| `scipy.cluster.hierarchy.dendrogram` | Visualizes the merge hierarchy behind the labels |

> **Key takeaway:** Hierarchical clustering has no random init — the only
> randomness enters through the PCA you feed it.

---

## Technique Inventory

| Task | New technique summarized | Category |
|------|--------------------------|----------|
| 0 | `preprocessing.scale` z-scoring | Preprocessing |
| 1 | `PCA` + `explained_variance_ratio_` | Dimensionality Reduction |
| 2 | `KMeans.fit`, `labels_`, `cluster_centers_` | Clustering |
| 3 | `inertia_` elbow + `silhouette_score` | Model Selection |
| 4 | `AgglomerativeClustering` ward + dendrogram | Hierarchical Clustering |

---

## Resources

- Project resource summaries (all Read-or-watch + References): [`RESOURCES.md`](RESOURCES.md)
- [sklearn Preprocessing data](https://scikit-learn.org/stable/modules/preprocessing.html)
- [sklearn PCA](https://scikit-learn.org/stable/modules/generated/sklearn.decomposition.PCA.html)
- [sklearn KMeans](https://scikit-learn.org/stable/modules/generated/sklearn.cluster.KMeans.html)
- [sklearn silhouette_score](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.silhouette_score.html)
- [sklearn AgglomerativeClustering](https://scikit-learn.org/stable/modules/generated/sklearn.cluster.AgglomerativeClustering.html)
