# Introduction to Deep Learning with Keras

The complete Keras workflow on MNIST: build shallow and deep networks with
the Sequential and functional APIs, compile, train, evaluate, predict,
persist models and weights, and log experiments to TensorBoard.

---

## Learning Objectives

| # | Concept |
|---|---------|
| 1 | What is Keras? |
| 2 | What is TensorFlow? |
| 3 | What is a model? |
| 4 | What is a shallow neural network? |
| 5 | What defines a deep neural network? |
| 6 | What is the Sequential model in Keras? |
| 7 | What is the functional API in Keras? |
| 8 | When should you use a Sequential model vs. a functional model? |
| 9 | What does compiling a model in Keras do? |
| 10 | How do you train a model in Keras? |
| 11 | How do you choose the right loss function and optimizer? |
| 12 | How can you monitor performance during training? |
| 13 | How do you assess the performance of a trained model? |
| 14 | How do you make predictions on new data using a trained model? |
| 15 | How do you save an entire Keras model? |
| 16 | How do you save only the weights of a model? |
| 17 | What is TensorBoard and what is it used for? |

---

## Task-by-Task Reference

### Task 0 — Build Model using Sequential (`0-sequential.py`)

**Challenge:** Express a classifier as a layer stack — hidden sigmoid
layer, softmax output for 10 classes.

**Approach:** `build_model(input_dim, neurons_h)` adds
`Dense(neurons_h, 'sigmoid')` and `Dense(10, 'softmax')` to a
`keras.Sequential()`, letting the first layer infer its input shape.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `keras.Sequential()` | Linear stack of layers |
| `Dense` + sigmoid/softmax | Hidden nonlinearity and class probabilities |

> **Key takeaway:** Sequential is the shortest path from "list of layers"
> to a trainable model.

---

### Task 1 — Build Model using another alternative (`1-functional.py`)

**Challenge:** The same network *without* Sequential — the functional API.

**Approach:** Start from `keras.Input(shape=(input_dim,))`, chain the two
Dense layers as function calls, and wrap everything in `keras.Model`.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `keras.Input` | Explicit input tensor |
| `keras.Model(inputs, outputs)` | Graph-style model construction |

> **Key takeaway:** The functional API treats layers as functions — needed
> whenever the graph isn't a straight line.

---

### Task 2 — Compile Model (`2-compile.py`)

**Challenge:** Configure training: optimizer, loss and metrics in one call.

**Approach:** `compile_model(model, learning_rate=0.01)` calls
`model.compile(optimizer=SGD(lr), loss="binary_crossentropy",
metrics=["accuracy"])`.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `keras.optimizers.SGD` | Plain gradient descent with explicit lr |
| `model.compile` | Binds loss/optimizer/metrics before `fit` |

> **Key takeaway:** Compile is the model's training contract — loss
> answers "what to minimize", metrics answer "what to watch".

---

### Task 3 — Train Model (`3-train.py`)

**Challenge:** Run the training loop and surface per-epoch progress.

**Approach:** `train_model(model, X, Y, epochs, verbose=1)` delegates to
`model.fit(X, Y, epochs=epochs, verbose=verbose)`.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `model.fit` | The whole training loop in one call |

> **Key takeaway:** `fit` owns batching, shuffling and the epoch loop —
> everything the learner needs is data + epochs.

---

### Task 4 — Evaluate Model (`4-evaluate.py`)

**Challenge:** Score a trained model on held-out data and return the
numbers as a tuple.

**Approach:** `evaluate_model(model, X, Y, verbose=0)` runs
`model.evaluate` and returns `(loss, accuracy)`.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `model.evaluate` | Loss/metrics on unseen data |

> **Key takeaway:** Evaluate answers "does it generalize?" — never judge a
> model on its training loss alone.

---

### Task 5 — Save and Load Model (`5-save_load_model.py`)

**Challenge:** Persist *everything* — architecture, weights and optimizer
state — and get back an equally trainable model.

