#!/usr/bin/env python3
"""Implements a depthwise separable convolution block with Keras."""
from tensorflow import keras as K


def depthwise_separable_conv(X, filters, stride=1):
    """Build a depthwise separable convolution block.

    Arguments:
        X: input tensor.
        filters (int): number of output channels for the pointwise conv.
        stride (int): stride applied to the depthwise convolution.

    Returns:
        The output tensor of the depthwise separable convolution block.
    """
    # depthwise convolution over spatial neighborhoods
    Y = K.layers.DepthwiseConv2D(3, strides=stride, padding='same',
                                 use_bias=False)(X)
    Y = K.layers.BatchNormalization()(Y)
    Y = K.layers.ReLU()(Y)

    # pointwise convolution mixing channels
    Y = K.layers.Conv2D(filters, 1, padding='same',
                        use_bias=False)(Y)
    Y = K.layers.BatchNormalization()(Y)
    Y = K.layers.ReLU()(Y)
    return Y
