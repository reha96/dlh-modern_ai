#!/usr/bin/env python3
"""Get the raw model scores (logits) at each <mask> position."""
import torch


def compute_mask_logits(model, inputs, mask_indices):
    """Run one forward pass and return the logits for each <mask>.

    Args:
        model: a RobertaForMaskedLM model loaded with pre-trained
            weights.
        inputs: tokenized inputs (output of tokenize_text).
        mask_indices: positions of all <mask> tokens in the sequence.

    Returns:
        A list of logits tensors, one per <mask> token, each holding
        the model's raw predictions at that masked position.
    """
    # one forward pass, no gradients needed for inference
    with torch.no_grad():
        outputs = model(**inputs)
    logits = outputs.logits

    # one score per vocabulary word, at each mask position
    mask_logits_list = []
    for index in mask_indices:
        mask_logits_list.append(logits[0, index])
    return mask_logits_list
