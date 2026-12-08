import os
import joblib

from flask import Flask, render_template, request

from preprocessing import clean_email
from risk_assessment import assess_risk


app = Flask(__name__)

# Project directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Model path
MODEL_PATH = os.path.join(
    BASE_DIR,
    "model",
    "phishing_model.pkl"
)

# Load trained model
if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError(
        "Model not found. Run train_model.py first."
    )

model = joblib.load(MODEL_PATH)


@app.route("/", methods=["GET", "POST"])
@app.route("/analyze", methods=["POST"])
def home():

    if request.method == "POST":

        # Get email input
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

        # MODULE 1: PREPROCESSING
        cleaned_email = clean_email(email)

        # MODULE 2: MACHINE LEARNING
        prediction = model.predict([cleaned_email])[0]

        # MODULE 3: RISK ASSESSMENT
        risk = assess_risk(email)

        risk_score = risk["risk_score"]
        risk_level = risk["risk_level"]
        reasons = risk["reasons"]

        # MODULE 4: FINAL SECURITY STATUS
        if prediction == "Phishing" or risk_level == "HIGH RISK":

            final_status = "WARNING: Potential Phishing Email"

        else:

            final_status = "Email appears Legitimate"

        # Display all modules
        return render_template(
            "index.html",

            email=email,
            cleaned_email=cleaned_email,

            result=prediction,
            prediction=prediction,

            score=risk_score,
            level=risk_level,

            risk_score=risk_score,
            risk_level=risk_level,

            reasons=reasons,

            final_status=final_status,

            analyzed=True
        )

    return render_template("index.html")


if __name__ == "__main__":

    app.run(debug=False)
