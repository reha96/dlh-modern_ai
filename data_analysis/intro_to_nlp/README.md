# Introduction to NLP

A complete text-preprocessing pipeline for the SMS Spam Collection: from raw
EDA all the way to Word2Vec/FastText message embeddings, built one stage at a
time so every task adds exactly one new technique.

---

## Learning Objectives

| # | Concept |
|---|---------|
| 1 | What is NLP? |
| 2 | How to explore text data? |
| 3 | Why clean and normalize text? |
| 4 | How to use spaCy vs. NLTK? |
| 5 | What is tokenization? |
| 6 | Stemming vs. Lemmatization? |
| 7 | How to vectorize text? |
| 8 | Bag-of-Words vs. TF-IDF? |
| 9 | What are word embeddings? |
| 10 | How to use Word2Vec/GloVe? |
| 11 | What is Named Entity Recognition? |
| 12 | How to analyze sentiment? |
| 13 | What is topic modeling? |
| 14 | How to build a text classifier? |
| 15 | What's next in NLP? |

---

## Task-by-Task Reference

---

### Task 0 — Basic Exploration (`0-explore_data.py`)

**Challenge:** Get a first feel for a raw text corpus before touching any
NLP tooling — class balance and message lengths in one figure.

**Approach:** Build a two-panel matplotlib figure: a `sns.barplot` of ham vs
spam counts on the left, a `sns.histplot` (50 bins) of raw message lengths on
the right, with explicit titles/labels and `plt.tight_layout()`.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `plt.subplots(1, 2, figsize=(12, 4))` | Side-by-side exploration panels in one figure |
| `sns.barplot` / `sns.histplot` | Fast categorical counts and length distributions |

> **Key takeaway:** Before any modelling, look at the label balance and the
> length distribution — they already separate ham from spam.

---

### Task 1 — Text Cleaning (`1-clean_text.py`)

**Challenge:** Raw SMS text is full of noise (URLs, phone numbers, Unicode
punctuation, emoji) that pollutes the feature space — normalize it all in one
deterministic, ordered pass.

**Approach:** An ordered 8-step `clean_text()`: lowercase → remap the
dataset's native placeholders (`<#>`, `<decimal>`, …) → ASCII punctuation →
URL → number replacement (phone patterns first, then the general
digits/currency pass with a `(?<!<)` lookbehind so `<3` survives) →
emoji (`replace`/`remove`/`keep`) → collapse repeated `!`/`?` → collapse
whitespace.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| Ordered regex passes | Later passes must not undo earlier ones (phones before digits) |
| `(?<!<)` lookbehind | Protect emoticons like `<3` from the digit replacement |
| `emoji.replace_emoji(text, '<EMO>')` | Unicode-emoji normalization the `re` module can't do |
| `_DATASET_PLACEHOLDER_MAP` | Keep dataset-native markup as typed placeholders |

> **Key takeaway:** Cleaning order is semantics: replacing numbers before
> phone numbers would shred them into fragments.

---

### Task 2 — Tokenization (`2-tokenize.py`)

**Challenge:** Split text into tokens while keeping placeholders and ASCII
emoticons atomic — the standard tokenizer breaks both.

**Approach:** `tokenize_text()` with three strategies: NLTK's
`TweetTokenizer(reduce_len=True)` (keeps `<URL>` and `:)` atomic, caps
repeated chars at 3), `nltk.word_tokenize` (punctuation-aware), and plain
`str.split`. `normalize_emoticons()` then maps or drops ASCII emoticons via
`EMOTICON_MAP`.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `nltk.tokenize.TweetTokenizer(reduce_len=True)` | Social-text tokenizer that keeps emoticons/tags as one token |
| `EMOTICON_MAP` + `normalize_emoticons()` | ASCII emoticons are invisible to the `emoji` library |
| `ValueError("Invalid tokenizer method")` | Guard unknown strategies at the dispatch point |

> **Key takeaway:** Pick the tokenizer to match the text genre — tweet-style
> tokenization is the only one that keeps `:)` and `<URL>` whole.

---

