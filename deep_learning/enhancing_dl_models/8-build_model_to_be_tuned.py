#!/usr/bin/env python3
"""Builds a tunable Keras model for Keras Tuner searches."""
from tensorflow import keras as K


def build_model(hp):
    """Build a compiled Sequential model with a tunable search space.

    Args:
        hp: a Keras Tuner HyperParameters instance defining the
            search space.

    Returns:
        A compiled Keras Sequential model based on the hyperparameters.
    """
    model = K.Sequential()
    model.add(K.Input(shape=(784,)))

    # depth and per-layer configuration are the search space
    num_layers = hp.Int('num_layers', min_value=1, max_value=2)
    for _ in range(num_layers):
        model.add(K.layers.Dense(
            units=hp.Int('units', min_value=4, max_value=12, step=4),
            activation=hp.Choice('activation', ['relu', 'sigmoid'])))
    model.add(K.layers.Dense(10, activation='softmax'))

    # Adam with a discretized learning rate choice
    model.compile(
        optimizer=K.optimizers.Adam(
            learning_rate=hp.Choice('learning_rate', [1e-2, 1e-3])),
        loss='categorical_crossentropy',
        metrics=['accuracy'])
    return model
