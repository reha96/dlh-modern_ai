#!/usr/bin/env python3
"""Configures SGD optimizer variants with momentum and Nesterov."""
from tensorflow import keras as K


def get_optimizer_SGD(name, lr, momentum=0.0, nesterov=False):
    """Return an SGD optimizer for the requested variant.

    Args:
        name: the optimizer variant - 'SGD', 'SGD+Momentum' or
            'SGD+Momentum+Nesterov'.
        lr: the learning rate.
        momentum: the momentum factor.
        nesterov: whether to apply Nesterov acceleration (default False).

    Returns:
        A Keras SGD optimizer instance configured with the settings.
    """
    # the variant name selects which features are switched on
    if name == 'SGD+Momentum+Nesterov':
        return K.optimizers.SGD(learning_rate=lr, momentum=momentum,
                                nesterov=nesterov)
    if name == 'SGD+Momentum':
        return K.optimizers.SGD(learning_rate=lr, momentum=momentum)
    return K.optimizers.SGD(learning_rate=lr)
