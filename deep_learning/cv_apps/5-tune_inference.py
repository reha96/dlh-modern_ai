#!/usr/bin/env python3
"""Grid-search inference conf/iou thresholds with YOLOv8 validation."""
from ultralytics import YOLO


def inference_tuning(data_yaml, model, conf_list=[0.25, 0.3, 0.35, 0.4,
                                                  0.45, 0.5],
                     iou_list=[0.4, 0.45, 0.5, 0.55, 0.6, 0.65], imgsz=640):
    """Sweep conf x iou thresholds and score each combo with val().

    Arguments:
        data_yaml (str): dataset YAML used as data= for model.val().
        model (str or YOLO): trained model weights or YOLO model object.
        conf_list (list): confidence thresholds to test.
        iou_list (list): IoU thresholds for NMS to test.
        imgsz (int): image size for inference.

    Returns:
        List of dictionaries, one per tested combination, with the keys
        conf, iou, map50 and map50_95.
    """
    if isinstance(model, str):
        model = YOLO(model)
    results = []
    for conf in conf_list:
        for iou in iou_list:
            metrics = model.val(data=data_yaml, conf=conf, iou=iou,
                                imgsz=imgsz, verbose=False)
            results.append({
                "conf": conf,
                "iou": iou,
                "map50": metrics.box.map50,
                "map50_95": metrics.box.map,
            })
    return results