**Approach:** `save_model(model, filepath)` → `model.save(filepath)`
(`.keras` native format); `load_model(filepath)` →
`keras.models.load_model(filepath)`.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `model.save` (`.keras`) | Single-file full-model serialization |
| `keras.models.load_model` | Rebuild + restore, optimizer included |

> **Key takeaway:** Saving the whole model resumes training exactly where
> you left off; saving weights alone doesn't.

---

### Task 6 — Save and Load Model Weights (`6-save_load_weights.py`)

**Challenge:** The lightweight alternative — weights only, loaded into a
freshly built architecture.

**Approach:** `save_model_weights(model, filepath)` →
`model.save_weights(filepath)`; `load_model_weights(model, filepath)` →
`model.load_weights(filepath)`.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `save_weights` / `load_weights` | Architecture-independent weight transfer |

> **Key takeaway:** Weights-only files are ideal when the architecture
> lives in code — smaller files, same predictions.

---

### Task 7 — Generate Predictions (`7-predict.py`)

**Challenge:** Turn softmax outputs into class labels, with only
`import tensorflow as tf` allowed.

**Approach:** `predict(model, X, verbose=0)` runs `model.predict` and
returns `tf.argmax(predictions, axis=1)` — the predicted label tensor.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `tf.argmax(..., axis=1)` | Probabilities → class labels |

> **Key takeaway:** A classifier's "prediction" is the argmax of its
> probability vector.

---

### Task 8 — Build a Deep Neural Network (`8-deep_nn_model.py`)

**Challenge:** Generalize Task 0 to arbitrary depth.

**Approach:** `build_deep_model(input_dim, hidden_layers)` adds one ReLU
Dense per entry of `hidden_layers` (e.g. `[16, 8, 4]`), topped by the
softmax-10 output.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| Layer-list-driven depth | One builder for any network depth |
| ReLU hidden activations | The default for deep stacks |

> **Key takeaway:** Depth is just a loop over layer widths — the output
> contract stays fixed.

---

### Task 9 — Getting started with TensorBoard (`9-tensorboard.py`)

**Challenge:** Log training curves *and* weight/activation histograms into
a timestamped directory, with only `from tensorflow import keras` and
`import datetime` allowed.

**Approach:** `log_to_tensorboard(log_dir, model, X, Y, epochs, verbose=1)`
creates `keras.callbacks.TensorBoard(log_dir=log_dir + "/" +
YYYYMMDD-HHMMSS, histogram_freq=1)` and trains with it as a callback.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `keras.callbacks.TensorBoard` | Live loss/accuracy + histogram dashboards |
| `histogram_freq=1` | Per-epoch weight/activation distributions |
| Timestamped log dirs | Side-by-side experiment comparison |

> **Key takeaway:** Experiments are only comparable when each run owns its
> own log directory. *(Review-gated task.)*

---

## Technique Inventory

| Task | New technique summarized | Category |
|------|--------------------------|----------|
| 0 | `Sequential` + Dense sigmoid/softmax | Model Building |
| 1 | Functional API `Input`/`Model` | Model Building |
| 2 | `compile` with SGD + binary cross-entropy | Training Setup |
| 3 | `model.fit` | Training |
| 4 | `model.evaluate` → (loss, accuracy) | Evaluation |
| 5 | Full-model `save`/`load_model` | Persistence |
| 6 | `save_weights`/`load_weights` | Persistence |
| 7 | `tf.argmax` predictions | Inference |
| 8 | Depth-parameterized ReLU stack | Model Building |
| 9 | TensorBoard callback + timestamp dirs | Experiment Tracking |

---

## Resources

- [Keras — Sequential model](https://keras.io/guides/sequential_model/)
- [Keras — Functional API](https://keras.io/guides/functional_api/)
- [Keras — Save and load models](https://keras.io/guides/saving_and_serializing/)
- [Keras — TensorBoard callback](https://keras.io/api/callbacks/tensorboard/)
