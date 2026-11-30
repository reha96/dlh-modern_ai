#!/usr/bin/env python3
"""Logs keras training metrics to TensorBoard."""
import datetime

from tensorflow import keras


def log_to_tensorboard(log_dir, model, X, Y, epochs, verbose=1):
    """Train a model while logging metrics and histograms to TensorBoard.

    Arguments:
        log_dir (str): base directory where logs should be saved.
        model: keras model.
        X: input data, shape (examples, input features).
        Y: labels, shape (examples, 1).
        epochs (int): number of training epochs.
        verbose (int): verbosity mode (0 = silent, 1 = progress bar).

    Returns:
        None.
    """
    stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    tensorboard = keras.callbacks.TensorBoard(log_dir=log_dir + "/" + stamp,
                                              histogram_freq=1)
    model.fit(X, Y, epochs=epochs, verbose=verbose, callbacks=[tensorboard])
