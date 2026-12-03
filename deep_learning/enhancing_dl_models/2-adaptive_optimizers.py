#!/usr/bin/env python3
"""Configures SGD, Adam and RMSprop optimizers."""
from tensorflow import keras as K


def get_optimizer(name, learning_rate, momentum, beta_1, beta_2, rho):
    """Return a Keras optimizer configured for the given name.

    Args:
        name: the optimizer to use - 'sgd', 'adam' or 'rmsprop'.
        learning_rate: the learning rate for the optimizer.
        momentum: the momentum factor (only used for SGD).
        beta_1: first moment decay rate (only used for Adam).
        beta_2: second moment decay rate (only used for Adam).
        rho: the decay factor (only used for RMSprop).

    Returns:
        A Keras optimizer instance (SGD, Adam or RMSprop).
    """
    # each optimizer only reads its own parameters
    if name == 'sgd':
        return K.optimizers.SGD(learning_rate=learning_rate,
                                momentum=momentum)
    if name == 'adam':
        return K.optimizers.Adam(learning_rate=learning_rate,
                                 beta_1=beta_1, beta_2=beta_2)
    return K.optimizers.RMSprop(learning_rate=learning_rate, rho=rho)
