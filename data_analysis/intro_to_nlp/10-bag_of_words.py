#!/usr/bin/env python3
"""Bag-of-Words feature extraction for a preprocessed corpus."""
from sklearn.feature_extraction.text import CountVectorizer


def bag_of_words(corpus_tokens, max_features=5000, ngram_range=(1, 2),
                 min_df=2, max_df=0.95, binary=False):
    """Build a Bag-of-Words feature matrix from a list of token lists.

    Args:
        corpus_tokens: corpus represented as a list of token lists.
        max_features: maximum vocabulary size.
        ngram_range: range of n-gram sizes to extract.
        min_df: minimum document frequency of a term.
        max_df: maximum document frequency of a term.
        binary: if True, only presence/absence is recorded.

    Returns:
        (X, vectorizer): the sparse feature matrix (n_samples,
        n_features) and the fitted CountVectorizer.
    """
    # CountVectorizer works on strings: rejoin each token list
    docs = [' '.join(tokens) for tokens in corpus_tokens]

    # tokens are already lowercased by the pipeline
    vectorizer = CountVectorizer(
        tokenizer=str.split,
        lowercase=False,
        token_pattern=None,
        max_features=max_features,
        ngram_range=ngram_range,
        min_df=min_df,
        max_df=max_df,
        binary=binary)
    X = vectorizer.fit_transform(docs)
    return X, vectorizer
