# Resources — Introduction to Deep Learning with Keras

Ingested 2026-11-30 from the intranet project page (3507). All 24
rltoken links resolved in the authenticated Playwright context; labels
matched destinations (no mismatches to flag). Summaries are own words, no
verbatim longer than one sentence. Status markers: `summary` = page
content reviewed; `gist` = destination verified but page not fetched.

## Read or watch

- **MIT Introduction to Deep Learning | 6.S191** (lecture 1 video)
  https://www.youtube.com/watch?v=alfdI7S6wCY&list=PLtBw6njQRU-rwp5__7C0oIVt26ZgjG9NI&index=2
  Date: 2026-11-30 · status: gist — course opener: the deep-learning
  revolution, neurons → layers → optimization, and where Keras fits.

- **1: Introduction to Neural Networks and Deep Learning; Training Deep
  NNs** (video)
  https://www.youtube.com/watch?v=kyQ0CRkYhy4
  Date: 2026-11-30 · status: gist — lecture building from perceptrons to
  multilayer nets, backpropagation and the practicalities of training.

- **MIT Introduction to Deep Learning Slides** (L1 PDF)
  https://introtodeeplearning.com/slides/6S191_MIT_DeepLearning_L1.pdf
  Date: 2026-11-30 · status: gist — the slide deck behind the lecture:
  optimization, regularization and modern practice.

- **What is deep learning?** (IBM Think)
  https://www.ibm.com/think/topics/deep-learning
  Date: 2026-11-30 · status: gist — definition, neural-net basics, and
  deep learning vs. classical ML positioning.

- **Introduction to deep learning** (Carpentries Lab)
  https://carpentries-lab.github.io/deep-learning-intro/1-introduction.html
  Date: 2026-11-30 · status: gist — lesson 1 of a hands-on intro course:
  what neural nets learn and why labeled data matters.

- **Neural Networks and Introduction to Deep Learning** (Wikistat PDF)
  https://www.math.univ-toulouse.fr/~besse/Wikistat/pdf/st-m-hdstat-rnn-deep-learning.pdf
  Date: 2026-11-30 · status: gist — lecture-notes style coverage of
  network fundamentals and training theory.

- **Using neural nets to recognize handwritten digits** (Nielsen book)
  https://neuralnetworksanddeeplearning.com/
  Date: 2026-11-30 · status: gist — the classic MNIST chapter: sigmoid
  neurons, gradient descent and backprop by hand — the theory under the
  project's models.

- **Python Deep Learning Frameworks** (Northwestern RCD docs)
  https://rcdsdocs.it.northwestern.edu/guides/python/python-deep-learning.html
  Date: 2026-11-30 · status: gist — practical comparison of the Python DL
  ecosystem and how to run each on a cluster.

- **Introduction to TensorFlow, PyTorch, JAX, and Keras**
  (Deep Learning with Python, ch. 3)
  https://deeplearningwithpython.io/chapters/chapter03_introduction-to-ml-frameworks/#introduction-to-keras
  Date: 2026-11-30 · status: gist — Chollet's framework tour and Keras'
  place in the stack.

- **Classification by a neural network using Keras** (Carpentries Lab)
  https://carpentries-lab.github.io/deep-learning-intro/2-keras.html
  Date: 2026-11-30 · status: gist — lesson 2: full Keras classification
  loop on tabular data — closely mirrors Tasks 0–4.

- **Introduction to Keras** (Kitchell tutorial)
  https://kitchell.github.io/DeepLearningTutorial/2introtokeras.html
  Date: 2026-11-30 · status: gist — compact Keras start: Sequential
  models, compile/fit basics.

- **Other Useful Functions in Keras** (Kitchell tutorial)
  https://kitchell.github.io/DeepLearningTutorial/6otherkerasfunctions.html
  Date: 2026-11-30 · status: gist — saving/loading, callbacks and other
  utility APIs (Tasks 5–9 territory).

## References

