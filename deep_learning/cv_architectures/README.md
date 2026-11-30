# Computer Vision Architectures

Build CNN architectures in Keras from first principles — generic
convolutional stacks, training loops, the ResNet bottleneck family
(bottleneck block → full ResNet-101), and the MobileNetV1 family
(depthwise separable convolution → backbone → full network) — verified
against exact layer/parameter fingerprints.

---

## Learning Objectives

### Core CNN Concepts

| # | Concept |
|---|---------|
| 1 | What is a 2D convolution and how does it process images? |
| 2 | What are kernels/filters, strides, padding, and dilation? |
| 3 | What is a receptive field and why does it grow with depth? |
| 4 | Feature maps, channels, and pooling (max, average, global) |
| 5 | How do activation functions (ReLU, LeakyReLU, GELU, Swish) affect training and feature extraction? |
| 6 | How does stacking layers increase feature hierarchy? |
| 7 | What does each level of CNN blocks learn? |

### Deep CNN Concepts

| # | Concept |
|---|---------|
| 8 | Residual (skip) connections and identity mapping |
| 9 | Residual blocks for deeper networks and vanishing gradients |
| 10 | What are Bottleneck blocks and 1×1 convolutions? |
| 11 | ResNet variants (ResNet-50, 101, 152) and their block structures |
| 12 | Depthwise separable convolutions and pointwise convolutions |
| 13 | What is a depthwise separable convolution, and why is it computationally efficient? |
| 14 | What is an inverted residual block with linear bottleneck (MobileNetV2)? |
| 15 | How does MobileNetV2 use expansion factors, pointwise convolutions, and residual connections? |
| 16 | EfficientNet's compound scaling strategy (depth, width, resolution) |
| 17 | How do computational cost (FLOPs) and parameter count influence architecture choice? |

---

## Task-by-Task Reference

### Task 0 — Create Convolutional architecture (`0-create_cnn_model.py`)

**Challenge:** Parameterize a whole CNN from four lists so the same builder
covers arbitrary depths and shapes.

**Approach:** `create_cnn_model(input_shape, filters, kernel_sizes,
activations, pooling_type='max')` walks the three parallel lists, adding
Conv → activation → pooling stages, then finishes with a classifier head.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| Parallel list parameters | One builder for many architectures |
| `pooling_type` switch | Max vs. average pooling per spec |

> **Key takeaway:** A CNN builder is just a zip over filter/kernel/activation
> lists plus pooling stages.

---

### Task 1 — Train CNN (`1-train_cnn.py`)

**Challenge:** Wrap compile-and-fit behind a configurable optimizer so
training runs are reproducible and comparable.

**Approach:** `compile_and_train_cnn(model, epochs, batch_size, x_train,
y_train, x_val, y_val, optimizer_name='adam', optimizer_params=None)`
selects the optimizer by name, compiles, and returns the `History`.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| Optimizer factory by name | Swap optimizers without touching training code |
| `model.fit(..., validation_data=...)` | Validation metrics per epoch |

> **Key takeaway:** Keep the training harness generic — the model is the
> variable, the loop is not.

---

### Task 2 — Bottleneck Block (`2-bottleneck_block.py`)

**Challenge:** Implement the ResNet-v1 bottleneck exactly: 1×1 reduce →
3×3 process → 1×1 expand by ×4, with named layers and parameter counts
the checker fingerprints against `model.summary()`.

**Approach:** Three bias-free convolutions each followed by BatchNorm;
ReLU after the first two; shortcut is identity (`downsample=False`) or a
1×1 projection + BatchNorm; final ReLU after the `Add`. Layers are named
`{name}_conv1 … {name}_out` when `name` is given.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `use_bias=False` convs before BN | Bias is absorbed by the BN offset |
| Projection shortcut (1×1 + BN) | Aligns channels/stride for the skip path |
| Deterministic layer naming | Matches checker summary output exactly |

> **Key takeaway:** The bottleneck trades depth for width efficiency: cheap
> 1×1s sandwich the only expensive 3×3.

---

### Task 3 — ResNet-101 (`3-resnet_101.py`)

