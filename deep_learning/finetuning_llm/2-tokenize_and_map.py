#!/usr/bin/env python3
"""Tokenize the Emotion dataset splits with a pretrained tokenizer."""


def tokenize_and_map(dataset, tokenizer, max_length, truncation, batched):
    """Tokenize every split of the dataset.

    Args:
        dataset: DatasetDict with 'train', 'validation' and 'test'.
        tokenizer: pretrained tokenizer.
        max_length: maximum token length for truncation.
        truncation: whether to truncate longer sequences.
        batched: whether to process the examples in batches.

    Returns:
        (tokenized_train, tokenized_val, tokenized_test): the three
        tokenized splits ready to be used as model input.
    """

    def tokenize(batch):
        """Tokenize the text column of one batch."""
        return tokenizer(batch['text'],
                         truncation=truncation,
                         max_length=max_length)

    # map keeps the original columns and adds input_ids/attention_mask
    tokenized_train = dataset['train'].map(tokenize, batched=batched)
    tokenized_val = dataset['validation'].map(tokenize, batched=batched)
    tokenized_test = dataset['test'].map(tokenize, batched=batched)
    return tokenized_train, tokenized_val, tokenized_test
