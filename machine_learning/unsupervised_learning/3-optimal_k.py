#!/usr/bin/env python3
"""Write a function that evaluates K-Means clustering
quality using silhouette scores to measure cluster cohesion
and separation, and to compute the inertia to be used
for the elbow method.
"""
from sklearn import metrics
K_Means = __import__('2-k_means').K_Means


def optimal_k(X, max_clusters, random_state):
    """Evaluate K-Means quality for k = 2 .. max_clusters.

    Arguments:
        X (numpy.ndarray): tabular data of shape (n_samples, n_features)
        max_clusters (int): maximum number of clusters to evaluate (>= 2)
        random_state (int): random seed for reproducibility

    Returns:
        list[int]: evaluated cluster numbers
        list[float]: inertia values for each cluster number (elbow method)
        list[float]: silhouette scores for each cluster number
    """
    ks = []
    inertia_values = []
    silhouette_values = []
    for k in range(2, max_clusters + 1):
        model = K_Means(X, n_clusters=k, random_state=random_state)
        silhouette = metrics.silhouette_score(X, model.labels_)
        ks.append(k)
        inertia_values.append(float(model.inertia_))
        silhouette_values.append(float(silhouette))
    return (ks, inertia_values, silhouette_values)
