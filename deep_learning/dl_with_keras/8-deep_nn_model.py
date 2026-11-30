#!/usr/bin/env python3
"""Creates a deep neural network with the Sequential class."""
from tensorflow import keras


def build_deep_model(input_dim, hidden_layers):
    """Build a deep multi-class classifier.

    Arguments:
        input_dim (int): number of input features.
        hidden_layers (list): neurons per hidden layer, e.g. [16, 8, 4].

    Returns:
        The keras model.
    """
    model = keras.Sequential()
    model.add(keras.layers.Dense(hidden_layers[0], activation='relu',
                                 input_dim=input_dim))
    for units in hidden_layers[1:]:
        model.add(keras.layers.Dense(units, activation='relu'))
    model.add(keras.layers.Dense(10, activation='softmax'))
    return model
