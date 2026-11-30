#!/usr/bin/env python3
"""Write a function that creates and
fits a K-Means clustering model using
Scikit-learn on tabular data.
"""
from sklearn import cluster


def K_Means(X, n_clusters, random_state):
    """Create and fit a K-Means clustering model.

    Arguments:
        X (numpy.ndarray): tabular data of shape (n_samples, n_features)
        n_clusters (int): number of clusters to find
        random_state (int): random seed for reproducibility

    Returns:
        sklearn.cluster.KMeans: K-Means instance fitted on the input data
    """
    k_means = cluster.KMeans(n_clusters=n_clusters,
                             random_state=random_state).fit(X)
    return (k_means)
