# Fine-Tuning Large Language Models

End-to-end DistilBERT fine-tuning on the dair-ai/emotion dataset with the
Hugging Face Trainer: dataset → tokenization → dynamic padding → metrics →
training arguments → training → inference pipeline.

---

## Learning Objectives

| # | Concept |
|---|---------|
| 1 | What is a Transformer model? |
| 2 | What is DistilBERT? |
| 3 | What is text classification? |
| 4 | What is sentiment analysis? |
| 5 | What is Fine-Tuning? |
| 6 | Why is fine-tuning needed? |
| 7 | Why is tokenization required? |
| 8 | What is subword tokenization? |
| 9 | What is the role of attention masks? |
| 10 | Why is truncation used? |
| 11 | What is dynamic padding? |
| 12 | Why do we compute weighted metrics like F1, precision, and recall? |
| 13 | What does a confusion matrix show? |
| 14 | What is a Hugging Face inference pipeline used for? |
| 15 | How can we push a fine-tuned model to the Hugging Face Hub? |

---

## Task-by-Task Reference

---

### Task 0 — Load Dataset (`0-load_dataset.py`)

**Challenge:** Get the Emotion dataset with all three splits in one call,
before any model work starts.

**Approach:** `datasets.load_dataset("dair-ai/emotion")` returns the full
`DatasetDict` — train (16,000), validation (2,000) and test (2,000) —
each with `text` and `label` columns and a 6-class imbalance worth
inspecting first.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `datasets.load_dataset` | One call to a Hub dataset with ready-made splits |
| `DatasetDict` | Dict-like access to `train`/`validation`/`test` |

> **Key takeaway:** Inspect label distribution before training — the
> Emotion dataset is skewed (joy 33%, surprise 3.6%).

---

### Task 1 — Load DistilBERT (`1-load_distilbert.py`)

**Challenge:** Load a pre-trained encoder with a classification head
sized and labeled for a 6-class task.

**Approach:** `AutoTokenizer.from_pretrained` for the fast tokenizer, and
`AutoModelForSequenceClassification.from_pretrained` with `num_labels`,
`id2label`, `label2id` — the fresh head prints the standard "newly
initialized" warning, which is expected.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `AutoTokenizer.from_pretrained` | Correct tokenizer class automatically |
| `AutoModelForSequenceClassification` | Pre-trained body + fresh classification head |
| `id2label` / `label2id` | Human-readable predictions in the config |

> **Key takeaway:** Fine-tuning reuses the encoder and only trains the
> task head (plus the encoder) on your labels.

---

### Task 2 — Tokenize Dataset (`2-tokenize_and_map.py`)

**Challenge:** Tokenize 20,000 texts efficiently with truncation, without
losing the original columns.

**Approach:** A `tokenize(batch)` closure over `tokenizer(batch['text'],
truncation=..., max_length=...)`, applied with `dataset.map(...,
batched=...)` to each split — batching makes the map dramatically faster.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `dataset.map(fn, batched=True)` | Vectorized transformation of every row |
| `truncation=True, max_length=...` | Cap sequence length for the model |

> **Key takeaway:** `map` with `batched=True` is the standard way to
> tokenize a whole dataset without a Python loop.

---

### Task 3 — Dynamic Padding (`3-dynamic_padding.py`)

**Challenge:** Static padding wastes compute on short sentences — pad per
batch instead.

**Approach:** `transformers.DataCollatorWithPadding(tokenizer=tokenizer)`:
each batch is padded only to its longest sequence at collation time.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `DataCollatorWithPadding` | Batch-wise padding + attention masks on the fly |

> **Key takeaway:** Dynamic padding keeps GPU/CPU work proportional to
> real sequence lengths — easy efficiency win.

---

### Task 4 — Evaluation Metrics (`4-compute_metrics.py`)

**Challenge:** Accuracy alone misleads on imbalanced classes — build a
weighted metric bundle the Trainer can log every evaluation.

**Approach:** Argmax the logits, then `sklearn.metrics.accuracy_score`
plus `precision_score`/`recall_score`/`f1_score` with
`average='weighted'`, returned as plain floats in a dict.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `EvalPrediction.predictions/.label_ids` | The Trainer's prediction bundle |
| `average='weighted'` | Class-imbalance-aware precision/recall/F1 |

