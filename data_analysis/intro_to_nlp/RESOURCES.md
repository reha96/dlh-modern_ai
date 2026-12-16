# Resources — Introduction to NLP

Ingested 2026-12-08 from the intranet project page (3603). 22 unique
rltoken links resolved in the authenticated Playwright context; labels
matched destinations. Summaries are own words, no verbatim longer than
one sentence. Status markers: `summary` = page content reviewed;
`gist` = destination verified but page not fetched.

## Read or watch

- **Text Preprocessing in Python** (Analytics Vidhya)
  https://www.analyticsvidhya.com/blog/2021/06/text-preprocessing-in-nlp-with-python-codes/
  Date: 2026-12-08 · status: gist — end-to-end cleaning walkthrough
  (lowercasing, noise removal, normalization) mirroring Task 1's pass
  ordering.

- **NLTK Tokenization Tutorial** (Guru99)
  https://www.guru99.com/tokenize-words-sentences-nltk.html
  Date: 2026-12-08 · status: gist — `word_tokenize`/`sent_tokenize`
  basics and the punkt data dependency (Task 2).

- **Stemming vs Lemmatization** (DataCamp)
  https://www.datacamp.com/tutorial/stemming-lemmatization-python
  Date: 2026-12-08 · status: gist — when to stem (speed) vs lemmatize
  (linguistic correctness), with NLTK code for both (Task 5).

- **Understanding N-grams** (Towards Data Science)
  https://towardsdatascience.com/understanding-word-n-grams-and-n-gram-probability-in-natural-language-processing-9d9eef0fa058/
  Date: 2026-12-08 · status: gist — n-gram probability intuition and
  why bigrams capture patterns unigrams miss (Task 6).

- **Bag of Words** (Machine Learning Mastery)
  https://machinelearningmastery.com/gentle-introduction-bag-words-model/
  Date: 2026-12-08 · status: gist — the BoW representation explained
  from token counts to document vectors (Task 9).

- **TF-IDF Explained Simply** (Built In)
  https://builtin.com/articles/tf-idf
  Date: 2026-12-08 · status: gist — term frequency × inverse document
  frequency motivation and worked numbers (Task 10).

- **Illustrated Word2Vec** (Jay Alammar)
  https://jalammar.github.io/illustrated-word2vec/
  Date: 2026-12-08 · status: gist — the visual classic on how context
  windows produce word vectors (Task 11).

- **FastText** (Spot Intelligence)
  https://spotintelligence.com/2023/12/05/fasttext/
  Date: 2026-12-08 · status: gist — subword n-gram embeddings and why
  they handle typos/OOV better than Word2Vec (Task 12).

- **Naïve Bayes for Text Classification** (Towards Data Science)
  https://towardsdatascience.com/bernoulli-naive-bayes-explained-a-visual-guide-with-code-examples-for-beginners-aec39771ddd6/
  Date: 2026-12-08 · status: gist — Bernoulli/Multinomial Naïve Bayes
  visually, the classic next step after vectorization.

- **Precision, Recall, F1** (Towards Data Science)
  https://towardsdatascience.com/performance-metrics-confusion-matrix-precision-recall-and-f1-score-a8fe076a2262/
  Date: 2026-12-08 · status: gist — confusion-matrix-derived metrics for
  imbalanced text classification (ham 88% / spam 12%).

- **Text Classification Pipeline - nltk** (GeeksforGeeks)
  https://www.geeksforgeeks.org/nlp/text-classification-using-nltk/
  Date: 2026-12-08 · status: gist — NLTK-only classifier pipeline
  showing how the project's stages chain into a model.

- **Word2Vec** (YouTube — 3Blue1Brown word embeddings)
  https://www.youtube.com/watch?v=viZrOnJclY0
  Date: 2026-12-08 · status: gist — video intuition for how embedding
  geometry encodes meaning.

## References

- **NLTK Documentation** — https://www.nltk.org/ · Date: 2026-12-08 · status: summary — library home for tokenization, stopwords, FreqDist, pos_tag, stemmers (Tasks 2–7).
- **Emoji** — https://carpedm20.github.io/emoji/docs/index.html · Date: 2026-12-08 · status: summary — `emoji.replace_emoji` API (Task 1).
- **scikit-learn Text Feature Extraction** — https://scikit-learn.org/stable/modules/feature_extraction.html#text-feature-extraction · Date: 2026-12-08 · status: summary — CountVectorizer/TfidfVectorizer contracts incl. custom tokenizer (Tasks 9–10).
- **Vectorization & Word Embeddings - Gensim** (GeeksforGeeks) — https://www.geeksforgeeks.org/nlp/nlp-gensim-tutorial/ · Date: 2026-12-08 · status: gist — gensim tour tying vectorization to embeddings.
- **Gensim Word2Vec** — https://radimrehurek.com/gensim/models/word2vec.html · Date: 2026-12-08 · status: summary — official model API: `min_count`, `sg`, `epochs`, `workers` (Task 11).
- **Gensim FastText** — https://radimrehurek.com/gensim/models/fasttext.html · Date: 2026-12-08 · status: summary — subword model API and OOV behavior (Task 12).
- **WordCloud Library** — https://amueller.github.io/word_cloud/generated/wordcloud.WordCloud.html · Date: 2026-12-08 · status: summary — `WordCloud` parameters incl. `random_state` (Task 8).
- **scikit-learn Naïve Bayes** — https://scikit-learn.org/stable/modules/naive_bayes.html · Date: 2026-12-08 · status: summary — Bernoulli/Multinomial variants for text features.
- **scikit-learn Metrics** — https://scikit-learn.org/stable/modules/model_evaluation.html · Date: 2026-12-08 · status: summary — precision/recall/F1 APIs.
- **Regular Expressions in Python** — https://docs.python.org/3/library/re.html · Date: 2026-12-08 · status: summary — `re` module behind every cleaning pass (Tasks 1, 4).

