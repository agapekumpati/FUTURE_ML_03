import re
import string
import nltk

from nltk.corpus import stopwords

# Download stopwords (runs only first time)
nltk.download("stopwords", quiet=True)

stop_words = set(stopwords.words("english"))


def clean_text(text):
    """
    Clean resume text for NLP.
    """

    if not isinstance(text, str):
        return ""

    # Lowercase
    text = text.lower()

    # Remove HTML tags
    text = re.sub(r"<.*?>", " ", text)

    # Remove URLs
    text = re.sub(r"http\S+|www\S+", " ", text)

    # Remove numbers
    text = re.sub(r"\d+", " ", text)

    # Remove punctuation
    text = text.translate(str.maketrans("", "", string.punctuation))

    # Remove extra spaces
    text = re.sub(r"\s+", " ", text)

    # Remove stopwords
    words = [
        word
        for word in text.split()
        if word not in stop_words
    ]

    return " ".join(words)