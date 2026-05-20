import os
import time
import pandas as pd
import matplotlib.pyplot as plt
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers

# ==========================================================
# TensorFlow Version
# ==========================================================

print("=" * 60)
print("TensorFlow Version:", tf.__version__)
print("=" * 60)

# ==========================================================
# Create Required Folders
# ==========================================================

os.makedirs("model", exist_ok=True)
os.makedirs("outputs", exist_ok=True)

# ==========================================================
# CIFAR-10 Classes
# ==========================================================

class_names = [
    "airplane",
    "automobile",
    "bird",
    "cat",
    "deer",
    "dog",
    "frog",
    "horse",
    "ship",
    "truck"
]

# ==========================================================
# Load Dataset
# ==========================================================

print("\nLoading CIFAR-10 Dataset...\n")

(x_train, y_train), (x_test, y_test) = keras.datasets.cifar10.load_data()

print("Training Images :", x_train.shape)
print("Training Labels :", y_train.shape)
print("Testing Images  :", x_test.shape)
print("Testing Labels  :", y_test.shape)

# ==========================================================
# Normalize Images
# ==========================================================

x_train = x_train.astype("float32") / 255.0
x_test = x_test.astype("float32") / 255.0

# ==========================================================
# Data Augmentation
# ==========================================================

data_augmentation = keras.Sequential([
    layers.RandomFlip("horizontal"),
    layers.RandomRotation(0.1),
    layers.RandomZoom(0.1),
])

# ==========================================================
# CNN Model
# ==========================================================

model = keras.Sequential([

    keras.Input(shape=(32, 32, 3)),

    data_augmentation,

    # -------------------------
    # Block 1
    # -------------------------
    layers.Conv2D(32, (3,3), padding="same", activation="relu"),
    layers.BatchNormalization(),

    layers.Conv2D(32, (3,3), padding="same", activation="relu"),
    layers.BatchNormalization(),

    layers.MaxPooling2D((2,2)),
    layers.Dropout(0.25),

    # -------------------------
    # Block 2
    # -------------------------
    layers.Conv2D(64, (3,3), padding="same", activation="relu"),
    layers.BatchNormalization(),

    layers.Conv2D(64, (3,3), padding="same", activation="relu"),
    layers.BatchNormalization(),

    layers.MaxPooling2D((2,2)),
    layers.Dropout(0.30),

    # -------------------------
    # Block 3
    # -------------------------
    layers.Conv2D(128, (3,3), padding="same", activation="relu"),
    layers.BatchNormalization(),

    layers.Conv2D(128, (3,3), padding="same", activation="relu"),
    layers.BatchNormalization(),

    layers.MaxPooling2D((2,2)),
    layers.Dropout(0.40),

    # -------------------------
    # Dense Layers
    # -------------------------
    layers.Flatten(),

    layers.Dense(256, activation="relu"),
    layers.Dropout(0.50),

    layers.Dense(10, activation="softmax")
])

# ==========================================================
# Model Summary
# ==========================================================

print("\n")
model.summary()

print("\nTotal Parameters :", model.count_params())

# ==========================================================
# Compile Model
# ==========================================================

model.compile(
    optimizer="adam",
    loss="sparse_categorical_crossentropy",
    metrics=["accuracy"]
)

# ==========================================================
# Callbacks
# ==========================================================

early_stop = keras.callbacks.EarlyStopping(
    monitor="val_loss",
    patience=5,
    restore_best_weights=True,
    verbose=1
)

checkpoint = keras.callbacks.ModelCheckpoint(
    filepath="model/cifar10_cnn.keras",
    monitor="val_accuracy",
    mode="max",
    save_best_only=True,
    verbose=1
)

reduce_lr = keras.callbacks.ReduceLROnPlateau(
    monitor="val_loss",
    factor=0.5,
    patience=3,
    verbose=1,
    min_lr=1e-6
)

# ==========================================================
# Train Model
# ==========================================================

print("\nStarting Training...\n")

start_time = time.time()

history = model.fit(
    x_train,
    y_train,
    validation_split=0.1,
    epochs=30,
    batch_size=64,
    callbacks=[
        early_stop,
        checkpoint,
        reduce_lr
    ],
    verbose=1
)

training_time = (time.time() - start_time) / 60

# ==========================================================
# Evaluate
# ==========================================================

print("\nEvaluating Model...\n")

loss, accuracy = model.evaluate(
    x_test,
    y_test,
    verbose=0
)

print("=" * 60)
print(f"Test Accuracy : {accuracy*100:.2f}%")
print(f"Test Loss     : {loss:.4f}")
print(f"Training Time : {training_time:.2f} minutes")
print("=" * 60)

# ==========================================================
# Save Training History
# ==========================================================

history_df = pd.DataFrame(history.history)

history_df.to_csv(
    "outputs/training_history.csv",
    index=False
)

# ==========================================================
# Accuracy Plot
# ==========================================================

plt.figure(figsize=(10,5))

plt.plot(
    history.history["accuracy"],
    label="Training Accuracy"
)

plt.plot(
    history.history["val_accuracy"],
    label="Validation Accuracy"
)

plt.title("Model Accuracy")
plt.xlabel("Epoch")
plt.ylabel("Accuracy")
plt.grid(True)
plt.legend()
plt.tight_layout()

plt.savefig("outputs/accuracy.png", dpi=300)

plt.show()

# ==========================================================
# Loss Plot
# ==========================================================

plt.figure(figsize=(10,5))

plt.plot(
    history.history["loss"],
    label="Training Loss"
)

plt.plot(
    history.history["val_loss"],
    label="Validation Loss"
)

plt.title("Model Loss")
plt.xlabel("Epoch")
plt.ylabel("Loss")
plt.grid(True)
plt.legend()
plt.tight_layout()

plt.savefig("outputs/loss.png", dpi=300)

plt.show()

# ==========================================================
# Finished
# ==========================================================

print("\nTraining Completed Successfully!")

print("\nGenerated Files:")

print("✔ model/cifar10_cnn.keras")
print("✔ outputs/accuracy.png")
print("✔ outputs/loss.png")
print("✔ outputs/training_history.csv")