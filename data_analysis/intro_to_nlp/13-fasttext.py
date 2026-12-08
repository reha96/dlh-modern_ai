#!/usr/bin/env python3
"""FastText message embeddings for a preprocessed corpus."""
import numpy as np
import gensim.models


def fasttext_embeddings(corpus_tokens, vector_size=50, window=5,
                        min_count=1, sg=0, epochs=10, workers=4):
    """Train FastText and average token vectors per message.

    Args:
        corpus_tokens: corpus represented as a list of token lists.
        vector_size: dimensionality of the embeddings.
        window: context window size.
        min_count: minimum token frequency to enter the vocabulary.
        sg: training algorithm (0=CBOW, 1=skip-gram).
        epochs: number of training epochs.
        workers: number of worker threads.

    Returns:
        (X, model): an (n_messages, vector_size) ndarray and the
        trained FastText model.
    """
    model = gensim.models.FastText(
        sentences=corpus_tokens,
        vector_size=vector_size,
        window=window,
        min_count=min_count,
        sg=sg,
        epochs=epochs,
        workers=workers)

    # subword n-grams give every token a vector, including OOV ones,
    # so each message is the mean over all of its token vectors
    X = np.zeros((len(corpus_tokens), vector_size))
    for i, tokens in enumerate(corpus_tokens):
        vectors = [model.wv[tok] for tok in tokens]
        if vectors:
            X[i] = np.mean(vectors, axis=0)
    return X, model
