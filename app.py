"""
Main Gradio application for AI Vision Classifier.
"""

import gradio as gr
import pandas as pd
import plotly.express as px

from config import (
    APP_NAME,
    APP_TITLE,
    APP_DESCRIPTION,
    CSS,
    EXAMPLE_IMAGES
)

from predictor import predict_image


# ==========================================================
# Prediction Wrapper
# ==========================================================

def classify(image):
    """
    Handles UI prediction.
    """

    if image is None:
        empty = pd.DataFrame(
            columns=["Class", "Probability (%)"]
        )

        return (
            "## Please upload an image.",
            empty,
            None
        )

    prediction_text, top5, probabilities = predict_image(image)

    fig = px.bar(
        top5,
        x="Class",
        y="Probability (%)",
        text="Probability (%)",
        title="Top 5 Prediction Probabilities"
    )

    fig.update_layout(
        xaxis_title="Class",
        yaxis_title="Probability (%)",
        yaxis=dict(range=[0, 100]),
        template="plotly_white",
        height=420
    )

    return (
        prediction_text,
        top5,
        fig
    )


# ==========================================================
# Build UI
# ==========================================================

with gr.Blocks(
    title=APP_NAME
) as demo:

    gr.Markdown(APP_TITLE)

    gr.Markdown(APP_DESCRIPTION)

    gr.Markdown("---")

    with gr.Row():

        # =============================
        # LEFT PANEL
        # =============================

        with gr.Column(scale=1):

            gr.Markdown("## 📤 Upload Image")

            input_image = gr.Image(
                type="pil",
                label="Choose an Image",
                height=350
            )

            with gr.Row():

                predict_btn = gr.Button(
                    "🚀 Predict",
                    variant="primary"
                )

                clear_btn = gr.ClearButton(
                    components=[input_image]
                )

        # =============================
        # RIGHT PANEL
        # =============================

        with gr.Column(scale=1):

            prediction_output = gr.Markdown(
                "### Waiting for prediction..."
            )

            prediction_table = gr.Dataframe(
                headers=[
                    "Class",
                    "Probability (%)"
                ],
                interactive=False
            )

    gr.Markdown("---")

    probability_chart = gr.Plot()

    gr.Markdown("---")

    gr.Markdown(
        """
## About

**Model:** CNN

**Dataset:** CIFAR-10

**Framework:** TensorFlow + Gradio

Upload any image to see which CIFAR-10 class the model predicts.
"""
    )

    # ======================================================
    # Example Images
    # ======================================================

    if len(EXAMPLE_IMAGES) > 0:

        gr.Markdown("## Example Images")

        gr.Examples(
            examples=EXAMPLE_IMAGES,
            inputs=input_image
        )

    # ======================================================
    # EVENTS (Must be inside Blocks)
    # ======================================================

    predict_btn.click(
        fn=classify,
        inputs=input_image,
        outputs=[
            prediction_output,
            prediction_table,
            probability_chart
        ]
    )

    input_image.change(
        fn=classify,
        inputs=input_image,
        outputs=[
            prediction_output,
            prediction_table,
            probability_chart
        ]
    )


# ==========================================================
# Launch
# ==========================================================

if __name__ == "__main__":

    demo.queue().launch(
        theme=gr.themes.Soft(),
        css=CSS
    )