#!/usr/bin/env python3
"""Write a short caption for an image with the BLIP model."""
import PIL
import transformers


def image_captioner(model, image_path, max_new_tokens):
    """Generate a caption for the image and return it as a string.

    Args:
        model: name of the pre-trained BLIP captioning model.
        image_path: path to the image file to caption.
        max_new_tokens: maximum number of tokens to generate.

    Returns:
        The generated caption as a string.
    """
    # processor bundles the image prep and the tokenizer together
    processor = transformers.BlipProcessor.from_pretrained(model)
    blip = transformers.BlipForConditionalGeneration.from_pretrained(
        model)

    # force RGB, since PNGs can carry a 4th (alpha) channel
    image = PIL.Image.open(image_path).convert("RGB")

    # image -> model inputs as PyTorch tensors
    inputs = processor(images=image, return_tensors="pt")

    # generate caption tokens from the processed inputs
    output = blip.generate(**inputs, max_new_tokens=max_new_tokens)

    # token ids -> text, without [SEP] and other special tokens
    caption = processor.decode(output[0], skip_special_tokens=True)
    return caption
