from flask import Flask, request, jsonify

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()
    email = data["email"]

    cleaned = preprocess(email)
    vec = vectorizer.transform([cleaned])

    prediction = model.predict(vec)[0]
    prob = model.predict_proba(vec)[0][1]   # phishing probability

    risk_score = int(prob * 100)

    if risk_score >= 70:
        risk_level = "High"
        status = "🚨 Dangerous - Do not click any links!"
    elif risk_score >= 40:
        risk_level = "Medium"
        status = "⚠️ Suspicious - Be careful"
    else:
        risk_level = "Low"
        status = "✅ Safe Email"

    return jsonify({
        "original": email,
        "cleaned": cleaned,
        "prediction": "Phishing" if prediction == 1 else "Legitimate",
        "risk_score": risk_score,
        "risk_level": risk_level,
        "final_status": status
    })
