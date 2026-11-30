#!/usr/bin/env python3
"""Implements a ResNet bottleneck residual block with Keras."""
from tensorflow import keras as K


def bottleneck_block(x, filters, stride=1, downsample=False, name=None):
    """Build a bottleneck residual block.

    Arguments:
        x: input tensor.
        filters (int): number of filters for the 3x3 convolution.
        stride (int): stride for the first convolution (downsampling).
        downsample (bool): apply a projection shortcut instead of identity.
        name (str): optional prefix used to name the block layers.

    Returns:
        The output tensor of the bottleneck residual block.
    """
    # layer-name prefix follows the block name
    def lname(suffix):
        return f"{name}_{suffix}" if name else None

    # 1x1 convolution that reduces the number of channels
    x_short = x
    y = K.layers.Conv2D(filters, 1, strides=stride, padding='same',
                        use_bias=False, name=lname('conv1'))(x)
    y = K.layers.BatchNormalization(name=lname('bn1'))(y)
    y = K.layers.ReLU(name=lname('relu1'))(y)

    # 3x3 convolution on the reduced representation
    y = K.layers.Conv2D(filters, 3, padding='same',
                        use_bias=False, name=lname('conv2'))(y)
    y = K.layers.BatchNormalization(name=lname('bn2'))(y)
    y = K.layers.ReLU(name=lname('relu2'))(y)

    # 1x1 convolution that expands channels by a factor of 4
    y = K.layers.Conv2D(filters * 4, 1, padding='same',
                        use_bias=False, name=lname('conv3'))(y)
    y = K.layers.BatchNormalization(name=lname('bn3'))(y)

    # residual shortcut: identity or 1x1 projection with batch norm
    if downsample:
        x_short = K.layers.Conv2D(filters * 4, 1, strides=stride,
                                  padding='same', use_bias=False,
                                  name=lname('shortcut'))(x_short)
        x_short = K.layers.BatchNormalization(name=lname('shortcut_bn'))(
            x_short)

    # add the shortcut and apply the final activation
    y = K.layers.Add(name=lname('add'))([y, x_short])
    y = K.layers.ReLU(name=lname('out'))(y)
    return y
