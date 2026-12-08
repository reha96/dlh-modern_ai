#!/usr/bin/env python3
"""Turn mask logits back into readable vocabulary tokens."""


def decode_mask_predictions(mask_logits_list, tokenizer):
    """Return one list of token strings per mask, one per vocab id.

    Args:
        mask_logits_list: a list of logits tensors, one per <mask>.
        tokenizer: a RobertaTokenizer instance used to decode ids.

    Returns:
        A list of lists: each inner list maps every vocabulary id to
        its string form for one mask position.
    """
    decoded_tokens = []
    for logits in mask_logits_list:
        # decode every id of the vocabulary to its word
        words = []
        for token_id in range(len(logits)):
            word = tokenizer.decode([token_id])
            # " improve" -> "improve"
            words.append(word.strip())
        decoded_tokens.append(words)
    return decoded_tokens
