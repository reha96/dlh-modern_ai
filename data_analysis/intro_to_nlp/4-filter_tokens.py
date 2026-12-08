#!/usr/bin/env python3
"""Low-information token filtering for the SMS pipeline."""
import re


# strictly matches pipeline placeholders (<NUM>, <URL>, <EMO>, ...)
# deliberately strict: <3, </3 and <word do not match
_PLACEHOLDER_RE = re.compile(r'^<[A-Za-z]+>$')
# plain alias kept for convenience
PLACEHOLDERRE = _PLACEHOLDER_RE


def filter_tokens(tokens, min_len=2, strip_hashtag=False):
    """Drop tokens that carry little information.

    Args:
        tokens: list of tokens to filter.
        min_len: minimum token length to keep.
        strip_hashtag: strip a leading '#' before the checks.

    Returns:
        The filtered list of tokens.
    """
    if not tokens:
        return []

    kept = []
    for token in tokens:
        # pipeline placeholders always survive
        if _PLACEHOLDER_RE.match(token):
            kept.append(token)
            continue
        # optionally normalise hashtags before the remaining checks
        if strip_hashtag and token.startswith('#'):
            token = token[1:]
        # drop tokens shorter than min_len
        if len(token) < min_len:
            continue
        # drop tokens that contain no alphabetic characters
        if not any(char.isalpha() for char in token):
            continue
        kept.append(token)
    return kept
