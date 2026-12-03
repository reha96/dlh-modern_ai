#!/usr/bin/env python3
"""Configures gradient descent variants with their batch sizes."""
from tensorflow import keras as K


def train_with_gradient_descent_variant(variant, learning_rate, x_train,
                                        batch_size):
    """Return a gradient descent optimizer and the matching batch size.

    Args:
        variant: the training variant - 'batch', 'stochastic' or
            'mini_batch'.
        learning_rate: the learning rate for the optimizer.
        x_train: the training dataset (input data).
        batch_size: the batch size to use when 'mini_batch' is selected.

    Returns:
        Tuple of (optimizer, batch size for the selected variant).
    """
    # one plain gradient descent optimizer; only the update
    # frequency (the batch size) changes between the variants
    optimizer = K.optimizers.SGD(learning_rate=learning_rate)

    if variant == 'batch':
        # whole dataset per update
        bs = x_train.shape[0]
    elif variant == 'stochastic':
        # one example per update
        bs = 1
    else:
        # mini_batch: custom-sized chunks per update
        bs = batch_size
    return (optimizer, bs)
