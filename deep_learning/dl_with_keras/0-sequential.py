#!/usr/bin/env python3
"""Creates a shallow neural network with the Sequential class."""
from tensorflow import keras


def build_model(input_dim, neurons_h):
    """Build a one-hidden-layer multi-class classifier.

    Arguments:
        input_dim (int): number of input features.
        neurons_h (int): number of neurons for the hidden layer.

    Returns:
        The compiled-ready keras model.
    """
    model = keras.Sequential()
    model.add(keras.layers.Dense(neurons_h, activation='sigmoid',
                                 input_dim=input_dim))
    model.add(keras.layers.Dense(10, activation='softmax'))
    return model
