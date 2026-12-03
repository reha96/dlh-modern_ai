# Enhancing Deep Learning Models

Systematically improves neural-network training on MNIST across three
axes: **optimization** (gradient-descent variants, momentum/Nesterov,
adaptive optimizers, learning-rate schedules), **regularization**
(initializer matching, L2, dropout, early stopping) and **hyperparameter
tuning** with Keras Tuner.

---

## Learning Objectives

| # | Concept |
|---|---------|
| 1 | What are the variants of gradient descent and when does each update? |
| 2 | How do batch size choices change training dynamics? |
| 3 | What is momentum and why does it accelerate SGD? |
| 4 | What is Nesterov accelerated gradient? |
| 5 | How do adaptive optimizers (Adam, RMSprop) differ from SGD? |
| 6 | What is a learning rate schedule and why decay stepwise? |
| 7 | Why should weight initializers match the activation function? |
| 8 | Glorot vs. He initialization — which activations need which? |
| 9 | How does L2 regularization discourage large weights? |
| 10 | How does dropout prevent co-adaptation of neurons? |
| 11 | What is early stopping and why restore the best weights? |
| 12 | What is hyperparameter tuning and what can be searched? |
| 13 | How do Hyperband, Random Search and Bayesian Optimization differ? |

---

## Task-by-Task Reference

### Task 0 — (OPTIMIZATION) Compare Gradient Descent Variants (`0-gradient_descent_variants.py`)

**Challenge:** Encode the three gradient-descent flavors as one contract:
the optimizer is identical, only the update frequency changes.

**Approach:** `train_with_gradient_descent_variant(variant,
learning_rate, x_train, batch_size)` returns `SGD(lr)` plus the matching
batch size: the full dataset for `'batch'`, 1 for `'stochastic'`, the
given `batch_size` for `'mini_batch'`.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| Batch size as the variant switch | Full-batch vs. per-example vs. mini-batch updates |

> **Key takeaway:** The three gradient-descent variants differ *only* in
> how many examples feed one weight update.

---

### Task 1 — (OPTIMIZATION) Momentum-Based SGD Variants (`1-momentum_sgd_variants.py`)

**Challenge:** Turn the SGD knob step by step: plain → momentum →
momentum + Nesterov, driven by the variant name.

**Approach:** `get_optimizer_SGD(name, lr, momentum, nesterov)` returns
`SGD` with momentum and Nesterov switched on per the variant name
(`'SGD'`, `'SGD+Momentum'`, `'SGD+Momentum+Nesterov'`).

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `SGD(momentum=...)` | Accumulates a velocity direction across steps |
| `SGD(nesterov=True)` | Looks ahead along the velocity before correcting |

> **Key takeaway:** Momentum smooths the update direction; Nesterov makes
> that smoothing anticipatory.

---

### Task 2 — (OPTIMIZATION) Adaptive optimizers vs. SGD (`2-adaptive_optimizers.py`)

**Challenge:** One factory for SGD, Adam and RMSprop, each with its own
hyperparameters.

**Approach:** `get_optimizer(name, learning_rate, momentum, beta_1,
beta_2, rho)` dispatches: `sgd` uses `momentum`, `adam` uses `beta_1`/
`beta_2`, `rmsprop` uses `rho` — only the relevant parameters are read.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `Adam(beta_1, beta_2)` | Bias-corrected first + second moment adaptation |
| `RMSprop(rho)` | Per-parameter scaling by recent gradient magnitude |

> **Key takeaway:** Adaptive optimizers learn *per-parameter* step sizes;
> SGD(+momentum) uses one global one.

---

### Task 3 — (OPTIMIZATION) SGD with Learning Rate Schedules (`3-learning_rate_schedule.py`)

**Challenge:** Decay the learning rate stepwise during training — two
schedule families, one contract.

**Approach:** `get_optimizer_SGD_with_schedule(schedule_type, initial_lr,
decay_steps, decay_rate, momentum)` builds `ExponentialDecay` or
`InverseTimeDecay` with `staircase=True` (stepwise decay), feeds the
schedule object in as SGD's `learning_rate`, and returns both.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `ExponentialDecay` / `InverseTimeDecay` | lr shrinks as training progresses |
| `staircase=True` | Stepwise (not smooth) decay |
| Schedule as `learning_rate` | Optimizer consumes a schedule object directly |

> **Key takeaway:** Large steps find the valley, small steps settle in it —
> a schedule gets both.

---

### Task 4 — (REGULARIZATION) Weight Initialization (`4-weight_initialization.py`)

**Challenge:** Match the initializer to the activation to keep layer
variances healthy from step one.

**Approach:** `build_model_initializer_by_activation(input_dim,
hidden_units, activation)` picks `GlorotUniform` for `sigmoid`/`tanh` and
`HeNormal` for `relu`/`leaky_relu`, then stacks hidden Dense → softmax-10.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| Glorot (Xavier) uniform | Variance-preserving for saturating activations |
| He normal | Variance-preserving for ReLU-family activations |

> **Key takeaway:** Bad initialization is a training-speed tax you never
> get back — match Glorot to sigmoid/tanh, He to ReLU.

---

### Task 5 — (REGULARIZATION) L2 Regularization (`5-l2_reg.py`)

**Challenge:** Penalize large weights across a deep stack.

