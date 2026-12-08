#!/usr/bin/env python3
"""Token normalisation: stemming and POS-aware lemmatisation."""
import re
import nltk


# pipeline placeholders (<NUM>, <URL>, ...) are never normalised
_PLACEHOLDER_RE = re.compile(r'^<[A-Za-z]+>$')


def get_pos(tag):
    """Map a Penn Treebank POS tag to a WordNet POS constant.

    Args:
        tag: Penn Treebank part-of-speech tag.

    Returns:
        'a', 'v', 'r' or 'n'.
    """
    if tag.startswith('J'):
        return 'a'
    if tag.startswith('V'):
        return 'v'
    if tag.startswith('R'):
        return 'r'
    return 'n'


def normalize_tokens(tokens, method="lemmatize"):
    """Normalise tokens with a stemmer or a POS-aware lemmatiser.

    Args:
        tokens: list of tokens to normalize.
        method: 'lemmatize' or 'stem'.

    Returns:
        The normalized list of tokens.

    Raises:
        ValueError: if method is not 'lemmatize' or 'stem'.
    """
    if method not in ("lemmatize", "stem"):
        raise ValueError("method must be 'lemmatize' or 'stem'")
    if not isinstance(tokens, list):
        return []

    if method == "stem":
        # PorterStemmer, skipping placeholders
        stemmer = nltk.stem.PorterStemmer()
        return [tok if _PLACEHOLDER_RE.match(tok) else stemmer.stem(tok)
                for tok in tokens]

    # POS-aware lemmatisation: tag the sequence first, then map each
    # tag to its WordNet POS — more accurate than assuming every token
    # is a noun
    lemmatizer = nltk.stem.WordNetLemmatizer()
    result = []
    for tok, tag in nltk.pos_tag(tokens):
        if _PLACEHOLDER_RE.match(tok):
            result.append(tok)
        else:
            result.append(lemmatizer.lemmatize(tok, get_pos(tag)))
    return result
