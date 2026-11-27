
import re


def assess_risk(email):

    email = str(email).lower()

    risk_score = 0
    reasons = []

    suspicious_keywords = [
        "urgent",
        "verify your account",
        "password",
        "free prize",
        "claim now",
        "click here",
        "bank account",
        "winner",
        "limited time",
        "suspended account"
    ]

    # Check suspicious words
    for keyword in suspicious_keywords:
        if keyword in email:
            risk_score += 10
            reasons.append(
                f"Suspicious keyword: {keyword}"
            )

    # Check URLs
    urls = re.findall(
        r'https?://\S+|www\.\S+',
        email
    )

    if urls:
        risk_score += 20
        reasons.append("Contains URL")

    # Check urgency
    if "immediately" in email or "act now" in email:
        risk_score += 10
        reasons.append("Urgent language detected")

    # Limit score to 100
    risk_score = min(risk_score, 100)

    if risk_score >= 60:
        risk_level = "HIGH RISK"

    elif risk_score >= 30:
        risk_level = "MEDIUM RISK"

    else:
        risk_level = "LOW RISK"

    return {
        "risk_score": risk_score,
        "risk_level": risk_level,
        "reasons": reasons
    }


if __name__ == "__main__":

    sample_email = (
        "URGENT! Click here to claim your free prize!"
    )

    result = assess_risk(sample_email)

    print("Risk Score:", result["risk_score"])
    print("Risk Level:", result["risk_level"])
    print("Reasons:", result["reasons"])
