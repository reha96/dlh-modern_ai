# Resources — Large Language Models (LLMs)

Ingested 2026-12-08 from the intranet project page (3601). 45 unique
rltoken links resolved in the authenticated Playwright context; labels
matched destinations ("Masked language modeling" appears twice in the
spec: once as a blog-style explainer and once as the HF docs page).
Summaries are own words, no verbatim longer than one sentence. Status
markers: `summary` = page content reviewed; `gist` = destination
verified but page not fetched.

## Read or watch

- **What are large language models (LLMs)?** (IBM Think)
  https://www.ibm.com/think/topics/large-language-models
  Date: 2026-12-08 · status: gist — vendor-neutral LLM overview:
  transformers, pretraining, and where LLMs are applied.

- **Roadmap to Learning LLMs for Beginners** (Medium)
  https://lekha-bhan88.medium.com/roadmap-to-learning-large-language-models-llms-for-beginners-945ec8dd16e7
  Date: 2026-12-08 · status: gist — ordered study path from Python/NLP
  basics to fine-tuning and deployment.

- **Large Language Models Explained** (NVIDIA glossary)
  https://www.nvidia.com/en-us/glossary/large-language-models/
  Date: 2026-12-08 · status: gist — short definition-first glossary
  entry with the transformer framing.

- **What is LLM (Large Language Model)?** (AWS)
  https://aws.amazon.com/what-is/large-language-model/
  Date: 2026-12-08 · status: gist — how LLMs work (self-supervised
  next-token/masked training) and their limitations.

- **What is Hugging Face?** (IBM Think)
  https://www.ibm.com/think/topics/hugging-face
  Date: 2026-12-08 · status: gist — the Hub/Transformers ecosystem this
  whole project is built on.

- **Mastering Masked Language Models** (Medium)
  https://medium.com/@atharv6f_47401/mastering-masked-language-models-techniques-comparisons-and-best-practices-33cf061a1693
  Date: 2026-12-08 · status: gist — MLM techniques and trade-offs,
  the theory behind Tasks 0–5.

