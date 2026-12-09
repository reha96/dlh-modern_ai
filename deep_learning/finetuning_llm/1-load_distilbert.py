#!/usr/bin/env python3
"""Load a DistilBERT tokenizer and classification model."""
import transformers


def load_distilbert(model_name, num_classes, id2label, label2id):
    """Load the tokenizer and a sequence classification model.

    Args:
        model_name: name of the pre-trained DistilBERT to load.
        num_classes: total number of output classes.
        id2label: mapping of numeric label IDs to label names.
        label2id: mapping of label names to numeric IDs.

    Returns:
        (tokenizer, model): the tokenizer for preprocessing and the
        classification model configured for the task.
    """
    # fast tokenizer by default from the Auto classes
    tokenizer = transformers.AutoTokenizer.from_pretrained(model_name)

    # fresh classification head: weights are newly initialized and
    # will be learned during fine-tuning
    model = transformers.AutoModelForSequenceClassification.from_pretrained(
        model_name,
        num_labels=num_classes,
        id2label=id2label,
        label2id=label2id)
    return tokenizer, model
