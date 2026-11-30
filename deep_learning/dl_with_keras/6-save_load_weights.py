#!/usr/bin/env python3
"""Saves and reloads only the weights of a keras model."""


def save_model_weights(model, filepath):
    """Save the weights of a trained keras model.

    Arguments:
        model: a trained keras model whose weights are saved.
        filepath (str): file path where the weights will be saved.

    Returns:
        None.
    """
    model.save_weights(filepath)


def load_model_weights(model, filepath):
    """Load saved weights into a compatible keras model instance.

    Arguments:
        model: a compatible keras model instance.
        filepath (str): file path from where the weights will be loaded.

    Returns:
        None.
    """
    model.load_weights(filepath)
