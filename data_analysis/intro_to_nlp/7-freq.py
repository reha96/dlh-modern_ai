#!/usr/bin/env python3
"""Frequency analysis plots for a preprocessed corpus."""
import nltk
import matplotlib.pyplot as plt


def plot_top_n_frequencies(corpus_tokens, n=20):
    """Plot the most frequent tokens in a preprocessed corpus.

    Args:
        corpus_tokens: corpus represented as a list of token lists.
        n: number of top frequent tokens to display.

    Returns:
        The full nltk.FreqDist over the corpus.
    """
    # flatten the list of lists and count every token
    all_tokens = [tok for doc in corpus_tokens for tok in doc]
    freq_dist = nltk.FreqDist(all_tokens)

    # bar chart of the top-n tokens
    top = freq_dist.most_common(n)
    if top:
        words, counts = zip(*top)
        plt.figure(figsize=(12, 5))
        plt.bar(words, counts)
        plt.xticks(rotation=45, ha='right')
        plt.title(f"Top {n} Most Frequent Words")
        plt.xlabel("Word")
        plt.ylabel("Frequency")
        plt.tight_layout()
    return freq_dist
