# Transfer Learning for Computer Vision

Builds a complete transfer-learning pipeline in Keras — frozen MobileNetV2
feature extraction, a custom classification head, selective unfreezing,
seeded augmentation, and a two-phase Caltech-101 training run — following
the four-case rule of thumb for dataset size vs. source-target similarity.

---

## Learning Objectives

| # | Concept |
|---|---------|
| 1 | What is transfer learning in CNNs? |
| 2 | What is feature extraction vs fine-tuning? |
| 3 | How to choose a pretrained model? |
| 4 | What features do pretrained CNNs learn? |
| 5 | How does dataset size affect transfer learning? |
| 6 | Why are early CNN layers general and later layers task-specific? |
| 7 | How does source-target dataset similarity affect performance? |
| 8 | What are common pretrained CNN architectures? |
| 9 | Which layers should be frozen or unfrozen? |
| 10 | How does feature reuse help small datasets? |
| 11 | Why fine-tune only part of the network? |
| 12 | How does overfitting relate to transfer learning? |
| 13 | How does data augmentation help transfer learning? |

---

## Task-by-Task Reference

### Task 0 — Frozen Feature Extractor (`0-frozen_extractor.py`)

**Challenge:** Turn a heavyweight pretrained classifier into a reusable
feature extractor that cannot be damaged by training.

**Approach:** Load `K.applications.MobileNetV2(weights="imagenet",
include_top=False, input_shape=(224, 224, 3))`, set `trainable = False`,
and pipe its output through `GlobalAveragePooling2D` so each 224×224 image
becomes one 1280-d feature vector. The wrapper is built with
`K.Input(...)` + `base(inputs, training=False)` — the `training=False`
matters even on a frozen base (keeps BatchNorm in inference mode).

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `K.applications.MobileNetV2(include_top=False)` | Pretrained trunk without its 1000-class head |
| `base_m.trainable = False` | Freezes all trunk weights |
| `K.layers.GlobalAveragePooling2D()` | 3D feature map → 1D feature vector |
| `base(inputs, training=False)` | Explicit inference-mode call |

> **Key takeaway:** A frozen extractor is a fixed feature map: anything you
> train on top of it starts from ImageNet-quality features for free.

---

### Task 1 — Classification Head (`1-classification_head.py`)

**Challenge:** Give the frozen features somewhere to go — a head sized for
your classes, not ImageNet's.

**Approach:** Stack `Dense(128, relu)` + `Dense(num_classes, softmax)` on
`base_model.output`, then rebuild the graph with `K.Model(base_model.input,
X)` so the head trains while the trunk stays frozen.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `K.layers.Dense(128, activation="relu")` | Learnable projection over pooled features |
| `Dense(num_classes, activation='softmax')` | Class-probability output layer |
| `K.Model(base_model.input, X)` | Re-wraps an existing graph with new top layers |

> **Key takeaway:** `base_model.output` is a tensor, not a model — you can
> chain layers onto it and re-wrap the whole stack into a new Model.

---

### Task 2 — Unfreezing Layers (`2-unfreeze_top.py`)

**Challenge:** Fine-tune safely: open only the trunk's *last* n layers and
keep everything else frozen — including when the trunk is nested as one
layer inside the full model.

**Approach:** Find the nested base (the first `model.layers` entry that
itself has `.layers`), freeze all of its layers, then set
`trainable = True` only on the final `n_layers`. The cutoff math clamps
negative indices so `n_layers > len(base)` degrades gracefully to
"unfreeze all".

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| Nested-model discovery via `hasattr(layer, "layers")` | Locates the trunk inside the full graph |
| Freeze-then-open pattern | Deterministic control of `layer.trainable` |

> **Key takeaway:** Unfreeze from the top (task-specific layers) down —
> early layers hold generic edges/textures you don't want to destroy.

---

### Task 3 — Data Augmentation (`3-data_aug.py`)

**Challenge:** Synthesize dataset diversity *inside the model* so
augmentation travels with saved weights and runs on the GPU.

**Approach:** A `K.Sequential` of `RandomFlip("horizontal")`,
`RandomRotation(0.15)`, `RandomZoom(0.15)`, `RandomContrast(0.1)`, all
seeded with 42 for reproducibility.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `K.layers.RandomFlip/RandomRotation/RandomZoom/RandomContrast` | In-model, seedable augmentation layers |
| `seed=42` on every layer | Reproducible augmentation streams |

> **Key takeaway:** In-model augmentation regularizes the pretrained
> pipeline without touching the dataset on disk.

---

### Task 4 — Knowledge Transfer: Taming the 101 (`4-transfer_101.py`)

**Challenge:** Bring everything together on Caltech-101 (101 object
classes + background) and reach ≥85% validation accuracy with limited data.

**Approach:** Load folders with `image_dataset_from_directory`
(80/20 split, seeded), preprocess to Xception's [-1, 1] range via a
`Lambda` layer, and train in two phases: frozen-feature head training
first, then partial unfreezing with a lower learning rate. Augmentation is
applied only to the training stream; the run ends by saving
`caltech101_model.h5`.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `K.utils.image_dataset_from_directory` | Labeled dataset straight from folder layout |
| `K.applications.xception.preprocess_input` via `Lambda` | Model-specific input scaling inside the graph |
| Two-phase training (head → fine-tune) | Stable convergence on small datasets |
| `model.save('caltech101_model.h5')` | Ships the trained classifier |

> **Key takeaway:** The winning recipe for small, ImageNet-like data is:
> pretrained trunk + trained head first, then gentle fine-tuning of the top
> layers with augmentation and a reduced learning rate.

---

## Technique Inventory

| Task | New technique summarized | Category |
|------|--------------------------|----------|
| 0 | `MobileNetV2(include_top=False)` + freeze + GAP | Feature Extraction |
| 1 | Dense head on `base_model.output`, re-wrap `K.Model` | Classification Head |
| 2 | Nested freeze-then-open of last n layers | Fine-Tuning |
| 3 | Seeded in-model augmentation layers | Regularization |
| 4 | Folder datasets, xception preprocessing, two-phase training | Training Pipeline |

---

## Resources

- Project resource summaries (18 sources ingested 2026-09-17):
  [`RESOURCES.md`](RESOURCES.md)
- [Keras — Transfer learning and fine-tuning](https://keras.io/guides/transfer_learning/)
- [Keras Applications API](https://keras.io/api/applications/)
- [CS231n — Transfer Learning notes](https://cs231n.github.io/transfer-learning/)
