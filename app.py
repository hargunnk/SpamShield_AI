from flask import Flask, render_template, request
import joblib
import os

app = Flask(__name__)

# Load Model and Vectorizer
model = joblib.load("spam_model.pkl")
vectorizer = joblib.load("tfidf_vectorizer.pkl")


# Home Page
@app.route("/")
def home():
    return render_template("index.html")


# Prediction
@app.route("/predict", methods=["POST"])
def predict():

    # Get text from textarea
    message = request.form["message"]

    # Convert text into TF-IDF features
    message_vector = vectorizer.transform([message])

    # Predict
    prediction = model.predict(message_vector)

    # Confidence score
    probability = model.predict_proba(message_vector)
    confidence = round(max(probability[0]) * 100, 2)

    # Result
    if prediction[0] == 0:
        result = "Spam Mail"
    else:
        result = "Safe Message"

    return render_template(
        "index.html",
        prediction=result,
        confidence=confidence,
        message=message
    )


if __name__ == "__main__":
    # Get the port from Render's environment, default to 5000 for local development
    port = int(os.environ.get("PORT", 5000))
    # Bind to 0.0.0.0 so Render can expose the port
    app.run(host="0.0.0.0", port=port, debug=False)