- **Keras** — https://keras.io/ · Date: 2026-11-30 · status: summary — docs home.
- **Introducing Keras 3.0** — https://keras.io/keras_3/ · Date: 2026-11-30 · status: summary — multi-backend Keras 3 overview (the checker's runtime).
- **Keras 3 API documentation** — https://keras.io/api/ · Date: 2026-11-30 · status: summary — full API index.
- **The Sequential model** — https://keras.io/guides/sequential_model/ · Date: 2026-11-30 · status: summary — Tasks 0 & 8's guide.
- **The Functional API** — https://keras.io/guides/functional_api/ · Date: 2026-11-30 · status: summary — Task 1's guide.
- **Training & evaluation with the built-in methods** — https://keras.io/guides/training_with_built_in_methods/ · Date: 2026-11-30 · status: summary — `fit`/`evaluate`/`predict` (Tasks 3, 4, 7).
- **Keras layers** — https://keras.io/api/layers/ · Date: 2026-11-30 · status: summary — Dense and friends.
- **Callbacks** — https://keras.io/api/callbacks/ · Date: 2026-11-30 · status: summary — TensorBoard callback (Task 9).
- **Optimizers** — https://keras.io/api/optimizers/ · Date: 2026-11-30 · status: summary — SGD (Task 2).
- **Metrics** — https://keras.io/api/metrics/ · Date: 2026-11-30 · status: summary — accuracy monitoring (Task 2).
- **Losses** — https://keras.io/api/losses/ · Date: 2026-11-30 · status: summary — cross-entropy choices (Task 2).
- **Keras Code examples** — https://keras.io/examples/ · Date: 2026-11-30 · status: summary — runnable examples gallery.

## Potential New Sources

- **Activation Functions — Oddly Satisfying Deep Learning from Scratch (2.1)**
  https://pythonandml.github.io/dlbook/content/multilayer_perceptrons/activation.html
  Date: 2026-12-11 · status: summary — Linear, Sigmoid, Tanh, ReLU, PReLU, and
  Softmax explained with plots, derivatives, and Python implementations.

- **Numerical example Forward and Back pass — Oddly Satisfying Deep Learning from Scratch (2.12)**
  https://pythonandml.github.io/dlbook/content/multilayer_perceptrons/numerical_example_forward_backward_propagation.html
  Date: 2026-12-11 · status: summary — concrete step-by-step numerical
  walkthrough of forward prop, loss, backpropagation, and weight updates
  verified in Python.

- **MLP model using Tensorflow - Keras — Oddly Satisfying Deep Learning from Scratch (2.16)**
  https://pythonandml.github.io/dlbook/content/multilayer_perceptrons/mlp_keras.html
  Date: 2026-12-11 · status: summary — compact end-to-end `tf.keras` MLP build
  covering preprocessing, Sequential architecture, compile, fit, and
  evaluation (Tasks 0–4 companion).

- **The Perceptron & Multi-Layer Networks** (AI Engineering from Scratch, Phase 3)
  https://aiengineeringfromscratch.com/learn/deep-learning-core/the-perceptron
  https://aiengineeringfromscratch.com/learn/deep-learning-core/multi-layer-networks
  Date: 2026-12-11 · status: summary — builds single neurons and stacked
  forward passes from scratch in runnable Python to ground Keras's `Dense`
  layers.

- **Backpropagation from Scratch** (AI Engineering from Scratch, Phase 3)
  https://aiengineeringfromscratch.com/learn/deep-learning-core/backpropagation
  Date: 2026-12-11 · status: summary — interactive Python derivation of the
  chain-rule backward pass behind `model.fit()`.

- **Debugging Neural Networks** (AI Engineering from Scratch, Phase 3)
  https://aiengineeringfromscratch.com/learn/deep-learning-core/debugging-neural-networks
  Date: 2026-12-11 · status: summary — practical checklist for catching
  silent training failures (shapes, loss scaling, overfitting a single batch).

- **Hands-On Machine Learning with Scikit-Learn, Keras, and TensorFlow (2nd Ed., 2019) — Aurélien Géron: Ch. 10**
  https://github.com/ageron/handson-ml2
  Date: 2026-12-15 · status: summary — Chapter 10 (*Introduction to Artificial
  Neural Networks with Keras*, pp. 279–327) covers `The Perceptron`, `The
  Multilayer Perceptron and Backpropagation`, `Building an Image Classifier
  Using the Sequential API`, `Building Complex Models Using the Functional
  API`, `Saving and Restoring a Model`, `Using Callbacks`, and `Using
  TensorBoard for Visualization`—mirroring Tasks 0–9 directly.

## NotebookLM mirror

- **DS-PT 3507 Intro Deep Learning with Keras**
  https://notebook.google.com/notebook/217cc499-43bb-4222-bab4-508d17f00736
  (ID `217cc499-43bb-4222-bab4-508d17f00736`) ↔ intranet project **3507**.
  Notebook pre-existed (2026-10-15, 27 sources = the 24 links above under
  their real titles + project spec upload + MNIST-dataset page + Feynman
  extra); verified 2026-11-30, no top-up needed.