### Task 3 — Stopword Removal (`3-remove_stopwords.py`)

**Challenge:** NLTK's stopword list blindly deletes spam-signal words like
"won" and "your" — you must be able to rescue domain words.

**Approach:** Load `nltk.corpus.stopwords.words(language)` into a set, add
`extra_words`, subtract `keep_words`, then filter the token list against it.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `nltk.corpus.stopwords.words()` | Canonical stopword list per language |
| `keep_words` set subtraction | Preserve domain-indicative words the generic list would drop |

> **Key takeaway:** Generic stopword lists encode generic assumptions —
> spam detection needs "won", "free" and "your" to survive.

---

### Task 4 — Token Filtering (`4-filter_tokens.py`)

**Challenge:** After stopword removal, punctuation scraps and 1-letter
tokens still inflate the vocabulary — filter on information content, not
frequency.

**Approach:** Keep pipeline placeholders (strict regex `^<[A-Za-z]+>$` —
`<3` deliberately fails), optionally strip `#` prefixes first, then drop
tokens shorter than `min_len` or without a single alphabetic character.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `_PLACEHOLDER_RE = re.compile(r'^<[A-Za-z]+>$')` | Strict placeholder identity: letters only, no digits |
| `any(c.isalpha() for c in token)` | Keep "21st" (has letters) but drop "18" |

> **Key takeaway:** Placeholder tokens are pipeline citizens — they must be
> preserved verbatim by every later stage.

---

### Task 5 — Normalization (`5-normalize_tokens.py`)

**Challenge:** Reduce words to their base forms without assuming every token
is a noun — naive lemmatization gets "won" and "better" wrong.

**Approach:** `normalize_tokens()` dispatches to PorterStemmer (`stem`) or
POS-aware lemmatization: tag the whole sequence with `nltk.pos_tag()`, map
each Penn tag through `get_pos()` to a WordNet POS, then lemmatize.
Placeholders are skipped by both methods.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `nltk.pos_tag()` + `get_pos()` tag mapping | Context-aware POS instead of the noun default |
| `WordNetLemmatizer.lemmatize(tok, pos)` | "won"→"win", "better"→"well" with the right POS |
| `PorterStemmer` | Crude but fast alternative ("winning"→"win", "won" stays) |

> **Key takeaway:** Lemmatization quality is decided by POS tagging quality —
> tag the sequence, not the word.

---

### Task 6 — N-grams (`6-ngram.py`)

**Challenge:** Unigrams miss multi-word patterns ("free entry", "claim now")
that carry the strongest spam signal.

**Approach:** Generate n-grams with `nltk.ngrams(tokens, n)` and join each
tuple with `"_"` into a single string token (`free_entry`).

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `nltk.ngrams(tokens, n)` | Sliding window over the token sequence |
| `"_"` joining | N-grams become ordinary strings usable as features |

> **Key takeaway:** Bigrams turn word order into features — call_<NUM>
> is 30x more frequent in spam than ham.

---

### Task 7 — Frequency Analysis (`7-freq.py`)

**Challenge:** See which tokens actually dominate each class after the full
pipeline — and quantify which are spam-distinctive.

**Approach:** `plot_top_n_frequencies()` flattens the corpus, builds an
`nltk.FreqDist`, and plots a `plt.bar` chart (figsize (12, 5), x-ticks
rotated 45° with `ha='right'`). The main then compares per-class frequency
rates into a distinctive-word ratio table.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `nltk.FreqDist` + `.most_common(n)` | Corpus-wide token frequency distribution |
| `plt.xticks(rotation=45, ha='right')` | Readable long-word axis labels |

> **Key takeaway:** Frequency *rate* per class (not raw count) exposes the
> discriminative words — "award" is 180x more frequent in spam.

---

### Task 8 — Word Clouds (`8-wordcloud.py`)

**Challenge:** Give an instant visual signature of a class — which words
dominate spam vs ham after preprocessing.

