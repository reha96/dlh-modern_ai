# Large Language Models (LLMs)

Hands-on tour of Hugging Face Transformers: from RoBERTa masked-language
modelling primitives to one-line pipelines for translation, text
generation, image classification and BLIP image captioning.

---

## Learning Objectives

| # | Concept |
|---|---------|
| 1 | What is a Large Language Model (LLM)? |
| 2 | How do LLMs learn to understand and generate language? |
| 3 | What are the main uses of LLMs in real-world applications? |
| 4 | How are LLMs used in chatbots and virtual assistants? |
| 5 | How can LLMs help with tasks like summarization or translation? |
| 6 | What role do tokens play in how LLMs process text? |
| 7 | What are embeddings, and how do they help LLMs understand meaning? |
| 8 | What factors affect the accuracy and performance of an LLM? |
| 9 | What are some ethical concerns or risks when using LLMs? |
| 10 | How can LLMs be adapted or fine-tuned for specific domains? |

---

## Task-by-Task Reference

---

### Task 0 — Load MLM (`0-load_mlm.py`)

**Challenge:** Load a pre-trained RoBERTa so it is immediately usable for
masked-language-model inference — no training, no fine-tuning.

**Approach:** `transformers.RobertaForMaskedLM.from_pretrained(model_name)`
then `model.eval()` to switch off dropout so predictions are deterministic.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `RobertaForMaskedLM.from_pretrained` | Pull the MLM head + pre-trained weights in one call |
| `model.eval()` | Inference mode: deterministic outputs |

> **Key takeaway:** `from_pretrained` + `eval()` is the universal "give me
> a ready model" pattern in Transformers.

---

### Task 1 — Tokenization (`1-tokenization.py`)

**Challenge:** Feed raw text to RoBERTa as tensors while keeping a handle
on the tokenizer needed to interpret the outputs later.

**Approach:** Load `RobertaTokenizer` for the model, call it with
`padding=True, return_tensors="pt"`, and return `(tokenizer, inputs)`.
Handles one sentence or a batch list.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `RobertaTokenizer.from_pretrained` | Model-matched vocabulary (slow tokenizer, exact types) |
| `return_tensors="pt"` | Token IDs as PyTorch tensors, ready for the model |
| `padding=True` | Batch inputs to equal length with `<pad>` + attention mask |

> **Key takeaway:** The tokenizer is part of the model contract — always
> load the one the checkpoint was trained with.

---

### Task 2 — Mask Index (`2-get_mask_index.py`)

**Challenge:** Locate every `<mask>` placeholder in the token sequence so
the logits can be extracted exactly there — and fail loudly if none exists.

**Approach:** Scan `inputs["input_ids"][0]` for `tokenizer.mask_token_id`
positions; raise `ValueError("No <mask> token found in the input!")` when
the list is empty.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `tokenizer.mask_token_id` | The numeric ID the model reserves for masks |
| Guard `ValueError` | A maskless input has nothing to predict — fail early |

> **Key takeaway:** Positions, not strings, drive MLM: find the mask IDs
> before the forward pass.

---

### Task 3 — Mask Logits (`3-compute_mask_logits.py`)

**Challenge:** Get the model's raw vocabulary scores at each mask position
without accidentally building a computation graph.

**Approach:** One `model(**inputs)` forward pass inside `torch.no_grad()`,
then slice `logits[0, index]` for each mask index into a list of
vectors (one score per vocabulary token).

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `torch.no_grad()` | Inference-only: no autograd graph, less memory |
| `logits[0, index]` | The vocabulary-score vector at one masked position |

> **Key takeaway:** MLM output is a score per vocabulary token at each
> mask — the argmax is the prediction.

---

### Task 4 — Decode Predictions (`4-decode_mask_predictions.py`)

**Challenge:** Turn raw logits indices into readable token strings — the
full vocabulary, one string per id, for every mask.

