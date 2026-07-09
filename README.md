# 🛡️ SpamShield AI

<div align="center">

### Intelligent Email & SMS Spam Detection System

A Machine Learning-powered web application that classifies Email and SMS messages as **Spam** or **Safe (Ham)** in real time.

🌐 **Live Demo:** https://spamshield-001.onrender.com

</div>

---

## 📖 Overview

SpamShield AI is a lightweight and efficient Machine Learning web application developed using **Python**, **Flask**, and **Scikit-learn**. It detects spam messages by analyzing the text content using **Natural Language Processing (NLP)** techniques.

The application converts user input into numerical features using **TF-IDF Vectorization**, and a trained **Logistic Regression** model predicts whether the message is **Spam** or **Safe (Ham)**. The prediction is displayed instantly with a confidence score through a modern and responsive user interface.

---

## 🚀 Live Demo

**Try the application here:**

👉 https://spamshield-001.onrender.com

---

## ✨ Features

- 📩 Detects Spam and Safe (Ham) messages
- ⚡ Real-time prediction
- 📊 Displays confidence score
- 🤖 Machine Learning-based classification
- 🧠 TF-IDF text vectorization
- 🎨 Modern Glassmorphism UI
- 📱 Responsive design
- 🌐 Flask web deployment
- 🧹 Simple and intuitive interface

---

## 🛠️ Tech Stack

### Frontend
- HTML5
- CSS3
- JavaScript
- Font Awesome

### Backend
- Python
- Flask

### Machine Learning
- Scikit-learn
- Logistic Regression
- TF-IDF Vectorizer
- Joblib

---

## 📂 Project Structure

```text
SpamShield_AI/
│
├── app.py
├── spam_model.pkl
├── tfidf_vectorizer.pkl
├── requirements.txt
│
├── templates/
│   └── index.html
│
├── static/
│   ├── style.css
│   └── script.js
│
└── README.md
```

---

## ⚙️ How It Works

```text
User
   │
   ▼
Enter Email/SMS Message
   │
   ▼
Flask Receives Input
   │
   ▼
Text Preprocessing
   │
   ▼
TF-IDF Vectorization
   │
   ▼
Logistic Regression Model
   │
   ▼
Spam / Safe Prediction
   │
   ▼
Confidence Score
   │
   ▼
Display Result
```

---

## 🧠 Machine Learning Workflow

- Load trained Logistic Regression model
- Accept user input
- Convert text into TF-IDF vectors
- Predict Spam or Safe message
- Calculate confidence score
- Display prediction on the webpage

---

## 📸 Screenshots

Add screenshots of your project here.

```
screenshots/
│
├── home.png
├── spam_prediction.png
└── safe_prediction.png
```

---

## 🚀 Installation

### Clone Repository

```bash
git clone https://github.com/your-username/SpamShield-AI.git
```

### Move into Project

```bash
cd SpamShield-AI
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Flask App

```bash
python app.py
```

Open your browser and visit:

```
http://127.0.0.1:5000
```

---

## 📊 Model Details

| Component | Description |
|-----------|-------------|
| Algorithm | Logistic Regression |
| Feature Extraction | TF-IDF |
| Problem Type | Binary Classification |
| Input | Email / SMS Text |
| Output | Spam or Safe (Ham) |

---

## 🎯 Future Improvements

- 🔹 Deep Learning models (LSTM/BERT)
- 🔹 Phishing URL detection
- 🔹 Multi-language spam detection
- 🔹 Email attachment analysis
- 🔹 REST API support
- 🔹 User authentication
- 🔹 Prediction history dashboard
- 🔹 Dark/Light theme toggle

---

## 👨‍💻 Developed By

**Hargunn Kaur**

Machine Learning • Python • Flask • Web Development

---

## 📄 License

This project is developed for educational and learning purposes.

---

## ⭐ Support

If you found this project helpful:

⭐ Star the repository

🍴 Fork the repository

📢 Share it with others

---

<div align="center">

### Thank you for visiting SpamShield AI!

**Detect Spam Smarter. Stay Safe.**

🌐 Live Demo: https://spamshield-001.onrender.com

</div>