**Challenge:** Assemble 33 bottleneck blocks into the exact 2015 ResNet-101
configuration (3/4/23/3 blocks) with per-stage downsampling.

**Approach:** Stem: 7×7 conv stride 2 (64 filters) → BN → ReLU → 3×3
max-pool stride 2. Then `make_layer` stacks stages of 64/128/256/512
filters with the first block of each stage projecting (`downsample=True`).
Head: `GlobalAveragePooling2D` → `Dense(num_classes)` named `fc`; model
named `resnet101`.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `make_layer` stage helper | Uniform block stacking with one projection each |
| Stage strides 1/2/2/2 | 224→56→28→14→7 spatial pyramid |
| ~44.65M-parameter fingerprint | Validates the exact 3/4/23/3 layout |

> **Key takeaway:** ResNet-101 is ResNet-50 with deeper stages 3–4 — the
> block never changes, only the repeat counts.

---

### Task 4 — Depthwise Separable Convolution Block (`4-depthwise_separable_conv.py`)

**Challenge:** Split a standard convolution into spatial (depthwise) and
channel (pointwise) passes — the MobileNetV1 building unit.

**Approach:** `DepthwiseConv2D(3, strides=stride)` → BN → ReLU, then
`Conv2D(filters, 1)` → BN → ReLU. Default layer names (the checker's
summary shows Keras auto-names).

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `DepthwiseConv2D` | One filter per input channel (spatial only) |
| Pointwise 1×1 conv | Cross-channel mixing at tiny cost |

> **Key takeaway:** Depthwise-separable convolution cuts computation by an
> order of magnitude versus a dense 3×3 at equal accuracy.

---

### Task 5 — MobileNet Backbone (`5-mobilenet_backbone.py`)

**Challenge:** Recreate the exact MobileNetV1 feature extractor: 13
depthwise-separable stages with strides 1/2 alternating to halve the
spatial grid at stages 2, 4, 6, 12.

**Approach:** Stem `Conv2D(32, 3, strides=2)` + BN + ReLU, then the stage
table `(filters, stride)`: (64,1) (128,2) (128,1) (256,2) (256,1)
(512,2) then five (512,1), (1024,2), (1024,1) — ending at 7×7×1024.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| Stage table (filters, stride) | Compact, auditable architecture spec |
| Width progression 32→1024 | Classic MobileNetV1 channel doubling |

> **Key takeaway:** MobileNetV1's "architecture" is one row of a table —
> keeping it literal is how you pass the fingerprint checks.

---

### Task 6 — MobileNetV1 (`6-mobilenetv1.py`)

**Challenge:** Wrap the backbone into the complete 2017 MobileNetV1 with
its classification head and model name.

**Approach:** Input → `mobilenet_backbone` → `GlobalAveragePooling2D` →
`Dense(num_classes, activation='softmax')`, returned as `Model(...,
name='MobileNetV1')` (≈4.25M parameters with 1000 classes).

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| GAP instead of flatten | Kills spatial dims with zero parameters |
| Softmax head on backbone | Standard classification contract |

> **Key takeaway:** Backbone + GAP + softmax is the universal classifier
> skeleton; the backbone is the only architecture-specific part.

---

## Technique Inventory

| Task | New technique summarized | Category |
|------|--------------------------|----------|
| 0 | Parameterized CNN builder | CNN Basics |
| 1 | Optimizer factory + fit wrapper | Training |
| 2 | Bottleneck block, projection shortcuts | Residual Learning |
| 3 | ResNet-101 stage assembly (3/4/23/3) | Residual Learning |
| 4 | Depthwise + pointwise separable conv | Efficient CNNs |
| 5 | MobileNetV1 backbone stage table | Efficient CNNs |
| 6 | GAP + softmax classifier wrapper | Efficient CNNs |

---

## Resources

- Project resource summaries: [`RESOURCES.md`](RESOURCES.md)
- [Deep Residual Learning for Image Recognition](https://arxiv.org/abs/1512.03385)
- [MobileNets: Efficient Convolutional Neural Networks](https://arxiv.org/abs/1704.04861)
- [Keras applications](https://keras.io/api/applications/)
