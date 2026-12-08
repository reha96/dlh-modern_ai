#!/usr/bin/env python3
"""Initial exploration plots for the SMS Spam Collection dataset."""
import matplotlib.pyplot as plt
import seaborn as sns


def explore_data(df):
    """Plot the class balance and the raw message length distribution.

    Args:
        df: pandas DataFrame with 'label' and 'message' columns.

    Returns:
        None.
    """
    # the exploration figure: two panels side by side
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4))

    # left: ham vs spam counts as a bar chart
    counts = df['label'].value_counts().rename_axis('label') \
        .reset_index(name='count')
    sns.barplot(x='label', y='count', data=counts, ax=ax1)
    ax1.set_title("Ham vs Spam Counts")
    ax1.set_xlabel("label")
    ax1.set_ylabel("count")

    # right: histogram of the raw message lengths
    lengths = df['message'].str.len()
    sns.histplot(lengths, bins=50, ax=ax2)
    ax2.set_title("Histogram of Raw Message Lengths")
    ax2.set_xlabel("length")
    ax2.set_ylabel("count")

    plt.tight_layout()