**Approach:** Concatenate all tokens into one string and fit
`wordcloud.WordCloud(max_words, background_color="white", width=800,
height=400, random_state=42)`. Display with `plt.imshow(wc,
interpolation="bilinear")`, `plt.axis("off")`, title `WordCloud — {label}`.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `wordcloud.WordCloud(...).generate(text)` | Frequency-weighted word layout |
| `random_state=42` | Reproducible cloud layouts |
| `wc.words_` | Normalized weights of the fitted vocabulary |

> **Key takeaway:** WordCloud strips punctuation, so placeholders render as
> "num"/"url" — the weights still tell the true story.

---

### Task 9 — Bag-of-Words (`10-bag_of_words.py`)

**Challenge:** Turn the token lists into a sparse numeric matrix without
re-lowercasing or re-tokenizing what the pipeline already produced.

**Approach:** Join each token list into a whitespace-separated string, then
fit `CountVectorizer(tokenizer=str.split, lowercase=False,
token_pattern=None, ...)` — remaining parameters (`max_features`,
`ngram_range`, `min_df`, `max_df`, `binary`) pass through. Return
`(X, vectorizer)`.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `CountVectorizer(tokenizer=str.split, lowercase=False, token_pattern=None)` | Respect the pipeline's tokens exactly |
| `binary=True` | Presence/absence instead of counts |
| `get_feature_names_out()` | Feature names for interpreting coefficients/sums |

> **Key takeaway:** When your tokens are already prepared, force the
> vectorizer to treat them as final — otherwise it silently reprocesses.

---

### Task 10 — TF-IDF (`11-tf_idf.py`)

**Challenge:** Raw counts over-weight ubiquitous words — re-weight features
by their corpus rarity.

**Approach:** The same join + `TfidfVectorizer` contract as BoW, with
`norm='l2'` pass-through. The main shows the lowest-IDF terms (most common)
and the top TF-IDF spam features.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `TfidfVectorizer` + `norm='l2'` | Length-normalized tf-idf rows |
| `vectorizer.idf_` | Inspect term rarity directly |

> **Key takeaway:** IDF downweights what everyone says; the high-IDF spam
> terms are the ones a classifier can actually rely on.

---

### Task 11 — Word2Vec Embeddings (`12-word2vec.py`)

**Challenge:** Move from sparse count features to dense semantic embeddings,
and represent whole *messages* (not words) as vectors.

**Approach:** Train `gensim.models.Word2Vec` on the corpus
(`min_count=2`), then average the in-vocab token vectors per message;
messages with only OOV tokens become zero vectors. Return `(X, model)`.

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `gensim.models.Word2Vec(sentences=..., epochs=..., workers=...)` | Distributional word vectors from co-occurrence |
| Mean-pooled token vectors | One dense row per document |
| OOV zero-vector policy | Rare words get no vector under `min_count` |

> **Key takeaway:** A message embedding is the average of its words' vectors
> — cheap, strong baseline for classification.

---

### Task 12 — FastText Embeddings (`13-fasttext.py`)

**Challenge:** Word2Vec can't represent misspellings and rare SMS slang —
the exact noise that dominates this dataset.

**Approach:** Train `gensim.models.FastText` with `min_count=1`: subword
n-grams give *every* token a vector, so mean pooling covers OOV too and
zero-vector messages drop from 20 to 6 (the truly empty ones).

**New techniques introduced:**

| Technique | Purpose |
|-----------|---------|
| `gensim.models.FastText` | Character n-gram composition for OOV words |
| `min_count=1` | Nothing is OOV — subwords cover all tokens |

> **Key takeaway:** For noisy user text, FastText's subword vectors beat
> Word2Vec precisely on the typos and abbreviations that matter.

---

## Technique Inventory

