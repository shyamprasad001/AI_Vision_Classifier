"""
Prediction engine for AI Vision Classifier.
"""

import os
import numpy as np
import pandas as pd
import tensorflow as tf

from config import (
    MODEL_PATH,
    CLASS_NAMES
)

from utils import preprocess_image


# ==========================================================
# Load Model
# ==========================================================

if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError(
        f"Model not found at: {MODEL_PATH}"
    )

model = tf.keras.models.load_model(MODEL_PATH)


# ==========================================================
# Confidence Badge
# ==========================================================

def confidence_badge(confidence):
    """
    Returns a confidence label based on prediction score.
    """

    if confidence >= 90:
        return "🟢 Very High"

    elif confidence >= 75:
        return "🟡 High"

    elif confidence >= 50:
        return "🟠 Medium"

    else:
        return "🔴 Low"


# ==========================================================
# Predict Image
# ==========================================================

def predict_image(image):
    """
    Predict the class of an uploaded image.

    Returns:
        prediction_text
        top5_dataframe
        confidence
    """

    processed_image = preprocess_image(image)

    probabilities = model.predict(
        processed_image,
        verbose=0
    )[0]

    predicted_index = np.argmax(probabilities)

    predicted_class = CLASS_NAMES[predicted_index]

    confidence = float(
        probabilities[predicted_index] * 100
    )

    badge = confidence_badge(confidence)

    prediction_text = f"""
## 🎯 Prediction

**Class :** {predicted_class}

**Confidence :** {confidence:.2f}%

**Status :** {badge}
"""

    prediction_list = []

    for index, probability in enumerate(probabilities):

        prediction_list.append({

            "Class": CLASS_NAMES[index],

            "Probability (%)": round(
                float(probability * 100),
                2
            )

        })

    df = pd.DataFrame(prediction_list)

    df = df.sort_values(
        by="Probability (%)",
        ascending=False
    )

    top5 = df.head(5).reset_index(drop=True)

    return (
        prediction_text,
        top5,
        probabilities
    )
    