> **Key takeaway:** Weighted F1 is the checkpoint-selection metric when
> classes are unbalanced.

---

### Task 5 — Training Arguments (`5-configure_training_arguments.py`)

**Challenge:** Express the whole training strategy — evaluation,
checkpointing, best-model selection, Hub publishing — in one config
object.

**Approach:** `transformers.TrainingArguments` with `eval_strategy` and
`save_strategy` on `"epoch"`, `load_best_model_at_end=True`,
`greater_is_better=True`, `metric_for_best_model`, `push_to_hub=True`,
plus the standard hyperparameters.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `eval_strategy="epoch"` / `save_strategy="epoch"` | Evaluate + checkpoint every epoch |
| `load_best_model_at_end` + `greater_is_better` | Keep the best checkpoint by metric |
| `push_to_hub=True` | Publish the fine-tuned model to the Hub |

> **Key takeaway:** TrainingArguments is the single place where the
> training/eval/save/publish lifecycle is defined.

---

### Task 6 — Training Mode (`6-training_mode.py`) — *needs peer review*

**Challenge:** Actually fine-tune the model: train with validation,
evaluate on test, and save model + tokenizer for later inference.

**Approach:** Wire everything into `transformers.Trainer` (model, args,
datasets, `processing_class=tokenizer`, collator, metrics), call
`trainer.train()`, `trainer.save_model(model_save_name)`, then
`trainer.evaluate(eval_dataset=test_dataset)`.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `transformers.Trainer` | The high-level training loop |
| `processing_class=tokenizer` | Lets `save_model` persist the tokenizer too |
| `trainer.evaluate(test_dataset)` | Post-training held-out evaluation |

> **Key takeaway:** The Trainer API turns fine-tuning into four calls:
> build, train, save, evaluate.

---

### Task 7 — Inference Mode (`7-inference_mode.py`)

**Challenge:** Turn the saved fine-tuned checkpoint into a one-line
classifier for new texts.

**Approach:** `transformers.pipeline("text-classification",
model=model_path, tokenizer=model_path, top_k=top_k)` — the folder saved
in task 6 holds both model and tokenizer, and `top_k` controls how many
ranked predictions come back per input.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `pipeline("text-classification", top_k=...)` | Saved checkpoint → ranked emotion predictions |

> **Key takeaway:** Fine-tuning pays off at inference: after training the
> same texts map to sensible emotions with high confidence.

---

## Technique Inventory

| Task | New technique summarized | Category |
|------|--------------------------|----------|
| 0 | `datasets.load_dataset`, `DatasetDict` | Data loading |
| 1 | `AutoTokenizer`, `AutoModelForSequenceClassification` | Model loading |
| 2 | `dataset.map(batched=True)`, truncation | Tokenization |
| 3 | `DataCollatorWithPadding` | Batching |
| 4 | Weighted precision/recall/F1 from `EvalPrediction` | Evaluation |
| 5 | `TrainingArguments` strategies + Hub push | Configuration |
| 6 | `Trainer.train/save_model/evaluate` | Training |
| 7 | `pipeline("text-classification", top_k=)` | Inference |

---

## Resources

