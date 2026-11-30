#!/usr/bin/env python3
"""Builds the MobileNetV1 architecture with Keras.
(Based on 5-mobilenet_backbone.py)"""
from tensorflow import keras as K
mobilenet_backbone = __import__(
    '5-mobilenet_backbone').mobilenet_backbone


def mobilenet(input_shape=(224, 224, 3), num_classes=1000):
    """Build the MobileNetV1 architecture.

    Arguments:
        input_shape (tuple): input image shape.
        num_classes (int): number of output classes.

    Returns:
        A Keras Model instance representing MobileNetV1.
    """
    inputs = K.Input(shape=input_shape)
    x = mobilenet_backbone(inputs)
    x = K.layers.GlobalAveragePooling2D()(x)
    outputs = K.layers.Dense(num_classes, activation='softmax')(x)
    return K.Model(inputs, outputs, name='MobileNetV1')
