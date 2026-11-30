#!/usr/bin/env python3
"""Trains a keras model."""


def train_model(model, X, Y, epochs, verbose=1):
    """Train a keras model on the given data.

    Arguments:
        model: keras model.
        X: input data, shape (examples, input features).
        Y: labels, shape (examples, 1).
        epochs (int): number of training epochs.
        verbose (int): verbosity mode (0 = silent, 1 = progress bar).

    Returns:
        None.
    """
    model.fit(X, Y, epochs=epochs, verbose=verbose)
