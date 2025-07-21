"""
Utility functions for image preprocessing.
"""

import numpy as np
from PIL import Image
from config import IMAGE_SIZE


def validate_image(image):
    """
    Validate the uploaded image.
    """

    if image is None:
        raise ValueError("No image uploaded.")

    if not isinstance(image, Image.Image):
        raise TypeError("Uploaded file is not a valid image.")

    return image


def convert_to_rgb(image):
    """
    Convert image to RGB format.
    """

    return image.convert("RGB")


def resize_image(image):
    """
    Resize image to the model's expected input size.
    """

    return image.resize(IMAGE_SIZE)


def normalize_image(image):
    """
    Normalize pixel values to the range [0, 1].
    """

    image = np.array(image).astype("float32")
    image = image / 255.0

    return image


def add_batch_dimension(image):
    """
    Add batch dimension.

    (32,32,3) -> (1,32,32,3)
    """

    return np.expand_dims(image, axis=0)


def preprocess_image(image):
    """
    Complete preprocessing pipeline.
    """

    image = validate_image(image)

    image = convert_to_rgb(image)

    image = resize_image(image)

    image = normalize_image(image)

    image = add_batch_dimension(image)

    return image