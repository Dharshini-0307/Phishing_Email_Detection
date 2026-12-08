import os
import joblib

from flask import Flask, render_template, request

from preprocessing import clean_email
from risk_assessment import assess_risk


app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.join(
    BASE_DIR,
    "model",
    "phishing_model.pkl"
)

model = joblib.load(MODEL_PATH)


@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        email = request.form.get("email", "").strip()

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
        if prediction == "Phishing":
            final_status = "WARNING: Potential Phishing Email"

        elif risk_level == "HIGH RISK":
            final_status = "WARNING: High Risk Email"

        elif risk_level == "MEDIUM RISK":
            final_status = "CAUTION: Suspicious Email"

        else:
            final_status = "Email Appears Legitimate"

        return render_template(
            "index.html",

            email=email,
            cleaned_email=cleaned_email,

            result=prediction,

            score=risk_score,
            level=risk_level,

            final_status=final_status,

            reasons=reasons,
            analyzed=True
        )

    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=False)
