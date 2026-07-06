import re

def clean_text(text):
    """
    Cleans the input text by:
    1. Converting to lowercase
    2. Removing URLs
    3. Removing special characters and numbers
    4. Removing extra spaces
    """

    # Convert text to lowercase
    text = text.lower()

    # Remove URLs
    text = re.sub(r"http\S+", "", text)

    # Remove special characters and numbers
    text = re.sub(r"[^a-zA-Z\s]", "", text)

    # Remove extra spaces
    text = " ".join(text.split())

    return text

if __name__ == "__main__":
    sample = "I LOVE this Phone!!! Visit https://google.com 😍"
    print("Original :", sample)
    print("Cleaned  :", clean_text(sample))