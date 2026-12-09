#!/usr/bin/env python3
"""Dynamic padding for tokenized batches."""
import transformers


def create_data_collator(tokenizer):
    """Create a data collator that pads each batch dynamically.

    Args:
        tokenizer: pretrained tokenizer (e.g. DistilBERT tokenizer).

    Returns:
        A DataCollatorWithPadding instance that pads every batch to
        the length of its longest sequence.
    """
    # pad to the longest sequence in the batch instead of the
    # global maximum: less padding, faster training
    data_collator = transformers.DataCollatorWithPadding(
        tokenizer=tokenizer)
    return data_collator
