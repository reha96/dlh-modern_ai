#!/usr/bin/env python3
"""Word cloud generation for a preprocessed corpus."""
import wordcloud
import matplotlib.pyplot as plt


def generate_wordcloud(corpus_tokens, max_words=200, label=None):
    """Generate and display a word cloud from a preprocessed corpus.

    Args:
        corpus_tokens: corpus represented as a list of token lists.
        max_words: maximum number of words in the word cloud.
        label: optional title label for the plot.

    Returns:
        The fitted WordCloud object.
    """
    # concatenate all tokens into a single string
    text = ' '.join(tok for doc in corpus_tokens for tok in doc)

    wc = wordcloud.WordCloud(max_words=max_words,
                             background_color="white",
                             width=800, height=400,
                             random_state=42)
    wc.generate(text)

    # display the word cloud
    plt.figure(figsize=(10, 5))
    plt.imshow(wc, interpolation="bilinear")
    plt.axis("off")
    plt.title(f"WordCloud — {label}" if label else "WordCloud")
    plt.tight_layout()
    return wc
