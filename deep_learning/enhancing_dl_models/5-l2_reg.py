#!/usr/bin/env python3
"""Builds a densely connected model with L2 regularization."""
from tensorflow import keras as K


def build_model_with_L2_regularization(input_dim, hidden_units, n_layers,
                                       lambda_l2):
    """Build a deep classifier with L2-regularized hidden layers.

    Args:
        input_dim: the number of input features.
        hidden_units: the number of neurons in each hidden layer.
        n_layers: the number of hidden layers to include.
        lambda_l2: the strength of L2 regularization.

    Returns:
        The Keras model with L2 regularization applied.
    """
    model = K.Sequential()
    model.add(K.Input(shape=(input_dim,)))
    for _ in range(n_layers):
        # every hidden layer: dense -> ReLU -> L2 penalty on the kernel
        model.add(K.layers.Dense(
            hidden_units, activation='relu',
            kernel_regularizer=K.regularizers.l2(lambda_l2)))
    model.add(K.layers.Dense(10, activation='softmax'))
    return model
