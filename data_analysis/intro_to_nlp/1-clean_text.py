#!/usr/bin/env python3
"""Text cleaning and normalisation for the SMS Spam Collection dataset."""
import re
import emoji


_DATASET_PLACEHOLDER_MAP = {
    '<#>':       '<NUM>',
    '<decimal>': '<NUM>',
    '<time>':    '<TIME>',
    '<url>':     '<URL>',
    '<email>':   '<EMAIL>',
}


def normalize_unicode_punct(text):
    """Replace curly quotes, dashes, ellipses, etc. with ASCII equivalents."""
    replacements = {
        r"[''‚‛]":    "'",
        r'[""„‟]':    '"',
        r"[‐‑‒–—―−]": "-",
        r"…":          "...",
    }
    for pattern, repl in replacements.items():
        text = re.sub(pattern, repl, text)
    return text


def clean_text(text, replace_num=True,
               replace_url=True, emoji_action="replace"):
    """Clean and normalise one SMS message.

    Args:
        text: the raw message to clean.
        replace_num: replace phone-like and numeric spans with <NUM>.
        replace_url: replace URLs with <URL>.
        emoji_action: 'replace' (<EMO>), 'remove' (space) or 'keep'.

    Returns:
        The cleaned string, "" for None input.
    """
    # 1. lowercase + strip
    if text is None:
        return ""
    text = text.lower().strip()

    # 2. dataset placeholders
    for placeholder, token in _DATASET_PLACEHOLDER_MAP.items():
        text = text.replace(placeholder, token)

    # 3. normalize_unicode_punct()
    text = normalize_unicode_punct(text)

    # 4. URL replacement
    if replace_url:
        text = re.sub(r'https?://\S+|www\.\S+', '<URL>', text)

    # 5. number replacement (2 passes)
    if replace_num:
        # phone patterns matched first to avoid partial replacement
        # by the general digit pass
        text = re.sub(r'\+?\d[\d\s\-]{6,}\d', '<NUM>', text)
        # the (?<!<) lookbehind protects emoticons like <3
        text = re.sub(
            r'(?:£|\$|€)\d+(?:[.,]\d+)*|(?<!<)\b\d+(?:[.,]\d+)*\b',
            '<NUM>', text)

    # 6. emoji handling
    if emoji_action == "replace":
        text = emoji.replace_emoji(text, '<EMO>')
    elif emoji_action == "remove":
        # a space, not "" — to prevent token fusion
        text = emoji.replace_emoji(text, ' ')

    # 7. collapse repeated ! / ?
    text = re.sub(r'([!?])\1+', r'\1', text)

    # 8. collapse whitespace
    text = re.sub(r'\s+', ' ', text).strip()
    return text
