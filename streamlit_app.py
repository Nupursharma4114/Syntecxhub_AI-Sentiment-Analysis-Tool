import streamlit as st
from src.predict import predict_sentiment

st.set_page_config(
    page_title="AI Sentiment Analysis",
    page_icon="😊",
    layout="centered"
)

st.title("😊 AI Sentiment Analysis Tool")
st.write("Analyze whether a review is **Positive** or **Negative** using Machine Learning.")

review = st.text_area(
    "Enter your review",
    placeholder="Example: This phone is amazing!",
    height=180
)

if st.button("Analyze Sentiment"):

    if review.strip() == "":
        st.warning("⚠ Please enter a review.")

    else:
        prediction = predict_sentiment(review)

        st.subheader("Prediction")

        if prediction.lower() == "positive":
            st.success("😊 Positive Review")
            st.balloons()

        else:
            st.error("😞 Negative Review")