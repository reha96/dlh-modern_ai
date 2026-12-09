#!/usr/bin/env python3
"""Load the dair-ai/emotion dataset for sentiment classification."""
import datasets


def load_emotion_dataset():
    """Load the Emotion dataset with all three splits.

    Returns:
        The full DatasetDict with 'train', 'validation' and 'test'
        splits (text + label columns).
    """
    # one call gives the whole DatasetDict, splits included
    dataset = datasets.load_dataset("dair-ai/emotion")
    return dataset
