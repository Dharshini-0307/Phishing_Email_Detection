
import re

def clean_email(text):
    """Clean email text before machine learning analysis."""

    text = str(text).lower()

    # Remove URLs
    text = re.sub(r'https?://\S+|www\.\S+', '', text)

    # Remove email addresses
    text = re.sub(r'\S+@\S+', '', text)

    # Remove HTML tags
    text = re.sub(r'<[^>]+>', '', text)

    # Remove special characters
    text = re.sub(r'[^a-z0-9\s]', ' ', text)

    # Remove extra spaces
    text = re.sub(r'\s+', ' ', text).strip()

    return text


if __name__ == "__main__":
    sample = "URGENT! Click www.example.com to claim your FREE prize!"

    print("Original Email:", sample)
    print("Cleaned Email:", clean_email(sample))
