#!/usr/bin/env python3
"""Load a pre-trained RoBERTa model for masked language modeling."""
import transformers


def load_mlm(model_name):
    """Load RoBERTa for MLM and return the model ready for inference.

    Args:
        model_name: name of the pre-trained model to load.

    Returns:
        A RobertaForMaskedLM instance in evaluation mode.
    """
    # grabs the weights, cached copy if we already have one
    model = transformers.RobertaForMaskedLM.from_pretrained(model_name)

    # evaluation mode: dropout off, we only predict
    model.eval()
    return model
