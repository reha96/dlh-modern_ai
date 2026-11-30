#!/usr/bin/env python3
"""Write a function that performs
PCA on tabular data using Scikit-learn.
"""
from sklearn import decomposition


def Apply_PCA(X, n_components, random_state):
    """Perform PCA on tabular data.

    Arguments:
        X (numpy.ndarray): tabular data of shape (n_samples, n_features)
        n_components (int | float | None): number of components, minimum
            fraction of variance to keep, or None for all components
        random_state (int): random seed for reproducibility

    Returns:
        numpy.ndarray: data transformed into principal component space
        sklearn.decomposition.PCA: fitted PCA instance
    """
    pca = decomposition.PCA(n_components=n_components,
                            random_state=random_state)
    X_pca = pca.fit_transform(X)
    return (X_pca, pca)
