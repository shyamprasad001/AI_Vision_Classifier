# 🧠 AI Vision Classifier

A deep learning-based image classification web application built using **TensorFlow**, **Keras**, and **Gradio**. The application classifies images into one of the **10 CIFAR-10 categories** using a Convolutional Neural Network (CNN).

> **Current Model:** CNN trained on CIFAR-10  
> **Future Upgrade:** MobileNetV2 (Transfer Learning)

---

## 📌 Features

- 📤 Upload images from your computer
- 🖼 Automatic image preprocessing
- 🤖 CNN-based image classification
- 📊 Top-5 prediction probabilities
- 📈 Interactive probability chart
- 🎯 Confidence score with prediction
- 🖥 Modern Gradio interface
- 📱 Responsive web application
- ☁ Ready for Hugging Face Spaces deployment

---

## 📸 Application Preview

### Home Screen

> Add screenshot here

```
screenshots/home.png
```

---

### Prediction Screen

> Add screenshot here

```
screenshots/prediction.png
```

---

## 📂 Project Structure

```
AI_Vision_Classifier/
│
├── app.py                     # Main Gradio Application
├── predictor.py               # Prediction Engine
├── utils.py                   # Image Processing
├── config.py                  # Configuration
├── train_model.py             # CNN Training Script
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
│
├── model/
│   └── cifar10_cnn.keras
│
├── assets/
│   ├── banner.png
│   ├── architecture.png
│   └── logo.png
│
├── examples/
│   ├── airplane.jpg
│   ├── automobile.jpg
│   ├── bird.jpg
│   ├── cat.jpg
│   ├── deer.jpg
│   ├── dog.jpg
│   ├── frog.jpg
│   ├── horse.jpg
│   ├── ship.jpg
│   └── truck.jpg
│
├── screenshots/
│   ├── home.png
│   ├── prediction.png
│   └── mobile.png
│
└── outputs/
    ├── accuracy.png
    └── loss.png
```

---

## 🧠 Model Information

| Property | Value |
|----------|-------|
| Model | Convolutional Neural Network (CNN) |
| Framework | TensorFlow / Keras |
| Dataset | CIFAR-10 |
| Classes | 10 |
| Input Size | 32 × 32 × 3 |
| Output | Softmax Probability |
| Optimizer | Adam |
| Loss Function | Sparse Categorical Crossentropy |

---

## 📦 CIFAR-10 Classes

The model can classify the following categories:

- ✈ Airplane
- 🚗 Automobile
- 🐦 Bird
- 🐱 Cat
- 🦌 Deer
- 🐶 Dog
- 🐸 Frog
- 🐴 Horse
- 🚢 Ship
- 🚚 Truck

---

## 🏗 Model Architecture

```
Input Image
      │
      ▼
Resize (32×32)
      │
      ▼
Normalization
      │
      ▼
Conv2D (32 Filters)
      │
      ▼
MaxPooling
      │
      ▼
Conv2D (64 Filters)
      │
      ▼
MaxPooling
      │
      ▼
Flatten
      │
      ▼
Dense (128)
      │
      ▼
Dense (10)
      │
      ▼
Softmax Output
```

---

## ⚙ Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/AI_Vision_Classifier.git
```

Move into the project folder:

```bash
cd AI_Vision_Classifier
```

---

### Create Virtual Environment (Optional)

Windows

```bash
python -m venv venv
venv\Scripts\activate
```

Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

---

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶ Running the Application

```bash
python app.py
```

Open your browser and visit:

```
http://127.0.0.1:7860
```

---

## 🏋 Training the Model

To train the CNN model:

```bash
python train_model.py
```

The trained model will be saved in:

```
model/cifar10_cnn.keras
```

---

## 🧪 Prediction Workflow

```
Upload Image
      │
      ▼
Image Validation
      │
      ▼
RGB Conversion
      │
      ▼
Resize to 32×32
      │
      ▼
Normalize Pixels
      │
      ▼
CNN Prediction
      │
      ▼
Top-5 Probabilities
      │
      ▼
Display Results
```

---

## 📊 Outputs

The application displays:

- Predicted Class
- Confidence Score
- Top-5 Predictions
- Probability Chart

Training generates:

- Accuracy Graph
- Loss Graph

These are stored in:

```
outputs/
```

---

## 🛠 Technologies Used

- Python
- TensorFlow
- Keras
- Gradio
- NumPy
- Pandas
- Pillow
- Plotly

---

## 🌐 Deployment

The application is designed for deployment on:

- Hugging Face Spaces
- GitHub
- Local Machine

---

## 🚀 Future Improvements

- MobileNetV2 Integration
- EfficientNet Support
- Webcam Image Classification
- Drag & Drop Interface
- Confidence Gauge
- Dark Mode
- Batch Prediction
- Model Selection
- Image History
- Download Prediction Report

---

## 📚 Learning Outcomes

This project demonstrates:

- Deep Learning
- Convolutional Neural Networks
- Image Preprocessing
- TensorFlow Model Training
- Gradio Web Applications
- Machine Learning Deployment
- Modular Python Project Structure

---

## 📄 License

This project is licensed under the **MIT License**.

---

## 👨‍💻 Author

**Shyam Mantri**

Computer Science Engineering Student

AI & Machine Learning Enthusiast

GitHub: https://github.com/shyamprasad001

LinkedIn: https://linkedin.com/in/shyam-mantri

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.

It helps others discover the project and supports future development.
