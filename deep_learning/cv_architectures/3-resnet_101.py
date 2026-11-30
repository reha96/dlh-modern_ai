#!/usr/bin/env python3
"""Builds the ResNet-101 architecture with Keras.
(Based on 2-bottleneck_block.py)"""
from tensorflow import keras as K
bottleneck_block = __import__('2-bottleneck_block').bottleneck_block


def make_layer(x, blocks, filters, stride=1, name=None):
    """Stack bottleneck blocks into one residual stage."""
    x = bottleneck_block(x, filters, stride=stride, downsample=True,
                         name=f'{name}_block1')
    for i in range(1, blocks):
        x = bottleneck_block(x, filters, stride=1, downsample=False,
                             name=f'{name}_block{i+1}')
    return x


def build_resnet101(input_shape=(224, 224, 3), num_classes=1000):
    """Build the ResNet-101 architecture.

    Arguments:
        input_shape (tuple): input image shape.
        num_classes (int): number of output classes.

    Returns:
        The Keras model implementing the ResNet-101 architecture.
    """
    inputs = K.Input(shape=input_shape)

    # stem: 7x7 convolution, batch norm, ReLU and max pooling
    x = K.layers.Conv2D(64, 7, strides=2, padding='same',
                        use_bias=False, name='conv1')(inputs)
    x = K.layers.BatchNormalization(name='bn1')(x)
    x = K.layers.ReLU(name='relu1')(x)
    x = K.layers.MaxPooling2D(3, strides=2, padding='same',
                              name='maxpool')(x)

    # residual stages: 3, 4, 23 and 3 blocks
    x = make_layer(x, 3, 64, stride=1, name='layer1')
    x = make_layer(x, 4, 128, stride=2, name='layer2')
    x = make_layer(x, 23, 256, stride=2, name='layer3')
    x = make_layer(x, 3, 512, stride=2, name='layer4')

    # classification head
    x = K.layers.GlobalAveragePooling2D(name='avgpool')(x)
    outputs = K.layers.Dense(num_classes, name='fc')(x)
    return K.Model(inputs, outputs, name='resnet101')
