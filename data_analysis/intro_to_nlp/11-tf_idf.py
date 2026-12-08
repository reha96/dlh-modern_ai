#!/usr/bin/env python3
"""TF-IDF feature extraction for a preprocessed corpus."""
from sklearn.feature_extraction.text import TfidfVectorizer


def tf_idf(corpus_tokens, max_features=5000, ngram_range=(1, 2),
           min_df=2, max_df=0.95, norm='l2'):
    """Build a TF-IDF feature matrix from a list of token lists.

    Args:
        corpus_tokens: corpus represented as a list of token lists.
        max_features: maximum vocabulary size.
        ngram_range: range of n-gram sizes to extract.
        min_df: minimum document frequency of a term.
        max_df: maximum document frequency of a term.
        norm: output normalization ('l1', 'l2' or None).

    Returns:
        (X, vectorizer): the sparse TF-IDF feature matrix (n_samples,
        n_features) and the fitted TfidfVectorizer.
    """
    # rejoin each token list into a whitespace-separated string
    docs = [' '.join(tokens) for tokens in corpus_tokens]

    # tokens are already lowercased by the pipeline
    vectorizer = TfidfVectorizer(
        tokenizer=str.split,
        lowercase=False,
        token_pattern=None,
        max_features=max_features,
        ngram_range=ngram_range,
        min_df=min_df,
        max_df=max_df,
        norm=norm)
    X = vectorizer.fit_transform(docs)
    return X, vectorizer
