#!/usr/bin/env python3
"""Assesses a trained keras model on given data."""


def evaluate_model(model, X, Y, verbose=0):
    """Evaluate a trained keras model.

    Arguments:
        model: a trained keras model.
        X: input data, shape (examples, input features).
        Y: true labels, shape (examples, 1).
        verbose (int): verbosity mode (0 = silent, 1 = progress bar).

    Returns:
        Tuple of (loss, accuracy) on the provided data.
    """
    loss, accuracy = model.evaluate(X, Y, verbose=verbose)
    return (loss, accuracy)
