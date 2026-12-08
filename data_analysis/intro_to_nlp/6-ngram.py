#!/usr/bin/env python3
"""N-gram generation for tokenized SMS messages."""
import nltk


def generate_ngrams(tokens, n=2):
    """Build n-grams from a token list.

    Args:
        tokens: list of tokens used to generate n-grams.
        n: size of each n-gram.

    Returns:
        A list of n-grams joined with '_', [] for invalid input.
    """
    if not isinstance(tokens, list) or len(tokens) < n:
        return []

    # join each n-gram of consecutive tokens with '_'
    return ['_'.join(gram) for gram in nltk.ngrams(tokens, n)]
