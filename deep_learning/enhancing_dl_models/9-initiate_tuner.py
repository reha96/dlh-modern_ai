#!/usr/bin/env python3
"""Initializes Keras Tuner objects for hyperparameter searches."""
import keras_tuner


def initiate_tuner(tuner_type, build_model, seed, hyperband_iterations,
                   max_trials, objective):
    """Return a Keras Tuner object ready for optimization.

    Args:
        tuner_type: the tuner type - 'Hyperband', 'RandomSearch' or
            'BayesianOptimization'.
        build_model: a function that returns a compiled Keras model.
        seed: the random seed.
        hyperband_iterations: number of iterations for Hyperband tuning.
        max_trials: maximum number of trials for RandomSearch and
            BayesianOptimization.
        objective: metric to optimize during tuning.

    Returns:
        A Keras Tuner object for the requested tuner type.
    """
    # overwrite=True keeps re-runs from colliding with old projects
    if tuner_type == 'Hyperband':
        return keras_tuner.Hyperband(
            hypermodel=build_model, objective=objective,
            hyperband_iterations=hyperband_iterations, seed=seed,
            overwrite=True)
    if tuner_type == 'RandomSearch':
        return keras_tuner.RandomSearch(
            hypermodel=build_model, objective=objective,
            max_trials=max_trials, seed=seed, overwrite=True)
    return keras_tuner.BayesianOptimization(
        hypermodel=build_model, objective=objective,
        max_trials=max_trials, seed=seed, overwrite=True)
