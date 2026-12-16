# Resources — Enhancing Deep Learning Models

Ingested 2026-12-03 from the intranet project page (3508). 20 unique
rltoken links resolved in the authenticated Playwright context (the
theaiedge newsletter is linked twice: "6 Common Hyperparameter
Optimization Techniques" and "Bayesian optimization"). Labels matched
destinations otherwise. Summaries are own words, no verbatim longer than
one sentence. Status markers: `summary` = page content reviewed; `gist` =
destination verified but page not fetched.

## Read or watch

- **Intro to optimization in deep learning: Gradient Descent**
  (DigitalOcean tutorial)
  https://www.digitalocean.com/community/tutorials/intro-to-optimization-in-deep-learning-gradient-descent
  Date: 2026-12-03 · status: gist — gradient descent from the loss
  surface down: batch vs. stochastic vs. mini-batch updates and learning
  rate choice — the ground for Task 0.

- **Optimizers in Deep Learning: A Detailed Guide** (Analytics Vidhya)
  https://www.analyticsvidhya.com/blog/2021/10/a-comprehensive-guide-on-deep-learning-optimizers/
  Date: 2026-12-03 · status: gist — SGD/momentum/Adam/RMSprop side by
  side with update rules and practical guidance (Tasks 1–2).

- **Deep Learning Optimization Algorithms** (Ruder's overview)
  https://www.ruder.io/optimizing-gradient-descent/
  Date: 2026-12-03 · status: gist — the canonical visual tour of SGD →
  momentum → Nesterov → Adam → RMSprop update equations.

- **Optimization for Training Deep Models** (Deep Learning book, ch. 8)
  https://www.deeplearningbook.org/contents/optimization.html
  Date: 2026-12-03 · status: gist — Goodfellow et al. chapter on how
  optimization differs between batch and stochastic regimes, and how
  learning-rate schedules behave.

- **Regularization in Neural Networks** (Pinecone learn)
  https://www.pinecone.io/learn/regularization-in-neural-networks/
  Date: 2026-12-03 · status: gist — L1/L2, dropout and early stopping
  explained by their effect on the loss surface.

- **Regularization in Deep Learning with Python Code** (AV)
  https://www.analyticsvidhya.com/blog/2018/04/fundamentals-deep-learning-regularization-techniques/
  Date: 2026-12-03 · status: gist — code-first regularization techniques
  with implementation sketches.

- **Regularization for Deep Learning** (Deep Learning book, ch. 7)
  https://www.deeplearningbook.org/contents/regularization.html
  Date: 2026-12-03 · status: gist — the theory chapter behind Tasks 5–7:
  parameter penalties, noise/dropout and early stopping as
  capacity-control strategies.

- **Understanding Hyperparameter Tuning** (FasterCapital)
  https://fastercapital.com/topics/understanding-hyperparameter-tuning.html
  Date: 2026-12-03 · status: gist — what to tune, search costs, and
  validation-based model selection.

- **6 Common Hyperparameter Optimization Techniques** / **Bayesian
  optimization** (The AI Edge newsletter — one link, two labels)
  https://newsletter.theaiedge.io/p/the-aiedge-algorithms-for-hyperparameter
  Date: 2026-12-03 · status: gist — grid/random/Bayesian/Hyperband-style
  strategies compared, with the Bayesian optimization loop in detail.

- **Keras Tuner for Hyperparameter Optimization** (GeeksforGeeks)
  https://www.geeksforgeeks.org/deep-learning/keras-tuner-for-hyperparameter-optimization/
  Date: 2026-12-03 · status: gist — hands-on Keras Tuner walkthrough:
  define `hp` space, pick a tuner, run `search` (Tasks 8–10).

- **KerasTuner** (official docs)
  https://keras.io/keras_tuner/
  Date: 2026-12-03 · status: summary — library home for the tuning tasks.

## References

- **Optimizers** — https://keras.io/api/optimizers/ · Date: 2026-12-03 · status: summary — SGD/Adam/RMSprop APIs (Tasks 0–2).
- **Learning rate schedules API** — https://keras.io/api/optimizers/learning_rate_schedules/ · Date: 2026-12-03 · status: summary — ExponentialDecay/InverseTimeDecay incl. `staircase` (Task 3).
- **Layer weight initializers** — https://keras.io/api/layers/initializers/ · Date: 2026-12-03 · status: summary — Glorot/He initializers (Task 4).
- **Layer weight regularizers** — https://keras.io/api/layers/regularizers/ · Date: 2026-12-03 · status: summary — `l2` regularizer (Task 5).
- **Regularization layers** — https://keras.io/api/layers/regularization_layers/ · Date: 2026-12-03 · status: summary — Dropout layer (Task 6).
- **Callbacks API** — https://keras.io/api/callbacks/ · Date: 2026-12-03 · status: summary — EarlyStopping with `restore_best_weights` (Task 7).
- **Getting started with KerasTuner** — https://keras.io/keras_tuner/getting_started/ · Date: 2026-12-03 · status: summary — the hypermodel pattern (Task 8).
- **HyperParameters** — https://keras.io/keras_tuner/api/hyperparameters/ · Date: 2026-12-03 · status: summary — `hp.Int`/`hp.Choice` registration (Task 8).
- **The Tuner classes in KerasTuner** — https://keras.io/keras_tuner/api/tuners/ · Date: 2026-12-03 · status: summary — Hyperband/RandomSearch/BayesianOptimization (Task 9).

## Potential New Sources

- **Gradient Descent — Oddly Satisfying Deep Learning from Scratch (2.8)**
  https://pythonandml.github.io/dlbook/content/multilayer_perceptrons/gradient_descent.html
  Date: 2026-12-11 · status: summary — concise side-by-side equations for
  mini-batch GD, momentum, RMSProp, Adam, and learning rate decay (Tasks 0–3).

- **Regularization — Oddly Satisfying Deep Learning from Scratch (2.9)**
  https://pythonandml.github.io/dlbook/content/multilayer_perceptrons/regularization.html
  Date: 2026-12-11 · status: summary — bias–variance diagnostics and L2
  regularization cost/gradient mechanics (Task 5).

- **Dropout regularization — Oddly Satisfying Deep Learning from Scratch (2.10)**
  https://pythonandml.github.io/dlbook/content/multilayer_perceptrons/dropout.html
  Date: 2026-12-11 · status: summary — forward and backward mechanics of
  inverted dropout with short Python snippets (Task 6).

- **Batch Normalization — Oddly Satisfying Deep Learning from Scratch (2.11)**
  https://pythonandml.github.io/dlbook/content/multilayer_perceptrons/batch_normalization.html
  Date: 2026-12-11 · status: summary — forward normalization, learnable scale
  and shift (`γ`, `β`), and full backward pass with runnable Python code.

- **Optimizers: SGD, Momentum, Adam, AdamW** (AI Engineering from Scratch, Phase 3)
  https://aiengineeringfromscratch.com/learn/deep-learning-core/optimizers
  Date: 2026-12-11 · status: summary — runnable Python implementations
  comparing SGD, Momentum, RMSProp, Adam, and AdamW (Tasks 0–2).

- **Learning Rate Schedules & Warmup** (AI Engineering from Scratch, Phase 3)
  https://aiengineeringfromscratch.com/learn/deep-learning-core/learning-rate-schedules
  Date: 2026-12-11 · status: summary — step, exponential, cosine, and warmup
  schedules with runnable Python plots (Task 3).

- **Regularization: Dropout, Weight Decay, BatchNorm** (AI Engineering from Scratch, Phase 3)
  https://aiengineeringfromscratch.com/learn/deep-learning-core/regularization
  Date: 2026-12-11 · status: summary — hands-on Python comparison of weight
  decay, inverted dropout, and batch normalization (Tasks 5–6).

- **Hyperparameter Tuning** (AI Engineering from Scratch, Phase 2)
  https://aiengineeringfromscratch.com/learn/ml-fundamentals/hyperparameter-tuning
  Date: 2026-12-11 · status: summary — grid, random, and Bayesian search
  strategies complementing KerasTuner (Tasks 8–10).

- **Hands-On Machine Learning with Scikit-Learn, Keras, and TensorFlow (2nd Ed., 2019) — Aurélien Géron: Ch. 10 & Ch. 11**
  https://github.com/ageron/handson-ml2
  Date: 2026-12-15 · status: summary — Chapter 10 covers `Fine-Tuning Neural
  Network Hyperparameters` (pp. 320–327, Tasks 8–10); Chapter 11 (*Training
  Deep Neural Networks*, pp. 331–373) covers `Glorot and He Initialization`
  (Task 4), `Batch Normalization`, `Faster Optimizers` (Momentum, Nesterov,
  RMSProp, Adam, Tasks 0–2), `Learning Rate Scheduling` (Task 3), and
  `Avoiding Overfitting Through Regularization` (ℓ1/ℓ2, Dropout, Early
  Stopping, Tasks 5–7).

## NotebookLM mirror

- **DS-PT 3508 Enhancing Deep Learning Models**
  https://notebook.google.com/notebook/70ebb1f6-cf26-49cc-b6ef-fd95d85922d2
  (ID `70ebb1f6-cf26-49cc-b6ef-fd95d85922d2`) ↔ intranet project **3508**.
  Notebook pre-existed (2026-10-22, 21 independently curated sources:
  Coursera C2 videos, regularization papers, Keras layer pages). Verified
  2026-12-03 and topped up with the 17 missing spec links above — 38
  sources.
