# Resources — Fine-Tuning Large Language Models

Ingested 2026-12-09 from the intranet project page (3689). All rltoken
links resolved in the authenticated Playwright context; labels matched
destinations. Summaries are own words, no verbatim longer than one
sentence. Status markers: `summary` = page content reviewed; `gist` =
destination verified but page not fetched.

## Read or watch

- **What are large language models (LLMs)?** (IBM Think)
  https://www.ibm.com/think/topics/large-language-models
  Date: 2026-12-09 · status: gist — LLM overview shared with the LLMs
  project background reading.

- **What is Hugging Face?** (IBM Think)
  https://www.ibm.com/think/topics/hugging-face
  Date: 2026-12-09 · status: gist — the Hub/Transformers ecosystem this
  project fine-tunes models in.

- **Introduction to Hugging Face Transformers** (GeeksforGeeks)
  https://www.geeksforgeeks.org/artificial-intelligence/introduction-to-hugging-face-transformers/
  Date: 2026-12-09 · status: gist — library tour: pipelines, tokenizers,
  model classes.

- **How To Get Started With Hugging Face Models?** (C# Corner)
  https://www.c-sharpcorner.com/article/how-to-get-started-with-hugging-face-models
  Date: 2026-12-09 · status: gist — first steps loading models from the
  Hub (Task 1).

- **Sequence Classification Using HF Transformers** (C# Corner)
  https://www.c-sharpcorner.com/article/sequence-classification-using-hugging-face-transformers-library
  Date: 2026-12-09 · status: gist — sequence-classification workflow the
  project follows end to end.

- **How To Load A Pre-trained Model From Hugging Face?** (C# Corner)
  https://www.c-sharpcorner.com/article/how-to-load-a-pre-trained-model-from-hugging-face
  Date: 2026-12-09 · status: gist — `from_pretrained` patterns.

- **Text Classification on GLUE** (HF notebooks, Colab)
  https://colab.research.google.com/github/huggingface/notebooks/blob/master/examples/text_classification.ipynb
  Date: 2026-12-09 · status: gist — the official fine-tuning notebook
  this project's task order mirrors.

- **Transformers and its Trainer** (Medium)
  https://dbrpl.medium.com/transformers-and-its-trainer-249508929241
  Date: 2026-12-09 · status: gist — Trainer API walkthrough (Tasks 5–6).

- **F1 Score: A Balanced Metric** (DataCamp)
  https://www.datacamp.com/tutorial/f1-score
  Date: 2026-12-09 · status: gist — why F1 balances precision and recall.

- **Micro, Macro & Weighted Averages of F1 Score** (TDS)
  https://towardsdatascience.com/micro-macro-weighted-averages-of-f1-score-clearly-explained-b603420b292f/
  Date: 2026-12-09 · status: gist — the averaging modes, incl. the
  weighted one used in Task 4.

## References

- **Hugging Face Hub documentation** — https://huggingface.co/docs/hub/en/index · Date: 2026-12-09 · status: summary — model/dataset publishing (Task 6 push).
- **Datasets** — https://huggingface.co/docs/datasets/en/index · Date: 2026-12-09 · status: summary — the `datasets` library used in Task 0.
- **Datasets in the HF Hub** — https://huggingface.co/docs/hub/datasets · Date: 2026-12-09 · status: summary — Hub dataset hosting.
- **dair-ai/emotion** — https://huggingface.co/datasets/dair-ai/emotion · Date: 2026-12-09 · status: summary — the 6-class emotion dataset (Task 0).
- **DistilBERT** — https://huggingface.co/docs/transformers/v5.0.0rc0/en/model_doc/distilbert · Date: 2026-12-09 · status: summary — DistilBertForSequenceClassification docs (Task 1).
- **distilbert-base-uncased** — https://huggingface.co/distilbert/distilbert-base-uncased · Date: 2026-12-09 · status: summary — the checkpoint fine-tuned here.
- **Tokenizers (fast tokenizers)** — https://huggingface.co/docs/transformers/en/fast_tokenizers · Date: 2026-12-09 · status: summary — subword tokenization internals (Task 2).
- **AutoTokenizer** — https://huggingface.co/docs/transformers/en/model_doc/auto#transformers.AutoTokenizer · Date: 2026-12-09 · status: summary — the auto tokenizer class (Task 1).
- **AutoModelForSequenceClassification** — https://huggingface.co/docs/transformers/en/model_doc/auto#transformers.AutoModelForSequenceClassification · Date: 2026-12-09 · status: summary — classification-head loading (Task 1).
- **DataCollatorWithPadding** — https://huggingface.co/docs/transformers/en/main_classes/data_collator#transformers.DataCollatorWithPadding · Date: 2026-12-09 · status: summary — dynamic padding (Task 3).
- **EvalPrediction** — https://huggingface.co/docs/transformers/en/internal/trainer_utils#transformers.EvalPrediction · Date: 2026-12-09 · status: summary — the metrics input object (Task 4).
- **sklearn classification metrics** — https://scikit-learn.org/stable/api/sklearn.metrics.html#classification-metrics · Date: 2026-12-09 · status: summary — metric catalog (Task 4).
- **sklearn.metrics.accuracy_score** — https://scikit-learn.org/stable/modules/generated/sklearn.metrics.accuracy_score.html · Date: 2026-12-09 · status: summary — accuracy API.
- **sklearn.metrics.precision_recall_fscore_support** — https://scikit-learn.org/stable/modules/generated/sklearn.metrics.precision_recall_fscore_support.html · Date: 2026-12-09 · status: summary — weighted precision/recall/F1 (Task 4).
- **TrainingArguments** — https://huggingface.co/docs/transformers/en/main_classes/trainer#transformers.TrainingArguments · Date: 2026-12-09 · status: summary — the config object built in Task 5.
- **Trainer** — https://huggingface.co/docs/transformers/en/main_classes/trainer#transformers.Trainer · Date: 2026-12-09 · status: summary — train/save/evaluate API (Task 6).
- **Trainer.processing_class** — https://huggingface.co/docs/transformers/en/main_classes/trainer#transformers.Trainer.processing_class · Date: 2026-12-09 · status: summary — why the tokenizer is saved with the model (Task 6).
- **Sharing pretrained models** — https://huggingface.co/docs/course/en/chapter4/3 · Date: 2026-12-09 · status: summary — pushing fine-tuned models to the Hub.
- **Pipeline** — https://huggingface.co/docs/transformers/en/pipeline_tutorial · Date: 2026-12-09 · status: summary — inference pipelines (Task 7).
- **Text classification task guide** — https://huggingface.co/docs/transformers/en/tasks/sequence_classification · Date: 2026-12-09 · status: summary — the official task walkthrough.
- **Fine-tuning: Introduction** — https://huggingface.co/learn/llm-course/en/chapter3/1 · Date: 2026-12-09 · status: summary — HF course chapter 3 opener.
- **Fine-tuning: Processing the data** — https://huggingface.co/learn/llm-course/en/chapter3/2 · Date: 2026-12-09 · status: summary — Dataset.map tokenization (Task 2).
- **Fine-tuning: Fine-tuning with the Trainer API** — https://huggingface.co/learn/llm-course/en/chapter3/3 · Date: 2026-12-09 · status: summary — Trainer-based fine-tuning (Task 6).
- **Fine-tuning: A full training loop** — https://huggingface.co/learn/llm-course/en/chapter3/4 · Date: 2026-12-09 · status: summary — the manual loop behind the Trainer.
- **Fine-tuning: Understanding Learning Curves** — https://huggingface.co/learn/llm-course/en/chapter3/5 · Date: 2026-12-09 · status: summary — reading training/eval curves.

## Required packages

| Package | Version |
|---------|---------|
| torch (CPU-only) | 2.8.0+cpu |
| transformers | 4.56.1 |
| datasets | 4.0.0 |
| accelerate | 1.12.0 |
| sentence-transformers | 5.1.0 |
| tiktoken | 0.11.0 |
| sentencepiece | 0.2.1 |
| tabulate | 0.9.0 |

Local validation in `llm-venv` matched the checker's expected output
byte-exactly for tasks 0–5 (dataset stats, tokenizer/model configs,
tokenized examples, collator shapes, metrics dict, TrainingArguments
fields).

## Potential New Sources

- **Instruction Tuning — SFT** (AI Engineering from Scratch, Phase 10)
  https://aiengineeringfromscratch.com/learn/llms-from-scratch/instruction-tuning-sft
  Date: 2026-12-11 · status: summary — supervised fine-tuning mechanics
  (dataset formatting, loss masking, training loop) behind Tasks 5–6.

- **Fine-Tuning with LoRA & QLoRA** (AI Engineering from Scratch, Phase 11)
  https://aiengineeringfromscratch.com/learn/llm-engineering/fine-tuning-lora
  Date: 2026-12-11 · status: summary — low-rank adaptation (`W + BA`), VRAM
  budgets vs. full fine-tuning, and 4-bit QLoRA with runnable Python code.

- **DPO — Direct Preference Optimization** (AI Engineering from Scratch, Phase 10)
  https://aiengineeringfromscratch.com/learn/llms-from-scratch/dpo
  Date: 2026-12-11 · status: summary — modern preference alignment without a
  separate reward model or PPO loop, contrasting with RLHF.

## NotebookLM mirror

- **DS-PT 3689 Fine-Tuning Large Language Models**
  https://notebook.google.com/notebook/421e0358-74f9-4ab0-b137-01810d7a8346
  (ID `421e0358-74f9-4ab0-b137-01810d7a8346`) ↔ intranet project **3689**.
  Created 2026-12-09 with the 32 unique spec source URLs (35 links, 3
  shared base pages dedupe) plus the project `README.md` uploaded as a
  source (33 sources).
