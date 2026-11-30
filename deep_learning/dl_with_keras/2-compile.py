#!/usr/bin/env python3
"""Configures a keras model for training."""
from tensorflow import keras


def compile_model(model, learning_rate=0.01):
    """Compile the model with SGD, binary cross-entropy and accuracy.

    Arguments:
        model: keras model.
        learning_rate (float): learning rate for gradient descent.

    Returns:
        None.
    """
    model.compile(optimizer=keras.optimizers.SGD(learning_rate=learning_rate),
                  loss="binary_crossentropy",
                  metrics=["accuracy"])
