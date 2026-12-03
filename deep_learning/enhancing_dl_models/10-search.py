#!/usr/bin/env python3
"""Runs a Keras Tuner search and returns the best hyperparameters."""


def search_and_return_best_model(tuner, x_train, y_train, epochs,
                                 validation_split, verbose=0):
    """Search the hyperparameter space and return the best configuration.

    Args:
        tuner: a Keras Tuner object wrapping the search process.
        x_train: training input data.
        y_train: training target data.
        epochs: number of training epochs for each trial.
        validation_split: fraction of training data used as validation.
        verbose: verbosity mode (0 = silent, 1 = search bar).

    Returns:
        The best HyperParameters configuration found by the search.
    """
    tuner.search(x_train, y_train, epochs=epochs,
                 validation_split=validation_split, verbose=verbose)
    return tuner.get_best_hyperparameters(num_trials=1)[0]
