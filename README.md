# SpamShield AI 🛡️

SpamShield AI is a machine learning web application built with Flask that classifies text messages or emails as either **Spam** or **Safe**. It uses a pre-trained scikit-learn Logistic Regression model and a TF-IDF vectorizer to analyze the input text and provide a prediction along with a confidence score.

## Features
- **Real-time Prediction:** Enter any message and instantly see if it's spam.
- **Confidence Scoring:** Displays the percentage confidence of the model's prediction.
- **Production-Ready:** Configured to run on modern cloud platforms (like Render) using Gunicorn.

## Tech Stack
- **Backend:** Python, Flask, Gunicorn
- **Machine Learning:** Scikit-Learn (v1.6.1), Joblib, TF-IDF Vectorization
- **Frontend:** HTML/CSS (Jinja2 Templates)

## Local Setup

1. **Clone the repository**
   ```bash
   git clone [https://github.com/hargunnk/SpamShield_AI.git](https://github.com/hargunnk/SpamShield_AI.git)
   cd SpamShield_AI
