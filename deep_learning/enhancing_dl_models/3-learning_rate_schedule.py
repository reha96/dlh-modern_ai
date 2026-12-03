#!/usr/bin/env python3
"""Configures SGD with stepwise learning rate schedules."""
from tensorflow import keras as K


def get_optimizer_SGD_with_schedule(schedule_type, initial_lr, decay_steps,
                                    decay_rate, momentum):
    """Return an SGD optimizer with a learning rate schedule applied.

    Args:
        schedule_type: the schedule type - 'exponential' or
            'inverse_time'.
        initial_lr: the initial learning rate.
        decay_steps: the number of steps before applying decay.
        decay_rate: the decay rate factor.
        momentum: the momentum factor.

    Returns:
        Tuple of (SGD optimizer with the schedule, the schedule object).
    """
    # staircase=True keeps the decay stepwise instead of continuous
    if schedule_type == 'exponential':
        lr_schedule = K.optimizers.schedules.ExponentialDecay(
            initial_lr, decay_steps, decay_rate, staircase=True)
    else:
        lr_schedule = K.optimizers.schedules.InverseTimeDecay(
            initial_lr, decay_steps, decay_rate, staircase=True)

    # the schedule object is the optimizer's learning rate
    optimizer = K.optimizers.SGD(learning_rate=lr_schedule,
                                 momentum=momentum)
    return (optimizer, lr_schedule)
