import joblib
from src.preprocess import clean_text

model = joblib.load("model/sentiment_model.pkl")
vectorizer = joblib.load("model/vectorizer.pkl")


def predict_sentiment(review):
    review = clean_text(review)
    review_vector = vectorizer.transform([review])
    prediction = model.predict(review_vector)[0]
    return prediction