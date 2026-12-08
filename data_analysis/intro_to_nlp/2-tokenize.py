#!/usr/bin/env python3
"""Tokenization utilities for the SMS Spam Collection dataset."""
import nltk


EMOTICON_MAP = {
    "<3":   "<EMO>", "</3": "<EMO>",
    ":)":   "<EMO>", ":-)": "<EMO>",
    ":(":   "<EMO>", ":-(": "<EMO>",
    ":d":   "<EMO>", ";)":  "<EMO>",
    ":|":   "<EMO>", ">:(": "<EMO>",
    ":p":   "<EMO>", "b)":  "<EMO>",
    "o:)":  "<EMO>",
}


def normalize_emoticons(tokens, emoticon_action="replace"):
    """Map ASCII emoticons to <EMO> tokens or drop them.

    Args:
        tokens: list of tokens to normalise.
        emoticon_action: 'replace' maps emoticons to <EMO>, any other
            value removes them.

    Returns:
        The filtered list of tokens, [] for non-list input.
    """
    if not isinstance(tokens, list):
        return []

    result = []

    for token in tokens:
        mapped = EMOTICON_MAP.get(token.lower())

        if mapped:
            if emoticon_action == "replace":
                result.append(mapped)
        else:
            result.append(token)

    return result


def tokenize_text(text, method="tweet"):
    """Tokenize a cleaned SMS message.

    Args:
        text: the cleaned SMS message to tokenize.
        method: 'tweet' (NLTK TweetTokenizer), 'word' (NLTK word
            tokenization) or 'split' (whitespace splitting).

    Returns:
        A list of tokens, [] for non-string input.

    Raises:
        ValueError: if method is not supported.
    """
    if not isinstance(text, str):
        return []

    if method == "tweet":
        # limit repeated characters to 3 consecutive occurrences
        tokenizer = nltk.tokenize.TweetTokenizer(reduce_len=True)
        return tokenizer.tokenize(text)
    if method == "word":
        # punctuation-aware word tokenization
        return nltk.word_tokenize(text)
    if method == "split":
        # basic whitespace splitting
        return text.split()

    raise ValueError("Invalid tokenizer method")
