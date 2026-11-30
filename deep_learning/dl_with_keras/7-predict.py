#!/usr/bin/env python3
"""Makes predictions with a trained keras model."""
import tensorflow as tf


def predict(model, X, verbose=0):
    """Predict class labels for the input data.

    Arguments:
        model: a trained keras model.
        X: input data, shape (examples, input features).
        verbose (int): verbosity level during predictions.

    Returns:
        Predicted class labels for the input data.
    """
    predictions = model.predict(X, verbose=verbose)
    return tf.argmax(predictions, axis=1)