## Dataset

- **SMSSpamCollection.rar** — https://s3.eu-west-3.amazonaws.com/hbtn.intranet/uploads/misc/2026/5/583af95571c9b23c1fa9359ab1c92484e4372e21.rar
  (resolved from `/rltoken/zM-EWesZt1b9dHC7p3yHWg`, signed URL valid 24h)
  Date: 2026-12-08 · status: summary — cleaned SMS Spam Collection used
  by every task main: 5,114 rows (4,506 ham / 608 spam), tab-separated
  `label<TAB>message`, CRLF line endings.

## Potential New Sources

- **Traditional Word Embeddings — Oddly Satisfying Deep Learning from Scratch (4.1)**
  https://pythonandml.github.io/dlbook/content/word_embeddings/traditional_word_embeddings.html
  Date: 2026-12-11 · status: summary — one-hot vectors, Bag-of-Words,
  co-occurrence matrices, N-grams, and from-scratch TF-IDF in Python
  (Tasks 6, 9, 10).

- **Word2Vec — Oddly Satisfying Deep Learning from Scratch (4.2.1)**
  https://pythonandml.github.io/dlbook/content/word_embeddings/word2vec.html
  Date: 2026-12-11 · status: summary — illustrated CBOW and Skip-Gram
  walkthrough with word analogies and `gensim` Python code (Task 11).

- **FastText — Oddly Satisfying Deep Learning from Scratch (4.2.3)**
  https://pythonandml.github.io/dlbook/content/word_embeddings/fasttext.html
  Date: 2026-12-11 · status: summary — subword character n-gram embeddings
  with `gensim` Python examples and official CLI usage (Task 12).

- **Text Processing: Tokenization, Stemming, Lemmatization** (AI Engineering from Scratch, Phase 5)
  https://aiengineeringfromscratch.com/learn/nlp-foundations-to-advanced/text-processing
  Date: 2026-12-11 · status: summary — runnable Python walkthrough of
  cleaning, tokenization, stemming, and lemmatization (Tasks 1–5).

- **Bag of Words, TF-IDF & Text Representation** (AI Engineering from Scratch, Phase 5)
  https://aiengineeringfromscratch.com/learn/nlp-foundations-to-advanced/bag-of-words-tfidf
  Date: 2026-12-11 · status: summary — from-scratch Python BoW and TF-IDF
  with practical guidance on when sparse features still shine (Tasks 9–10).

- **Word Embeddings: Word2Vec from Scratch** (AI Engineering from Scratch, Phase 5)
  https://aiengineeringfromscratch.com/learn/nlp-foundations-to-advanced/word-embeddings-word2vec
  Date: 2026-12-11 · status: summary — interactive Python Word2Vec lesson
  (CBOW, Skip-Gram, negative sampling) complementing Task 11.

- **GloVe, FastText & Subword Embeddings** (AI Engineering from Scratch, Phase 5)
  https://aiengineeringfromscratch.com/learn/nlp-foundations-to-advanced/glove-fasttext-subword
  Date: 2026-12-11 · status: summary — subword n-gram composition and OOV
  handling complementing Task 12.

- **Hands-On Machine Learning with Scikit-Learn, Keras, and TensorFlow (2nd Ed., 2019) — Aurélien Géron: Ch. 3 & Ch. 16**
  https://github.com/ageron/handson-ml2
  Date: 2026-12-15 · status: summary — Chapter 3 covers classification
  `Performance Measures` (Confusion Matrix, Precision/Recall, ROC, pp. 88–100)
  for imbalanced text classification; Chapter 16 covers `Sentiment Analysis`,
  `Masking`, and `Reusing Pretrained Embeddings` in TensorFlow/Keras
  (pp. 534–542).

## NotebookLM mirror

- **DS-PT 3603 Introduction to NLP**
  https://notebook.google.com/notebook/9aab409f-0912-4449-8fb6-f4c4a88a0ef8
  (ID `9aab409f-0912-4449-8fb6-f4c4a88a0ef8`) ↔ intranet project **3603**.
  Created 2026-12-08 with the 22 spec sources above plus the project
  `README.md` uploaded as a source (23 sources). Note: the three
  towardsdatascience.com imports show fetch warnings (paywall) but are
  listed.