**Approach:** For each mask's logits, decode every id in
`range(len(logits))` with `tokenizer.decode([token_id])` and strip the
marker spaces RoBERTa uses (`" improve"` → `"improve"`), producing
`list[list[str]]` indexed by vocabulary id.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `tokenizer.decode([token_id])` | ID → human-readable token string |
| Full-vocab decode list | Lets `argmax`/`topk` indices index straight into words |

> **Key takeaway:** Keep a decode table indexed by vocab id and top-k
> selection becomes a simple list lookup.

---

### Task 5 — Fill Mask Pipeline (`5-fill_mask.py`)

**Challenge:** Replace the five manual MLM steps with a single reusable
high-level interface that returns ranked predictions.

**Approach:** `transformers.pipeline("fill-mask", model=model_name,
top_k=top_k)` — the pipeline chains tokenize → model → decode internally.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `transformers.pipeline("fill-mask", top_k=...)` | The whole MLM chain in one object |

> **Key takeaway:** Tasks 0–4 teach what the pipeline does for free —
> reach for the pipeline in real code.

---

### Task 6 — Translation (`6-translate_text.py`)

**Challenge:** Build a translation interface that works both for
dedicated language-pair models and multilingual ones needing explicit
language codes.

**Approach:** `transformers.pipeline("translation", ...)`: pass
`src_lang`/`tgt_lang` only when provided (m2m100-style multilingual
models need them; Helsinki-NLP opus-mt models know their pair).

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `pipeline("translation", src_lang=, tgt_lang=)` | Language routing for multilingual checkpoints |
| `framework="pt"` | Pin the backend for consistent behavior |

> **Key takeaway:** The model card dictates the arguments — pair-specific
> models hide the languages, multilingual ones expose them.

---

### Task 7 — Text Generation (`7-text_generator.py`)

**Challenge:** Generate continuation text with explicit control over
sampling and repetition — and fix GPT-2's missing pad token.

**Approach:** Build a `pipeline("text-generation")`, set
`generation_config.pad_token_id = tokenizer.eos_token_id` (GPT-2 has no
pad token), then call it with `max_new_tokens`, `temperature`,
`repetition_penalty`, `no_repeat_ngram_size`.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `pad_token_id = eos_token_id` | Batched generation needs a pad; EOS is the accepted stand-in |
| `temperature` / `repetition_penalty` / `no_repeat_ngram_size` | The three classic decoding-control knobs |

> **Key takeaway:** Decoding parameters shape output more than the model
> itself — tune them before switching models.

---

### Task 8 — Image Classification (`8-image_classifier.py`)

**Challenge:** Apply the Transformers pipeline pattern to computer
vision — classify an image with a Vision Transformer.

**Approach:** `transformers.pipeline("image-classification", model=model)`
returns the top labels with scores; the pipeline handles resizing and
normalization from a file path.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `pipeline("image-classification")` | Image → ranked labels with scores |
| ViT (`google/vit-base-patch16-224`) | Transformer encoder over image patches |

> **Key takeaway:** The pipeline abstraction is modality-agnostic — text
> and vision share the same call shape.

---

### Task 9 — Image Captioning (`9-image_captioner.py`)

**Challenge:** Generate free-form text describing an image with a
vision-language model (BLIP) — manual processor/model/generate steps.

**Approach:** Load `BlipProcessor` + `BlipForConditionalGeneration`,
force RGB on the image (PNG alpha channels), `processor(images=...,
return_tensors="pt")`, `blip.generate(**inputs, max_new_tokens=...)`,
then `processor.decode(output[0], skip_special_tokens=True)`.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `BlipProcessor` / `BlipForConditionalGeneration` | The VLM pair: image prep + caption generation |
| `.convert("RGB")` | Guard against RGBA PNGs breaking the processor |
| `skip_special_tokens=True` | Readable captions without `[SEP]` noise |

> **Key takeaway:** VLMs are seq2seq models over image+text inputs —
> generate + decode, same as language models.

