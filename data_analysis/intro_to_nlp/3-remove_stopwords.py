#!/usr/bin/env python3
"""Stopword removal for tokenized SMS messages."""
import nltk


def remove_stopwords(tokens, language="english",
                     extra_words=None, keep_words=None):
    """Filter stopword tokens out of a token list.

    Args:
        tokens: list of tokens to filter.
        language: NLTK stopword language to load.
        extra_words: additional words to add to the stopword set.
        keep_words: words to exclude from the stopword set (preserve
            spam-indicative words NLTK would otherwise discard).

    Returns:
        The filtered token list, [] for non-list input.
    """
    if not isinstance(tokens, list):
        return []

    # load the stopword list and adapt it to the spam/ham context
    # (matched case-insensitively, original casing is preserved)
    stop_words = set(nltk.corpus.stopwords.words(language))
    if extra_words:
        stop_words |= {word.lower() for word in extra_words}
    if keep_words:
        stop_words -= {word.lower() for word in keep_words}

    return [token for token in tokens if token.lower() not in stop_words]