| Task | New technique summarized | Category |
|------|--------------------------|----------|
| 0 | `plt.subplots`, `sns.barplot`, `sns.histplot` | EDA & Viz |
| 1 | Ordered regex passes, `emoji.replace_emoji` | Text Cleaning |
| 2 | `TweetTokenizer(reduce_len=True)`, `EMOTICON_MAP` | Tokenization |
| 3 | `nltk.corpus.stopwords`, `keep_words` rescue set | Filtering |
| 4 | `_PLACEHOLDER_RE`, min-length + alpha filtering | Filtering |
| 5 | `pos_tag` + `get_pos` + `WordNetLemmatizer`, `PorterStemmer` | Normalization |
| 6 | `nltk.ngrams`, `"_"` join | Features |
| 7 | `nltk.FreqDist`, rotated `plt.bar` | EDA & Viz |
| 8 | `WordCloud(..., random_state=42)`, `wc.words_` | EDA & Viz |
| 9 | `CountVectorizer(tokenizer=str.split, ...)` | Vectorization |
| 10 | `TfidfVectorizer`, `idf_` inspection | Vectorization |
| 11 | `Word2Vec`, mean pooling, OOV zero-vectors | Embeddings |
| 12 | `FastText` subword vectors, `min_count=1` | Embeddings |

---

## Resources

- [Text Preprocessing in Python](https://intranet-dlh.hbtn.io/rltoken/tdus7BkhzkonGMMQztMRvw)
- [NLTK Tokenization Tutorial](https://intranet-dlh.hbtn.io/rltoken/uMpF7zV5RwCTpSrgNu3Y5g)
- [Stemming vs Lemmatization](https://intranet-dlh.hbtn.io/rltoken/1teA3x8Dwitxrrq0qC6yVw)
- [Understanding N-grams](https://intranet-dlh.hbtn.io/rltoken/73T5DItQGFWqOWAWbhpm0w)
- [Bag of Words](https://intranet-dlh.hbtn.io/rltoken/h2aEPlXHGcD2ebwBrg4ZlA)
- [TF-IDF Explained Simply](https://intranet-dlh.hbtn.io/rltoken/Dm2-fjQFB2aXwUO9y0BPSA)
- [Illustrated Word2Vec](https://intranet-dlh.hbtn.io/rltoken/DeMBRwxexW6txJkAP_a-Vw)
- [FastText](https://intranet-dlh.hbtn.io/rltoken/poMsjQQ9AxEbDdnMAr1msw)
- [Naïve Bayes for Text Classification](https://intranet-dlh.hbtn.io/rltoken/sd_s65T2SXs8pGAlGfQwoA)
- [Precision, Recall, F1](https://intranet-dlh.hbtn.io/rltoken/3F_gbJ99EqdawifLx4P_Ug)
- [Text Classification Pipeline - nltk](https://intranet-dlh.hbtn.io/rltoken/hBALggNPvpcIVJyQQPIAdA)
- [Word2Vec](https://intranet-dlh.hbtn.io/rltoken/M-tgHMtgFBN4QGqMDeXm6A)
- [NLTK Documentation](https://intranet-dlh.hbtn.io/rltoken/VsB2X6lUqChJJuW9Ns96Pg)
- [Emoji](https://intranet-dlh.hbtn.io/rltoken/6Z9Kdlaj6d1r9LjRNgc-iQ)
- [scikit-learn Text Feature Extraction](https://intranet-dlh.hbtn.io/rltoken/4AFWOvI6r-0pclBfw_c8IQ)
- [Vectorization & Word Embeddings - Gensim](https://intranet-dlh.hbtn.io/rltoken/rE02cyOwFLjtCq-m1wBWBw)
- [Gensim Word2Vec](https://intranet-dlh.hbtn.io/rltoken/hmXOhTQdM1OIxKK8bm_Hjw)
- [Gensim FastText](https://intranet-dlh.hbtn.io/rltoken/jsM2EEC8HzaEwYPWBim9Xg)
- [WordCloud Library](https://intranet-dlh.hbtn.io/rltoken/n-q1tgmWL4fs36a-LL05sA)
- [scikit-learn Naïve Bayes](https://intranet-dlh.hbtn.io/rltoken/QQISLvDgWYNQTcETCM0mFw)
- [scikit-learn Metrics](https://intranet-dlh.hbtn.io/rltoken/XTf97TLalxdFfUDuMEFY-w)
- [Regular Expressions in Python](https://intranet-dlh.hbtn.io/rltoken/RsJ32lro6rT2Ti18PqY_OA)