---

## Technique Inventory

| Task | New technique summarized | Category |
|------|--------------------------|----------|
| 0 | `from_pretrained`, `model.eval()` | Model loading |
| 1 | `RobertaTokenizer`, `return_tensors="pt"` | Tokenization |
| 2 | `mask_token_id` scanning + guard error | MLM plumbing |
| 3 | `torch.no_grad()` forward pass, logit slicing | Inference |
| 4 | `tokenizer.decode`, full-vocab decode table | Decoding |
| 5 | `pipeline("fill-mask", top_k=...)` | Pipelines |
| 6 | `pipeline("translation", src_lang/tgt_lang)` | Pipelines |
| 7 | `pad_token_id=eos_token_id`, decoding knobs | Generation |
| 8 | `pipeline("image-classification")`, ViT | Vision |
| 9 | BLIP processor/model/generate/decode | Vision-Language |

---

## Resources

- [What are large language models (LLMs)?](https://intranet-dlh.hbtn.io/rltoken/8QfFC5g602MyweGx4YklrA)
- [Roadmap to Learning LLMs for Beginners](https://intranet-dlh.hbtn.io/rltoken/v4mluqwjHUmq83dqSuZohA)
- [Large Language Models Explained](https://intranet-dlh.hbtn.io/rltoken/P8Bw9_2AOVqUJ1PCyrv2KQ)
- [What is LLM (Large Language Model)?](https://intranet-dlh.hbtn.io/rltoken/ZBbgLqjQR4ZShCoxUO5R0Q)
- [What is Hugging Face?](https://intranet-dlh.hbtn.io/rltoken/FZHoYA4ofpDDh-ajQxp6jQ)
- [Mastering Masked Language Models](https://intranet-dlh.hbtn.io/rltoken/-51-aGCZSklIFwMUIOxrgQ)
- [Masked language modeling](https://intranet-dlh.hbtn.io/rltoken/-7unTbHz9OhvWUIWN7jBeg)
- [Getting Started with Transformers and Pipelines](https://intranet-dlh.hbtn.io/rltoken/52fITk5IMbtcDXfCOHcOew)
- [Hands-On Guide to Hugging Face Pipelines](https://intranet-dlh.hbtn.io/rltoken/Hjd3YOi3W4esn305WDqrNg)
- [Introducing RoBERTa Base Model](https://intranet-dlh.hbtn.io/rltoken/rQvv7_v3xzteKHSdSYCTsQ)
- [Overview of RoBERTa model](https://intranet-dlh.hbtn.io/rltoken/QDJpIZp9alU-_5BmeFchLw)
- [Tweets sentiment analysis with RoBERTa](https://intranet-dlh.hbtn.io/rltoken/Waq-RAAIca7R5smLjJkA2g)
- [Unlocking Language Barriers with Helsinki-NLP](https://intranet-dlh.hbtn.io/rltoken/f6003hLeYKrm8m7kKxBnFg)
- [Text Generation v/s Text2Text Generation](https://intranet-dlh.hbtn.io/rltoken/CNQGYFPT533qEk9Fcl5dGQ)
- [Scientific text generation with DistilGPT2](https://intranet-dlh.hbtn.io/rltoken/EJuoIXUqJ9k2yrdfyFtSpw)
- [Vision Transformers (ViT) in Image Recognition](https://intranet-dlh.hbtn.io/rltoken/ujMzqAk4-AoX9cS8qSJo0A)
- [Vision Transformers (ViT) Tutorial](https://intranet-dlh.hbtn.io/rltoken/hhrFIO6DNzUnqS2jJ3h58g)
- [IBM: What are vision language models (VLMs)?](https://intranet-dlh.hbtn.io/rltoken/WYT-h7RgVXsliqGidWzanw)
- [NVIDIA: What Are Vision Language Models](https://intranet-dlh.hbtn.io/rltoken/H-s_G-rJvbsXPiUwpIsxaw)
- [BLIP: Bridging the Gap Between Vision-Language Tasks](https://intranet-dlh.hbtn.io/rltoken/a1HSoz-t8CleU9y2cBlymQ)
- [Understanding BLIP: A Huggingface Model](https://intranet-dlh.hbtn.io/rltoken/TU07E9XHMGLT96baUGOsDw)
- [Hugging Face's LLM Course](https://intranet-dlh.hbtn.io/rltoken/BFmKC296SmegERiUMLs1Zg)
- [Prompt engineering](https://intranet-dlh.hbtn.io/rltoken/P6kaXdhGVKh_h1mXdUnVQg)
- [Masked language modeling (HF docs)](https://intranet-dlh.hbtn.io/rltoken/dA9nCQ5xRawwmJrqA7QIRg)
- [RoBERTa (HF docs)](https://intranet-dlh.hbtn.io/rltoken/zF3nkp-UuJgCZom6xBun-g)
- [FacebookAI/roberta-base](https://intranet-dlh.hbtn.io/rltoken/KRRatiCEByaRx-AI0nZxPw)
- [no_grad](https://intranet-dlh.hbtn.io/rltoken/UWj2PrzOurDWr0WDibGomg)
- [Pipeline (HF docs)](https://intranet-dlh.hbtn.io/rltoken/MpV12LERQDPcOjGa4mYQEw)
- [Pipelines (HF main classes)](https://intranet-dlh.hbtn.io/rltoken/UsVwGF6KbH9-Z6YF1pb0pg)
- [Hugging Face tasks home](https://intranet-dlh.hbtn.io/rltoken/ybdnPmS55rUBh1vc2fQvJQ)
- [Helsinki-NLP](https://intranet-dlh.hbtn.io/rltoken/BENEG4K0NnJRuQSaq2CIZg)
- [GPT-2](https://intranet-dlh.hbtn.io/rltoken/Jut-F4raFB_3Tlg67fpO1Q)
- [openai-community/gpt2](https://intranet-dlh.hbtn.io/rltoken/Xf-D7qjBmSNYi05ED-E1QA)
- [distilbert/distilgpt2](https://intranet-dlh.hbtn.io/rltoken/NvKTUKEo7AaEsBVxn6Fuag)
- [Setting pad token id to eos token id](https://intranet-dlh.hbtn.io/rltoken/c56YR_0ljxzxotda1aoPAw)
- [Vision Transformer (ViT)](https://intranet-dlh.hbtn.io/rltoken/laRbc7dDHsbnFuxQwGtqJg)
- [google/vit-base-patch16-224](https://intranet-dlh.hbtn.io/rltoken/C7aEZbfz2l50_jgpY1oi1Q)
- [BLIP (HF docs)](https://intranet-dlh.hbtn.io/rltoken/EBCXPoQgkR_t0hl0gonNyg)
- [Salesforce/blip-image-captioning-base](https://intranet-dlh.hbtn.io/rltoken/ccQkOnob3sVXgwvl-ljp2A)
- [Open-source LLMs for behavioral science](https://intranet-dlh.hbtn.io/rltoken/A1BMMqsMha6tZLjmiEvCJw)
- [Preparing Data for LLMs](https://intranet-dlh.hbtn.io/rltoken/Z6oGiziFKA4z05dRwpLL2A)
- [Inference in PyTorch](https://intranet-dlh.hbtn.io/rltoken/c30AYDTlRseqLX0ySNFHwA)
- [Optimizing inference](https://intranet-dlh.hbtn.io/rltoken/E2haM5EiudmdtoPayerlqQ)
- [Understanding Masked Language Modeling as a Pretraining Task](https://intranet-dlh.hbtn.io/rltoken/FAlwijfB4bA327sb65GgmQ)
- [A Practical Guide to AutoClass in Hugging Face](https://intranet-dlh.hbtn.io/rltoken/tEuVZlSG3mBjyF-1k2MBCA)
