#!/usr/bin/env python3
"""Builds the MobileNetV1 feature extraction backbone with Keras.
(Based on 4-depthwise_separable_conv.py)"""
from tensorflow import keras as K
depthwise_separable_conv = __import__(
    '4-depthwise_separable_conv').depthwise_separable_conv


def mobilenet_backbone(inputs):
    """Build the feature extraction backbone of MobileNetV1.

    Arguments:
        inputs: input tensor to the network.

    Returns:
        The output tensor of the MobileNet backbone (before classification).
    """
    # standard 3x3 convolution with stride 2
    x = K.layers.Conv2D(32, 3, strides=2, padding='same',
                        use_bias=False)(inputs)
    x = K.layers.BatchNormalization()(x)
    x = K.layers.ReLU()(x)

    # depthwise separable stages: (pointwise filters, depthwise stride)
    stages = [
        (64, 1), (128, 2), (128, 1),
        (256, 2), (256, 1),
        (512, 2), (512, 1), (512, 1), (512, 1), (512, 1), (512, 1),
        (1024, 2), (1024, 1),
    ]
    for filters, stride in stages:
        x = depthwise_separable_conv(x, filters, stride=stride)
    return x
