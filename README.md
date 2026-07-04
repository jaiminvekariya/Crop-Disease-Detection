# 🌱 Crop Disease Detection

![Python](https://img.shields.io/badge/Python-3.x-blue)
![TensorFlow](https://img.shields.io/badge/TensorFlow-Deep%20Learning-orange)
![Flask](https://img.shields.io/badge/Flask-Web%20App-black)
![License](https://img.shields.io/badge/License-MIT-green)

A Deep Learning-based Crop Disease Detection System that identifies plant diseases from leaf images using **Convolutional Neural Networks (CNNs)**. The project provides a simple Flask web application where users can upload leaf images and receive disease predictions.

---

## 📌 Table of Contents

- Overview
- Features
- Problem Statement
- Project Workflow
- Model Architecture
- Supported Crops & Diseases
- Technologies Used
- Installation
- Usage
- Project Structure
- Future Improvements
- Advantages
- Dataset
- Contributing
- License

---

# 📖 Overview

Agriculture plays a vital role in the global economy, and plant diseases significantly affect crop productivity and quality. Early disease detection enables farmers to take preventive measures and reduce crop losses.

This project leverages **Deep Learning** and **Computer Vision** to automatically detect crop diseases from leaf images. A trained CNN model classifies uploaded images into predefined disease categories.

---

# 🎯 Features

- 🌿 Detect crop diseases from leaf images
- 🧠 CNN-based Deep Learning model
- 📷 Image upload through Flask Web Application
- ⚡ Fast disease prediction
- 📈 High accuracy using Transfer Learning
- 💻 Simple and user-friendly interface

---

# ❗ Problem Statement

Crop diseases reduce agricultural productivity and cause economic losses worldwide. Traditional disease diagnosis requires expert knowledge and can be time-consuming.

The objective of this project is to develop an AI-powered system capable of automatically identifying diseases from leaf images, helping farmers detect diseases quickly and accurately.

---

# 🔄 Project Workflow

```
Leaf Image
      │
      ▼
Image Preprocessing
      │
      ▼
Feature Extraction (CNN)
      │
      ▼
Model Prediction
      │
      ▼
Disease Classification
      │
      ▼
Display Result on Flask Web App
```

---

# 🧠 Model Architecture

The project uses **Convolutional Neural Networks (CNN)** with Transfer Learning.

### Model Components

- Convolution Layers
- Max Pooling Layers
- Batch Normalization
- Dropout Layers
- Fully Connected Layers
- Softmax Classification

### Transfer Learning

The CNN uses **pre-trained AlexNet weights** for feature extraction, improving accuracy while reducing training time.

---

# ⚙️ Project Pipeline

## 1. Image Acquisition

- Capture or upload leaf images
- White background improves segmentation

## 2. Image Preprocessing

- Resize images
- Normalize pixel values
- Batch Normalization

## 3. Feature Extraction

CNN automatically extracts important visual features such as:

- Texture
- Color
- Shape
- Disease spots

## 4. Model Training

The model is trained using:

- CNN
- Transfer Learning
- Adam Optimizer
- Cross Entropy Loss

## 5. Disease Classification

The trained model predicts the disease class of the uploaded image.

## 6. Flask Web Application

Users upload an image and receive the predicted disease.

---

# 🌾 Supported Crops

The model currently supports **15 different crops** with **38 disease classes**.

### Crop List

*(Replace with your image)*

<img src="static/Screenshot_3.png" width="700">

---

# 🍂 Supported Disease Classes

*(Replace with your image)*

<img src="static/Screenshot_2.png" width="700">

---

# 🛠 Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Programming Language |
| TensorFlow | Deep Learning Backend |
| Keras | Neural Network API |
| Flask | Web Framework |
| OpenCV | Image Processing |
| NumPy | Numerical Computing |
| Pandas | Data Processing |
| Matplotlib | Visualization |
| HTML | Frontend |
| CSS | Styling |
| JavaScript | Client-side Interaction |
| Git | Version Control |
| GitHub | Repository Hosting |
| Google Colab | Model Training |
| Kaggle | Dataset |

---

# 📂 Project Structure

```
Crop-Disease-Detection/
│
├── model/
│   ├── trained_model.h5
│
├── static/
│   ├── css/
│   ├── js/
│   ├── Screenshot_2.png
│   ├── Screenshot_3.png
│
├── templates/
│   ├── index.html
│
├── app.py
├── requirements.txt
├── README.md
└── Procfile
```

---

# 🚀 Installation

## Clone Repository

```bash
git clone https://github.com/yourusername/Crop-Disease-Detection.git

cd Crop-Disease-Detection
```

## Create Virtual Environment

```bash
python -m venv venv
```

### Windows

```bash
venv\Scripts\activate
```

### Linux/Mac

```bash
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run Application

```bash
python app.py
```

Open your browser and visit:

```
http://127.0.0.1:5000
```

---

# 📸 Demo

Upload a leaf image

↓

Model processes image

↓

Disease prediction displayed

*(Add screenshots or GIF here.)*

---

# 📊 Dataset

The project uses the **PlantVillage Dataset**.

Dataset Link:

https://datasetsearch.research.google.com/search?query=plant-diseasesdataset

---

# ✅ Advantages

- Fast disease detection
- Reduces manual effort
- Improves farming productivity
- Supports precision agriculture
- Easy-to-use web interface

---

# 🔮 Future Improvements

- Disease treatment recommendations
- Fertilizer suggestions
- Multi-language support
- Mobile Application
- Real-time camera detection
- Additional crop support
- Cloud deployment (AWS/Azure/GCP)

---

# 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create a feature branch

```bash
git checkout -b feature-name
```

3. Commit your changes

```bash
git commit -m "Added new feature"
```

4. Push to GitHub

```bash
git push origin feature-name
```

5. Create a Pull Request

---

# 📄 License

This project is licensed under the PIET License.

---

# 👨‍💻 Author

**Jaimin Vekariya**

AI & Machine Learning Enthusiast

GitHub: https://github.com/jaiminvekariya

LinkedIn: https://linkedin.com/in/

---

## ⭐ If you found this project useful, don't forget to Star the repository!