#!/usr/bin/env python3
"""Creates a customizable early stopping callback."""
from tensorflow import keras as K


def get_early_stopping_callback(patience, monitor='val_loss', verbose=1):
    """Return a configured Keras EarlyStopping callback.

    Args:
        patience: epochs to wait without improvement before stopping.
        monitor: metric to monitor, such as 'val_loss' or 'val_accuracy'.
        verbose: verbosity mode for the callback's messages.

    Returns:
        A Keras EarlyStopping callback with best weights restored.
    """
    # restore_best_weights undoes the patience-worth of overfitting
    return K.callbacks.EarlyStopping(monitor=monitor, patience=patience,
                                     verbose=verbose,
                                     restore_best_weights=True)
