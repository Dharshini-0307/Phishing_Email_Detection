```python
import os
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report

from preprocessing import clean_email


# Get project directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Dataset and model paths
DATA_PATH = os.path.join(BASE_DIR, "dataset", "emails.csv")

MODEL_DIR = os.path.join(BASE_DIR, "model")

MODEL_PATH = os.path.join(
    MODEL_DIR,
    "phishing_model.pkl"
)


def find_column(columns, possible_names):

    for name in possible_names:
        for column in columns:

            if column.lower().strip() == name:
                return column

    return None


def train_model():

    print("Loading Dataset...")

    # Check dataset availability
    if not os.path.exists(DATA_PATH):
        raise FileNotFoundError(
            f"Dataset not found: {DATA_PATH}"
        )

    # Load dataset
    df = pd.read_csv(DATA_PATH)

    print("Dataset Columns:", df.columns.tolist())

    # Identify text and label columns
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
            "Dataset must contain email text and label columns."
        )

    # Remove missing values
    df = df[[text_column, label_column]].dropna()

    # Clean email text
    X = df[text_column].apply(clean_email)

    labels = df[label_column]

    # Convert labels
    def convert_label(value):

        value = str(value).strip().lower()

        if value in ["1", "phishing", "spam", "malicious"]:
            return "Phishing"

        elif value in ["0", "legitimate", "ham", "safe", "normal"]:
            return "Legitimate"

        else:
            raise ValueError(
                f"Unknown dataset label: {value}"
            )

    y = labels.apply(convert_label)

    # Check dataset classes
    if y.nunique() < 2:

        raise ValueError(
            "Dataset must contain both Phishing and Legitimate emails."
        )

    print("Dataset Loaded Successfully!")

    print("Total Emails:", len(df))

    print("Training Model...")

    # Split dataset
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    # Create machine learning pipeline
    model = Pipeline([
        (
            "tfidf",
            TfidfVectorizer(max_features=5000)
        ),
        (
            "classifier",
            MultinomialNB()
        )
    ])

    # Train model
    model.fit(X_train, y_train)

    # Predict results
    predictions = model.predict(X_test)

    # Calculate accuracy
    accuracy = accuracy_score(
        y_test,
        predictions
    )

    print("Model Training Completed!")

    print(
        "Accuracy:",
        round(accuracy * 100, 2),
        "%"
    )

    print(
        classification_report(
            y_test,
            predictions
        )
    )

    # Create model directory
    os.makedirs(
        MODEL_DIR,
        exist_ok=True
    )

    # Save trained model
    joblib.dump(
        model,
        MODEL_PATH
    )

    print("Model Saved Successfully!")

    print("Model Location:", MODEL_PATH)


if __name__ == "__main__":

    train_model()
```