- **Masked language modeling** (Bipin Krishnan's ML recipe book)
  https://bipinkrishnan.github.io/ml-recipe-book/masked_language_modeling.html
  Date: 2026-12-08 · status: gist — recipe-style walkthrough of the
  mask-predict loop.

- **Getting Started with Transformers and Pipelines** (Medium)
  https://medium.com/intro-zero/getting-started-with-transformers-pipelines-and-the-hugging-face-model-hub-4bd743c3f0eb
  Date: 2026-12-08 · status: gist — first contact with the Hub and the
  `pipeline()` abstraction (Tasks 5–8).

- **Hands-On Guide to Hugging Face Pipelines** (Medium)
  https://medium.com/@faizanfaizy7/a-hands-on-guide-to-hugging-face-pipelines-for-machine-learning-and-nlp-bbb2e8147fdd
  Date: 2026-12-08 · status: gist — task-by-task pipeline examples for
  NLP workloads.

- **Introducing RoBERTa Base Model** (Novita AI)
  https://medium.com/@marketing_novita.ai/introducing-roberta-base-model-a-comprehensive-overview-330338afa082
  Date: 2026-12-08 · status: gist — RoBERTa architecture and training
  changes vs BERT.

- **Overview of RoBERTa model** (GeeksforGeeks)
  https://www.geeksforgeeks.org/machine-learning/overview-of-roberta-model/
  Date: 2026-12-08 · status: gist — condensed RoBERTa summary.

- **Tweets sentiment analysis with RoBERTa** (Medium)
  https://medium.com/@monica.rotulo/tweets-sentiment-analysis-with-roberta-1f30cf4e1035
  Date: 2026-12-08 · status: gist — applied RoBERTa classification
  example.

- **Unlocking Language Barriers with Helsinki-NLP** (Medium)
  https://medium.com/@anasdavoodtk1/unlocking-language-barriers-with-helsinki-nlp-translation-models-1fb7a40f9c2d
  Date: 2026-12-08 · status: gist — the opus-mt model family used in
  Task 6, one checkpoint per language pair.

- **Text Generation v/s Text2Text Generation** (Medium)
  https://sharathhebbar.medium.com/text-generation-v-s-text2text-generation-3a2b235ac19b
  Date: 2026-12-08 · status: gist — decoder-only vs encoder-decoder
  generation, why GPT-2 is the former.

- **Scientific text generation with DistilGPT2** (Medium)
  https://medium.com/@ivavrtaric/scientific-text-generation-with-hf-distilgpt2-in-tensorflow-b677f4bef6b6
  Date: 2026-12-08 · status: gist — DistilGPT-2 generation walkthrough
  (Task 7's second model).

- **Vision Transformers (ViT) in Image Recognition** (viso.ai)
  https://viso.ai/deep-learning/vision-transformer-vit/
  Date: 2026-12-08 · status: gist — how ViT splits images into patches
  and classifies with a transformer encoder (Task 8).

- **Vision Transformers (ViT) Tutorial** (DataCamp)
  https://www.datacamp.com/tutorial/vision-transformers
  Date: 2026-12-08 · status: gist — hands-on ViT tutorial.

- **IBM: What are vision language models (VLMs)?**
  https://www.ibm.com/think/topics/vision-language-models
  Date: 2026-12-08 · status: gist — VLM landscape and use cases.

- **NVIDIA: What Are Vision Language Models**
  https://www.nvidia.com/en-us/glossary/vision-language-models/
  Date: 2026-12-08 · status: gist — companion glossary entry.

- **BLIP: Bridging the Gap Between Vision-Language Tasks** (Medium)
  https://medium.com/@kdk199604/blip-bridging-the-gap-between-vision-language-tasks-through-unified-pre-training-9536ea1a1407
  Date: 2026-12-08 · status: gist — BLIP's bootstrapped pretraining
  idea behind Task 9.

- **Understanding BLIP: A Huggingface Model** (GeeksforGeeks)
  https://www.geeksforgeeks.org/artificial-intelligence/understanding-blip-a-huggingface-model/
  Date: 2026-12-08 · status: gist — practical BLIP usage from the
  Transformers library.

## References

- **Hugging Face's LLM Course** — https://huggingface.co/learn/llm-course/chapter0/1 · Date: 2026-12-08 · status: summary — the canonical free course behind the project's task order.
- **Prompt engineering** — https://huggingface.co/docs/transformers/en/tasks/prompting · Date: 2026-12-08 · status: summary — prompting patterns for generative models.
- **Masked language modeling (HF docs)** — https://huggingface.co/docs/transformers/en/tasks/masked_language_modeling · Date: 2026-12-08 · status: summary — the official MLM task page (Tasks 0–5).
- **RoBERTa (HF docs)** — https://huggingface.co/docs/transformers/en/model_doc/roberta · Date: 2026-12-08 · status: summary — model classes incl. RobertaForMaskedLM.
- **FacebookAI/roberta-base** — https://huggingface.co/FacebookAI/roberta-base · Date: 2026-12-08 · status: summary — the checkpoint used in Tasks 0–5.
- **no_grad** — https://docs.pytorch.org/docs/2.15/generated/torch.no_grad.html · Date: 2026-12-08 · status: summary — gradient-disabling context manager (Task 3).
- **Pipeline (HF tutorial)** — https://huggingface.co/docs/transformers/en/pipeline_tutorial · Date: 2026-12-08 · status: summary — pipeline abstraction internals (Tasks 5–8).
- **Pipelines (HF main classes)** — https://huggingface.co/docs/transformers/v4.24.0/en/main_classes/pipelines#transformers.ImageSegmentationPipeline · Date: 2026-12-08 · status: summary — full pipeline class reference.
- **Hugging Face tasks** — https://huggingface.co/tasks · Date: 2026-12-08 · status: summary — task catalog mapping to pipeline names.
- **Helsinki-NLP** — https://huggingface.co/Helsinki-NLP · Date: 2026-12-08 · status: summary — opus-mt model hub org (Task 6).
- **GPT-2 (HF docs)** — https://huggingface.co/docs/transformers/en/model_doc/gpt2 · Date: 2026-12-08 · status: summary — GPT-2 model API (Task 7).
- **openai-community/gpt2** — https://huggingface.co/openai-community/gpt2 · Date: 2026-12-08 · status: summary — the GPT-2 checkpoint.
- **distilbert/distilgpt2** — https://huggingface.co/distilbert/distilgpt2 · Date: 2026-12-08 · status: summary — the DistilGPT-2 checkpoint.
- **Setting pad token id to eos token id** (Stack Overflow) — https://stackoverflow.com/questions/76633368/how-does-one-set-the-pad-token-correctly-not-to-eos-during-fine-tuning-to-avoi · Date: 2026-12-08 · status: gist — why GPT-2 generation borrows EOS as PAD (Task 7).
- **Vision Transformer (ViT)** — https://huggingface.co/docs/transformers/en/model_doc/vit · Date: 2026-12-08 · status: summary — ViT model docs (Task 8).
- **google/vit-base-patch16-224** — https://huggingface.co/google/vit-base-patch16-224 · Date: 2026-12-08 · status: summary — the classification checkpoint.
- **BLIP (HF docs)** — https://huggingface.co/docs/transformers/en/model_doc/blip · Date: 2026-12-08 · status: summary — BlipProcessor/BlipForConditionalGeneration API (Task 9).
- **Salesforce/blip-image-captioning-base** — https://huggingface.co/Salesforce/blip-image-captioning-base · Date: 2026-12-08 · status: summary — the captioning checkpoint.
- **Open-source LLMs for behavioral science** (PMC) — https://pmc.ncbi.nlm.nih.gov/articles/PMC11525391/ · Date: 2026-12-08 · status: gist — academic tutorial on using open LLMs.
- **Preparing Data for LLMs** (LinkedIn Pulse) — https://www.linkedin.com/pulse/demystifying-tokenization-preparing-data-large-models-rany-2nebc/ · Date: 2026-12-08 · status: gist — tokenization as data preparation.
- **Inference in PyTorch** (Medium) — https://medium.com/@whyamit404/inference-in-pytorch-understanding-the-wrappers-and-choosing-the-best-d4f16fbde960 · Date: 2026-12-08 · status: gist — inference wrappers and `no_grad` practice.
- **Optimizing inference** — https://huggingface.co/docs/transformers/main/en/llm_optims · Date: 2026-12-08 · status: summary — quantization/batching options for LLM serving.
- **Understanding Masked Language Modeling as a Pretraining Task** (Medium) — https://medium.com/@eraparihar98/understanding-masked-language-modeling-as-a-pretraining-task-4a887ec61c8d · Date: 2026-12-08 · status: gist — why masking trains bidirectional understanding.
- **A Practical Guide to AutoClass in Hugging Face** (Medium) — https://medium.com/@faizanfaizy7/a-practical-guide-to-using-autoclass-in-hugging-face-b2364171600b · Date: 2026-12-08 · status: gist — AutoClass pattern as an alternative to explicit model classes.

## Required packages

| Package | Version |
|---------|---------|
| torch (CPU-only) | 2.8.0+cpu |
| transformers | 4.56.1 |
| sentence-transformers | 5.1.0 |
| tiktoken | 0.11.0 |
| sentencepiece | 0.2.1 |
| tabulate | 0.9.0 |

Local validation in `llm-venv` matched the checker's expected model
outputs byte-exactly (RoBERTa logits and top-k predictions).

## Potential New Sources

- **Tokenizers: BPE, WordPiece, SentencePiece** (AI Engineering from Scratch, Phase 10)
  https://aiengineeringfromscratch.com/learn/llms-from-scratch/tokenizers
  Date: 2026-12-11 · status: summary — builds subword tokenization from
  scratch in Python (Tasks 1–2).

- **BERT — Masked Language Modeling** (AI Engineering from Scratch, Phase 7)
  https://aiengineeringfromscratch.com/learn/transformers-deep-dive/bert-masked-language-modeling
  Date: 2026-12-11 · status: summary — bidirectional MLM pretraining behind
  RoBERTa fill-mask (Tasks 0–5).

- **GPT — Causal Language Modeling** (AI Engineering from Scratch, Phase 7)
  https://aiengineeringfromscratch.com/learn/transformers-deep-dive/gpt-causal-language-modeling
  Date: 2026-12-11 · status: summary — causal masking and autoregressive
  generation behind GPT-2/DistilGPT2 (Task 7).

- **Vision Transformers (ViT) & Vision-Language Models** (AI Engineering from Scratch, Phase 4)
  https://aiengineeringfromscratch.com/learn/computer-vision/vision-transformers
  https://aiengineeringfromscratch.com/learn/computer-vision/vision-language-models
  Date: 2026-12-11 · status: summary — patch-based ViT classification
  (Task 8) and ViT–MLP–LLM multimodal architectures (Task 9).

- **Prompt Engineering: Techniques & Patterns** (AI Engineering from Scratch, Phase 11)
  https://aiengineeringfromscratch.com/learn/llm-engineering/prompt-engineering
  Date: 2026-12-11 · status: summary — structured prompting patterns and
  practical guidance for steering generative models.

- **RAG: Retrieval-Augmented Generation** (AI Engineering from Scratch, Phase 11)
  https://aiengineeringfromscratch.com/learn/llm-engineering/rag
  Date: 2026-12-11 · status: summary — end-to-end retrieval-augmented
  generation walkthrough bridging LLMs into downstream apps.

- **Hands-On Machine Learning with Scikit-Learn, Keras, and TensorFlow (2nd Ed., 2019) — Aurélien Géron: Ch. 16 (Transformers & Pretrained LMs)**
  https://github.com/ageron/handson-ml2
  Date: 2026-12-15 · status: summary — Chapter 16 (*Natural Language
  Processing with RNNs and Attention*, pp. 549–565) covers `Attention
  Mechanisms`, `Attention Is All You Need: The Transformer Architecture`, and
  `Recent Innovations in Language Models` (ELMo, ULMFiT, GPT, BERT),
  grounding the encoder/decoder Transformer architectures behind Tasks 0–7.

## NotebookLM mirror

- **DS-PT 3601 Large Language Models (LLMs)**
  https://notebook.google.com/notebook/47c38cb9-262c-426a-b190-8a6ab3b8e047
  (ID `47c38cb9-262c-426a-b190-8a6ab3b8e047`) ↔ intranet project **3601**.
  Created 2026-12-08 with the 45 spec sources above plus the project
  `README.md` uploaded as a source (46 sources).
