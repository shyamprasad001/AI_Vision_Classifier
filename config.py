"""
Configuration file for AI Vision Classifier.
"""

import os

# ==========================================================
# Application Information
# ==========================================================

APP_NAME = "AI Vision Classifier"

APP_TITLE = """
# 🧠 AI Vision Classifier

### Deep Learning based Image Classification using CNN

Upload an image and let the model classify it.
"""

APP_DESCRIPTION = """
This application uses a **Convolutional Neural Network (CNN)** trained on the **CIFAR-10 dataset**.

### Supported Classes

✈️ Airplane

🚗 Automobile

🐦 Bird

🐱 Cat

🦌 Deer

🐶 Dog

🐸 Frog

🐴 Horse

🚢 Ship

🚚 Truck

> Images outside these categories will still be classified as one of the above classes.
"""

# ==========================================================
# Model Configuration
# ==========================================================

MODEL_PATH = os.path.join("model", "cifar10_cnn.keras")

IMAGE_SIZE = (32, 32)

NUM_CLASSES = 10

# ==========================================================
# CIFAR-10 Labels
# ==========================================================

CLASS_NAMES = [
    "Airplane",
    "Automobile",
    "Bird",
    "Cat",
    "Deer",
    "Dog",
    "Frog",
    "Horse",
    "Ship",
    "Truck"
]

# ==========================================================
# Theme
# ==========================================================

PRIMARY_COLOR = "#2563EB"

BACKGROUND_COLOR = "#F5F7FA"

CARD_COLOR = "#FFFFFF"

# ==========================================================
# CSS
# ==========================================================

CSS = """
body{
    background:#F5F7FA;
}

.gradio-container{
    max-width:1200px !important;
    margin:auto;
}

footer{
    visibility:hidden;
}

h1{
    text-align:center;
}

.result-card{
    border-radius:15px;
    padding:20px;
    background:white;
    box-shadow:0px 5px 20px rgba(0,0,0,.1);
}
"""

# ==========================================================
# Example Images
# ==========================================================

EXAMPLE_IMAGES = [
    # "examples/cat.jpg",
    # "examples/dog.jpg",
    # "examples/ship.jpg",
]