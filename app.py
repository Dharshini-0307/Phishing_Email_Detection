
from flask import Flask, render_template, request
import joblib
import os

from preprocessing import clean_email
from risk_assessment import assess_risk


app = Flask(__name__)

MODEL_PATH = "model/phishing_model.pkl"

# Load trained model
if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError(
        "Model not found. Run python train_model.py first."
    )

model = joblib.load(MODEL_PATH)


@app.route("/", methods=["GET", "POST"])
@app.route("/analyze", methods=["POST"])
def home():

    if request.method == "POST":

        email = (
            request.form.get("email")
            or request.form.get("email_content")
            or request.form.get("message")
            or ""
        ).strip()

        if not email:
            return render_template(
                "index.html",
                error="Please enter email content."
            )

        # Step 1: Preprocessing
        cleaned_email = clean_email(email)

        # Step 2: Machine Learning Prediction
        prediction = model.predict([cleaned_email])[0]

        # Step 3: Risk Assessment
        risk = assess_risk(email)

        # Step 4: Display Results
        return render_template(
            "index.html",
            prediction=prediction,
            result=prediction,
            risk_score=risk["risk_score"],
            risk_level=risk["risk_level"],
            reasons=risk["reasons"],
            email_content=email,
            cleaned_email=cleaned_email,
            analyzed=True
        )

    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)
