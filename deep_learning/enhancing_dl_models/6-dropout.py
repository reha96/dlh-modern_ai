#!/usr/bin/env python3
"""Builds a densely connected model with dropout regularization."""
from tensorflow import keras as K


def build_model_with_dropout(input_dim, hidden_units, n_layers,
                             dropout_rate_input, dropout_rate_hidden):
    """Build a deep classifier with dropout after input and hidden layers.

    Args:
        input_dim: the number of input features.
        hidden_units: the number of neurons in each hidden layer.
        n_layers: the number of hidden layers to include.
        dropout_rate_input: dropout rate applied after the input layer.
        dropout_rate_hidden: dropout rate applied after each hidden layer.

    Returns:
        The Keras model with dropout regularization applied.
    """
    model = K.Sequential()
    model.add(K.Input(shape=(input_dim,)))
    # drop input features first: cheap noise the net must learn around
    model.add(K.layers.Dropout(dropout_rate_input))
    for _ in range(n_layers):
        # dense -> ReLU -> dropout on the activations
        model.add(K.layers.Dense(hidden_units, activation='relu'))
        model.add(K.layers.Dropout(dropout_rate_hidden))
    model.add(K.layers.Dense(10, activation='softmax'))
    return model
