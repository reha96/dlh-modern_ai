#!/usr/bin/env python3
"""Write a function Standardize(X) that
standardizes tabular data using Scikit-learn.
"""
from sklearn import preprocessing


def Standardize(X):
    """Standardize tabular data with Scikit-learn.

    Arguments:
        X (numpy.ndarray): tabular data of shape (n_samples, n_features)

    Returns:
        numpy.ndarray: standardized data with the same shape as X
    """
    return preprocessing.scale(X, axis=0)
