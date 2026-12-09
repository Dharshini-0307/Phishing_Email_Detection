```python
import os
import joblib

from flask import Flask, render_template, request

from preprocessing import clean_email
from risk_assessment import assess_risk


app = Flask(__name__)

# Project directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Model location
MODEL_PATH = os.path.join(
    BASE_DIR,
    "model",
    "phishing_model.pkl"
)

# Load trained machine learning model
if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError(
        "Model not found. Please run train_model.py first."
    )

model = joblib.load(MODEL_PATH)


@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        # Get email input
        email = request.form.get("email", "").strip()

        if not email:
            return render_template(
                "index.html",
                error="Please enter email content."
            )

        # --------------------------------
        # MODULE 1: PREPROCESSING
        # --------------------------------

        cleaned_email = clean_email(email)

        # --------------------------------
        # MODULE 2: MACHINE LEARNING
        # --------------------------------

        prediction = model.predict([cleaned_email])[0]

        # --------------------------------
        # MODULE 3: RISK ASSESSMENT
        # --------------------------------

        risk = assess_risk(email)

        score = int(risk["risk_score"])
        level = risk["risk_level"]
        reasons = risk["reasons"]

        # Keep score within 0-100
        score = max(0, min(score, 100))

        # --------------------------------
        # MODULE 4: FINAL SECURITY STATUS
        # --------------------------------

        if prediction == "Phishing":

            final_status = "WARNING: Potential Phishing Email"

        elif level == "HIGH RISK":

            final_status = "WARNING: High Risk Email"

        elif level == "MEDIUM RISK":

            final_status = "CAUTION: Suspicious Email"

        else:

            final_status = "Email Appears Legitimate"

        # --------------------------------
        # DISPLAY ALL MODULE RESULTS
        # --------------------------------

        return render_template(

            "index.html",

            # Module 1
            email=email,
            cleaned_email=cleaned_email,

            # Module 2
            result=prediction,
            prediction=prediction,

            # Module 3
            score=score,
            level=level,
            reasons=reasons,

            # Module 4
            final_status=final_status,

            analyzed=True
        )

    return render_template("index.html")


if __name__ == "__main__":

    app.run(debug=False)
```
