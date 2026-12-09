#!/usr/bin/env python3
"""Inference with the fine-tuned emotion classifier."""
import transformers


def inference_mode(model_path, top_k):
    """Create a text classification pipeline from a saved model.

    Args:
        model_path: path to the saved model and tokenizer.
        top_k: number of top predictions to return per input.

    Returns:
        A transformers.Pipeline object ready to classify new texts.
    """
    # the saved folder holds model and tokenizer, so one path is enough
    classifier = transformers.pipeline(
        "text-classification",
        model=model_path,
        tokenizer=model_path,
        top_k=top_k)
    return classifier
