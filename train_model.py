
import os
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report

from preprocessing import clean_email


DATA_PATH = "dataset/emails.csv"
MODEL_PATH = "model/phishing_model.pkl"


def find_column(columns, possible_names):
    for name in possible_names:
        for column in columns:
            if column.lower().strip() == name:
                return column
    return None


def train_model():

    print("Loading Dataset...")

    df = pd.read_csv(DATA_PATH)

    text_column = find_column(
        df.columns,
        ["email", "text", "message", "email text", "body"]
    )

    label_column = find_column(
        df.columns,
        ["label", "type", "category", "class", "email type"]
    )

    if text_column is None or label_column is None:
        raise ValueError(
            "Dataset must contain an email text column "
            "and a label column. Check emails.csv headers."
        )

    df = df[[text_column, label_column]].dropna()

    X = df[text_column].apply(clean_email)

    labels = df[label_column]

    def convert_label(value):
        value = str(value).strip().lower()

        if value in ["1", "phishing", "spam", "malicious"]:
            return "Phishing"

        if value in ["0", "legitimate", "ham", "safe", "normal"]:
            return "Legitimate"

        raise ValueError(f"Unknown dataset label: {value}")

    y = labels.apply(convert_label)

    if y.nunique() < 2:
        raise ValueError("Dataset must contain both classes.")

    print("Dataset Loaded Successfully!")
    print("Training Model...")

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    model = Pipeline([
        ("tfidf", TfidfVectorizer(max_features=5000)),
        ("classifier", MultinomialNB())
    ])

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)

    print("Model Training Completed!")
    print("Accuracy:", round(accuracy * 100, 2), "%")
    print(classification_report(y_test, predictions))

    os.makedirs("model", exist_ok=True)

    joblib.dump(model, MODEL_PATH)

    print("Model Saved Successfully!")


if __name__ == "__main__":
    train_model()
