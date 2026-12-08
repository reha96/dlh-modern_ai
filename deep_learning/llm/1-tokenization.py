#!/usr/bin/env python3
"""Turn a sentence (or a list of sentences) into RoBERTa tokens."""
import transformers


def tokenize_text(model_name, sentence, padding=True):
    """Tokenize the sentence and return the tokenizer and the inputs.

    Args:
        model_name: name of the pre-trained tokenizer to load.
        sentence: the text (or list of texts) to tokenize.
        padding: whether to pad the tokenized sequences.

    Returns:
        (tokenizer, inputs): a RobertaTokenizer and the tokenized
        representation of the sentence as PyTorch tensors.
    """
    # tokenizer has to match the model, not just any RoBERTa one
    tokenizer = transformers.RobertaTokenizer.from_pretrained(model_name)

    # text -> token ids, as PyTorch tensors
    inputs = tokenizer(sentence, padding=padding, return_tensors="pt")
    return tokenizer, inputs