- [What are large language models (LLMs)?](https://intranet-dlh.hbtn.io/rltoken/45iRD7AF7jS3J7auyFlYww)
- [What is Hugging Face?](https://intranet-dlh.hbtn.io/rltoken/23BW8ylTeWM13kPkqQoHVQ)
- [Introduction to Hugging Face Transformers](https://intranet-dlh.hbtn.io/rltoken/R7Yzv4koeFYxrNwJxIwl6A)
- [How To Get Started With Hugging Face Models?](https://intranet-dlh.hbtn.io/rltoken/lFH9mW8uVdHBTTLv63emMQ)
- [Sequence Classification Using HF Transformers](https://intranet-dlh.hbtn.io/rltoken/nJ5CP05X3jKk7pmZiZSxfQ)
- [How To Load A Pre-trained Model From Hugging Face?](https://intranet-dlh.hbtn.io/rltoken/zzES01iC6BRyoR2-yurJQg)
- [Text Classification on GLUE](https://intranet-dlh.hbtn.io/rltoken/4qcCzTeSClumusGGzRUpqA)
- [Transformers and its Trainer](https://intranet-dlh.hbtn.io/rltoken/e0AFgFaBnUMJPvPnxjvH8g)
- [F1 Score: A Balanced Metric](https://intranet-dlh.hbtn.io/rltoken/QU6Nw61KA96d8VL27VM-RQ)
- [Micro, Macro & Weighted Averages of F1 Score](https://intranet-dlh.hbtn.io/rltoken/XvQ3IuzQ9UFqMZG98LVdlg)
- [Hugging Face Hub documentation](https://intranet-dlh.hbtn.io/rltoken/TB0RvaCEgG7Y-uLgDhw5kQ)
- [Datasets](https://intranet-dlh.hbtn.io/rltoken/JkPxgnJ5PzoGSxkKJ7928g)
- [Datasets in the Hugging Face Hub](https://intranet-dlh.hbtn.io/rltoken/lW7WQvaCAlmYqBSokDq_Tg)
- [Datasets: dair-ai/emotion](https://intranet-dlh.hbtn.io/rltoken/5pjl7yllhqikFEGcNt1ECA)
- [DistilBERT](https://intranet-dlh.hbtn.io/rltoken/sMzbAb-71oT0oiqeNvQ8Xw)
- [distilbert/distilbert-base-uncased](https://intranet-dlh.hbtn.io/rltoken/c6ZLdm9zBi9TCAW2hge9VA)
- [Tokenizers](https://intranet-dlh.hbtn.io/rltoken/nl2y_N_HkTxqMEI_IQrLHQ)
- [AutoTokenizer](https://intranet-dlh.hbtn.io/rltoken/rxsc_TCaW0rGO5TXdAoR2A)
- [AutoModelForSequenceClassification](https://intranet-dlh.hbtn.io/rltoken/gzDjsAgLfxtiHXkbuWTi-Q)
- [DataCollatorWithPadding](https://intranet-dlh.hbtn.io/rltoken/qFPQ3XoQXJiJV9b-7aoMiA)
- [EvalPrediction](https://intranet-dlh.hbtn.io/rltoken/bRSqj5jgqmJWL9YH69CAmQ)
- [sklearn.metrics: Classification metrics](https://intranet-dlh.hbtn.io/rltoken/_bQwaN6DR-K-ujvdjpA--w)
- [sklearn.metrics: accuracy_score](https://intranet-dlh.hbtn.io/rltoken/RGqRf0Z2neCqMrz2ZBpypA)
- [sklearn.metrics: precision_recall_fscore_support](https://intranet-dlh.hbtn.io/rltoken/sTQ6P6lxhzroCIMkXwwa2g)
- [TrainingArguments](https://intranet-dlh.hbtn.io/rltoken/hMPNNhjMRuqmSirA8MISWQ)
- [Trainer](https://intranet-dlh.hbtn.io/rltoken/IuTkWllfXExj5aE0XVbvuQ)
- [processing_class](https://intranet-dlh.hbtn.io/rltoken/Rq5wj9V5yze5NOyZ2GwH-Q)
- [Sharing pretrained models](https://intranet-dlh.hbtn.io/rltoken/v3yeUqQSOs2XT0CdwpJ0zw)
- [Pipeline](https://intranet-dlh.hbtn.io/rltoken/EwZXc2nayrRQ-cUFGodY7g)
- [Text classification](https://intranet-dlh.hbtn.io/rltoken/MRpdV0UPM6SGyI_P0U1jYQ)
- [Fine-tuning: Introduction](https://intranet-dlh.hbtn.io/rltoken/FJT7fDTQblZzzohE-V3wjw)
- [Fine-tuning: Processing the data](https://intranet-dlh.hbtn.io/rltoken/9gjXvf_qNzHhlFFmyMN4rA)
- [Fine-tuning: Fine-tuning with the Trainer API](https://intranet-dlh.hbtn.io/rltoken/ljpRA7k5WL3WkqFCl21yNA)
- [Fine-tuning: A full training loop](https://intranet-dlh.hbtn.io/rltoken/W-a3VlOImtFx2DBtT53mUA)
- [Fine-tuning: Understanding Learning Curves](https://intranet-dlh.hbtn.io/rltoken/LyIQxKIYv-z9dlgln2S4dQ)
