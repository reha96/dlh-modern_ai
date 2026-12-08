#!/usr/bin/env python3
"""Translate text between languages with a pre-trained model."""
import transformers


def translate_text(model_name, src_lang=None, tgt_lang=None):
    """Create a translation pipeline for the given model.

    Args:
        model_name: name of the pre-trained translation model.
        src_lang: source language code (e.g. "en"), optional.
        tgt_lang: target language code (e.g. "fr"), optional.

    Returns:
        A Hugging Face translation pipeline object.
    """
    # Helsinki-NLP models already know their language pair;
    # multilingual ones like m2m100 need src_lang/tgt_lang spelled out
    if src_lang is not None and tgt_lang is not None:
        translator = transformers.pipeline("translation",
                                           model=model_name,
                                           src_lang=src_lang,
                                           tgt_lang=tgt_lang,
                                           framework="pt")
    else:
        translator = transformers.pipeline("translation",
                                           model=model_name,
                                           framework="pt")
    return translator
