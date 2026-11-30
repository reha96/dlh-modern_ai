#!/usr/bin/env python3
"""Creates a shallow neural network with the functional API."""
from tensorflow import keras


def build_model(input_dim, neurons_h):
    """Build a one-hidden-layer multi-class classifier.

    Arguments:
        input_dim (int): number of input features.
        neurons_h (int): number of neurons for the hidden layer.

    Returns:
        The keras model.
    """
    inputs = keras.Input(shape=(input_dim,))
    x = keras.layers.Dense(neurons_h, activation='sigmoid')(inputs)
    outputs = keras.layers.Dense(10, activation='softmax')(x)
    return keras.Model(inputs, outputs)
