# Computer Vision Applications

An end-to-end object-detection project on Pascal VOC with Ultralytics
YOLOv8: dataset preparation, YOLO-compatible Albumentations augmentation,
training with four augmentation regimes, hyperparameter tuning, and
inference-threshold grid search.

---

## Learning Objectives

| # | Concept |
|---|---------|
| 1 | What is object detection? |
| 2 | What is a single-shot detector? |
| 3 | What is the YOLO algorithm? |
| 4 | What is IoU and how do you calculate it? |
| 5 | What is non-max suppression? |
| 6 | What are anchor boxes? |
| 7 | What is mAP and how do you calculate it? |
| 8 | What is the difference between object detection and image segmentation? |
| 9 | What are semantic and instance segmentation? |
| 10 | What is a segmentation mask? |
| 11 | How are objects represented in instance segmentation? |
| 12 | What is polygon-based annotation? |
| 13 | What is mask IoU and how is it calculated? |
| 14 | Bounding box mAP vs Segmentation mAP? |
| 15 | How is non-max suppression applied when masks overlap? |
| 16 | When to use object detection vs segmentation? |

---

## Task-by-Task Reference

### Task 0 — Download & Organize (`0-prep_data.py`)

**Challenge:** Get the Pascal VOC segmentation/detection data onto disk in
the folder layout Ultralytics expects.

**Approach:** Download and unpack the dataset, converting annotations into
the YOLO `images/` + `labels/` split with a `data.yaml` describing paths
and class names.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| YOLO dataset layout | `images/{train,val}` + `labels/{train,val}` contract |
| `data.yaml` | Single source of truth for paths and class names |

> **Key takeaway:** A detector is only as good as its label-file layout —
> get the directory contract right before writing any model code.

---

### Task 1 — Basic Transformations (`1-basic_aug.py`)

**Challenge:** Augment images *and* bounding boxes together without
corrupting the label geometry.

**Approach:** `basic_aug(image, bboxes, labels)` applies horizontal flip
(p=0.5), brightness/contrast (p=0.2) and Affine (translate 0.1, scale 0.1,
rotate [-30, 0], p=0.5) through `A.Compose` with `A.BboxParams(format=
"pascal_voc", label_fields=["labels"])`, returning the augmented image,
boxes array and labels.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `A.BboxParams(format="pascal_voc")` | Keeps boxes aligned through pixel transforms |
| `label_fields` | Labels travel with their boxes |

> **Key takeaway:** In detection, augmentation must transform boxes with
> pixels — Albumentations does both in one call.

---

### Task 2 — Albumentations custom Transformations (`2-custom_aug.py`)

**Challenge:** Build a custom, *deterministic* augmentation pipeline:
motion blur plus exactly one distortion, reproducible across runs.

**Approach:** `custom_aug(image, bboxes, labels)` composes
`MotionBlur(blur_limit=5, p=0.9)` with `OneOf([ElasticTransform(alpha=1,
sigma=50), OpticalDistortion(distort_limit=0.05)], p=0.9)` and pins the
stream with `A.Compose(..., seed=42)`. Robust input handling (None/flat
boxes, scalar labels) keeps the contract stable; int labels are restored
after Albumentations' float casting.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `A.OneOf` | Exactly-one-of composition with per-child probabilities |
| `A.Compose(..., seed=42)` | Deterministic reproducibility for checkers |
| Label dtype restoration | Albumentations floats back to ints |

> **Key takeaway:** Reproducibility lives in `Compose(seed=...)` — anything
> else shifts the random stream and breaks byte-exact expectations.

---

### Task 3 — Train & Augment (`3-train_aug.py`)

**Challenge:** One training entry point covering four augmentation regimes
with precise precedence over YOLO's built-in defaults.

**Approach:** `train_with_augmentation(data, model_path, epochs, imgsz,
batch, augmentation, yolo_aug_params, albumentations_transforms, save,
plots, verbose)` builds the `train()` kwargs, then: custom Albumentations
(`augmentations=`) wins outright; else `yolo_aug_params` overlays YOLO
defaults; else `augmentation=False` zeroes every configurable knob
(hsv_*, translate, scale, fliplr, mosaic, erasing, auto_augment). Trains,
then validates so the returned pair carries `.results_dict` metrics.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `train(augmentations=[...])` | Ultralytics hook for custom Albumentations |
| YOLO aug kwargs overlay | Per-parameter override of native defaults |
| Zero-out disable set | "No augmentations" regime per the ultralytics guide |

> **Key takeaway:** Precedence is the contract: Albumentations > explicit
> YOLO params > global flag.

---

### Task 4 — Hyperparameter Tuning (`4-tune_train.py`)

**Challenge:** Systematically search training hyperparameters for the best
detector, not just the first one that works.

**Approach:** `tune_hyperparameters()` drives repeated training runs across
a parameter grid and tracks validation metrics per configuration.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| Training-grid search | Evidence-based hyperparameter choice |

> **Key takeaway:** Tuning is an experiment loop: vary one axis, log
> metrics, keep the winner.

---

### Task 5 — Inference Tuning (`5-tune_inference.py`)

**Challenge:** The trained model is only half the story — confidence and
NMS IoU thresholds decide its deployed precision/recall trade-off.

**Approach:** `inference_tuning(data_yaml, model, conf_list, iou_list,
imgsz)` grid-searches every conf × iou combination via `model.val()`,
returning one `{conf, iou, map50, map50_95}` record per combination.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `model.val(conf=..., iou=...)` | Threshold-aware validation |
| conf × iou grid search | Finds the operating point, not just the weights |

> **Key takeaway:** Deployment quality is a function of (weights,
> conf, iou) — tune all three.

---

## Technique Inventory

| Task | New technique summarized | Category |
|------|--------------------------|----------|
| 0 | YOLO dataset layout + `data.yaml` | Data Prep |
| 1 | `A.Compose` + `BboxParams` box-aware flips/affine | Augmentation |
| 2 | `OneOf` distortions + seeded determinism | Augmentation |
| 3 | Four-regime training kwargs with precedence | Training |
| 4 | Hyperparameter grid search | Tuning |
| 5 | conf/iou threshold grid on `val()` | Tuning |

---

## Resources

- Project resource summaries (24 sources): [`RESOURCES.md`](RESOURCES.md)
- [Ultralytics — Data augmentation guide](https://docs.ultralytics.com/guides/yolo-data-augmentation)
- [Ultralytics — Model training](https://docs.ultralytics.com/modes/train)
- [Ultralytics — Hyperparameter tuning](https://docs.ultralytics.com/guides/hyperparameter-tuning)