**Approach:** `build_model_with_L2_regularization(input_dim, hidden_units,
n_layers, lambda_l2)` adds `n_layers` × (Dense + ReLU +
`kernel_regularizer=l2(lambda_l2)`) and a softmax output.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `K.regularizers.l2(lambda_l2)` | Adds λ·‖w‖² to the loss |

> **Key takeaway:** L2 shrinks weights smoothly — an old-weight penalty
> that acts like extra noise tolerance.

---

### Task 6 — (REGULARIZATION) Dropout (`6-dropout.py`)

**Challenge:** Regularize activations, not weights — at the input and
after every hidden layer.

**Approach:** `build_model_with_dropout(input_dim, hidden_units, n_layers,
dropout_rate_input, dropout_rate_hidden)`: Input → Dropout(input rate) →
n_layers × (Dense + ReLU + Dropout(hidden rate)) → softmax-10.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `K.layers.Dropout` | Randomly zeroes activations during training |
| Input vs. hidden dropout | Noise on features and on learned codes |

> **Key takeaway:** Dropout forces redundancy — no single neuron can
> become a crutch.

---

### Task 7 — (REGULARIZATION) Early Stopping (`7-early_stopping.py`)

**Challenge:** Stop at the *best* epoch, not the last one.

**Approach:** `get_early_stopping_callback(patience, monitor='val_loss',
verbose=1)` returns `EarlyStopping(monitor, patience, verbose,
restore_best_weights=True)`.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `EarlyStopping(patience=...)` | Halt after `patience` stagnant epochs |
| `restore_best_weights=True` | Roll back to the best checkpoint |

> **Key takeaway:** The patience window is forgiven overfitting;
> `restore_best_weights` undoes it.

---

### Task 8 — (HYPERPARAMETER TUNING) Build a Model to be Tuned (`8-build_model_to_be_tuned.py`)

**Challenge:** Wrap a model *builder* around a Keras Tuner search space:
tunable depth, width, activation and learning rate.

**Approach:** `build_model(hp)` registers the space in order —
`num_layers` Int(1, 2), `units` Int(4, 12, step 4), `activation`
Choice(relu, sigmoid), `learning_rate` Choice(1e-2, 1e-3) — builds the
matching Sequential stack, and compiles with `Adam(hp learning rate)`,
`categorical_crossentropy`, `accuracy`.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `hp.Int` / `hp.Choice` | Declarative search-space registration |
| Tunable `build_model(hp)` | The hypermodel pattern for Keras Tuner |

> **Key takeaway:** A tunable model is an ordinary model whose
> hyperparameters come from `hp` instead of literals.

---

### Task 9 — (HYPERPARAMETER TUNING) Initiate the Tuner (`9-initiate_tuner.py`)

**Challenge:** One constructor call for three tuner algorithms, with only
`import keras_tuner` allowed.

**Approach:** `initiate_tuner(tuner_type, build_model, seed,
hyperband_iterations, max_trials, objective)` builds `Hyperband`
(`hyperband_iterations`), `RandomSearch` or `BayesianOptimization`
(`max_trials`), all seeded and `overwrite=True`.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `keras_tuner.Hyperband` | Successive-halving budget allocation |
| `keras_tuner.RandomSearch` | Baseline stochastic exploration |
| `keras_tuner.BayesianOptimization` | Model-guided exploration |

> **Key takeaway:** The tuner is just the search strategy; the search
> space lives in `build_model(hp)`. *(Review-gated project tail.)*

---

### Task 10 — (HYPERPARAMETER TUNING) Search the Best Model and Hyperparameters (`10-search.py`)

**Challenge:** Run the search and hand back the winning configuration.

**Approach:** `search_and_return_best_model(tuner, x_train, y_train,
epochs, validation_split, verbose=0)` calls `tuner.search(...)` and
returns `tuner.get_best_hyperparameters(num_trials=1)[0]` — the
`HyperParameters` object of the best trial.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `tuner.search` | The optimization loop over trials |
| `get_best_hyperparameters` | The winning configuration as data |

> **Key takeaway:** Tuning output is a *configuration* — the model is
> rebuilt from it whenever you need it. *(Review-gated task.)*

---

## Technique Inventory

| Task | New technique summarized | Category |
|------|--------------------------|----------|
| 0 | Batch size as GD-variant switch | Optimization |
| 1 | Momentum + Nesterov SGD | Optimization |
| 2 | Adam/RMSprop factory | Optimization |
| 3 | Stepwise lr schedules (`staircase`) | Optimization |
| 4 | Glorot/He initializer matching | Regularization |
| 5 | `kernel_regularizer=l2` | Regularization |
| 6 | Input + hidden dropout | Regularization |
| 7 | `EarlyStopping` + best-weight restore | Regularization |
| 8 | `hp.Int`/`hp.Choice` hypermodel | Tuning |
| 9 | Hyperband/Random/Bayesian tuners | Tuning |
| 10 | `tuner.search` + best hyperparameters | Tuning |

---

## Resources

- Project resource summaries: [`RESOURCES.md`](RESOURCES.md)
- [Keras Tuner documentation](https://keras.io/keras_tuner/)
- [Keras — Learning rate schedules](https://keras.io/api/optimizers/learning_rate_schedules/)
- [Keras — Regularizers](https://keras.io/api/regularizers/)
