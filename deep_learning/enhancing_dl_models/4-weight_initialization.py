#!/usr/bin/env python3
"""Builds a model whose weight initializer matches its activation."""
from tensorflow import keras as K


def build_model_initializer_by_activation(input_dim, hidden_units,
                                          activation):
    """Build a one-hidden-layer model with a matched initializer.

    Args:
        input_dim: the number of input features.
        hidden_units: the number of neurons in the hidden layer.
        activation: the hidden activation - 'sigmoid', 'tanh', 'relu'
            or 'leaky_relu'.

    Returns:
        The Keras model with the described architecture.
    """
    # sigmoid/tanh saturate symmetrically: Glorot keeps their variance
    # stable, while relu-family activations need He's larger scale
    if activation in ('sigmoid', 'tanh'):
        initializer = K.initializers.GlorotUniform()
    else:
        initializer = K.initializers.HeNormal()

    model = K.Sequential()
    model.add(K.Input(shape=(input_dim,)))
    # the hidden layer keeps its initializer; the activation is applied
    # as its own layer, then the softmax output closes the network
    model.add(K.layers.Dense(hidden_units, kernel_initializer=initializer))
    if activation == 'leaky_relu':
        # explicit layer: the reference slope is 0.3 (the string
        # 'leaky_relu' resolves to a different slope in Keras)
        model.add(K.layers.LeakyReLU(negative_slope=0.3))
    else:
        model.add(K.layers.Activation(activation))
    model.add(K.layers.Dense(10, activation='softmax'))
    return model
