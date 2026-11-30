#!/usr/bin/env python3
"""Train YOLOv8 with custom Albumentations and validate it."""
from ultralytics import YOLO


def train_with_augmentation(data, model_path="yolov8n.pt", epochs=100,
                            imgsz=640, batch=16, augmentation=False,
                            yolo_aug_params=None,
                            albumentations_transforms=None, save=False,
                            plots=False, verbose=False):
    """Train a YOLO model using data augmentation.

    Arguments:
        data (str): path to the dataset YAML file.
        model_path (str): pre-trained weights or model configuration.
        epochs (int): number of training epochs.
        imgsz (int or tuple): input image size for training.
        batch (int): batch size for training.
        augmentation (bool): global flag to enable/disable augmentation.
        yolo_aug_params (dict): YOLO native augmentation overrides.
        albumentations_transforms (list): custom Albumentations
            transforms, applied instead of YOLO's built-ins.
        save (bool): save training checkpoints and final model.
        plots (bool): generate and save training plots.
        verbose (bool): display detailed training progress.

    Returns:
        Tuple of (trained yolo model, full training output).
    """
    train_kwargs = {
        "data": data,
        "epochs": epochs,
        "imgsz": imgsz,
        "batch": batch,
        "save": save,
        "plots": plots,
        "verbose": verbose,
    }
    if albumentations_transforms is not None:
        # custom Albumentations take precedence over YOLO built-ins
        train_kwargs["augmentations"] = albumentations_transforms
    elif yolo_aug_params:
        # native YOLO augmentation parameters override the defaults
        train_kwargs.update(yolo_aug_params)
    elif augmentation is False:
        # global switch off: disable every configurable augmentation
        train_kwargs.update({
            "hsv_h": 0.0,
            "hsv_s": 0.0,
            "hsv_v": 0.0,
            "translate": 0.0,
            "scale": 0.0,
            "fliplr": 0.0,
            "mosaic": 0.0,
            "erasing": 0.0,
            "auto_augment": None,
        })

    model = YOLO(model_path)
    model.train(**train_kwargs)
    results = model.val(data=data, imgsz=imgsz, verbose=verbose)
    return model, results
