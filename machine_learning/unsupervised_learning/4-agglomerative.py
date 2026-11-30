#!/usr/bin/env python3
"""Write a function Agglomerative_Clustering(X, n_clusters,
random_state, n_components, use_pca_data=True) that performs
Agglomerative hierarchical clustering on tabular data
using Scikit-learn.
"""
from sklearn import cluster
from sklearn import metrics
Apply_PCA = __import__('1-pca').Apply_PCA


def Agglomerative_Clustering(X, n_clusters, random_state, n_components,
                             use_pca_data=True):
    """Run agglomerative hierarchical clustering with optional PCA.

    Arguments:
        X (numpy.ndarray): tabular data of shape (n_samples, n_features)
        n_clusters (int): number of clusters
        random_state (int): random seed for reproducibility
        n_components (int): PCA components used only if use_pca_data is True
        use_pca_data (bool): apply PCA before clustering (default True)

    Returns:
        sklearn.cluster.AgglomerativeClustering: fitted clustering instance
        numpy.ndarray: data used for fitting (PCA-reduced or original)
        float: silhouette score of the clustering (None if n_clusters == 1)
    """
    if use_pca_data:
        X_used, _ = Apply_PCA(X, n_components, random_state)
    else:
        X_used = X
    model = cluster.AgglomerativeClustering(n_clusters=n_clusters,
                                            linkage='ward')
    model.fit(X_used)
    score = None
    if n_clusters > 1:
        score = metrics.silhouette_score(X_used, model.labels_)
    return (model, X_used, score)
