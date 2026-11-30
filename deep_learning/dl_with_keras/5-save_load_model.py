#!/usr/bin/env python3
"""Saves and reloads a full keras model."""
from tensorflow import keras


def save_model(model, filepath):
    """Save a keras model with architecture, weights and optimizer state.

    Arguments:
        model: a trained keras model to be saved.
        filepath (str): file path where the model will be saved.

    Returns:
        None.
    """
    model.save(filepath)


def load_model(filepath):
    """Reload a keras model saved with save_model.

    Arguments:
        filepath (str): file path from where the model will be loaded.

    Returns:
        The reloaded keras model.
    """
    return keras.models.load_model(filepath)
