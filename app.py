import streamlit as st
from sentiment_model import analyze_sentiment

st.set_page_config(page_title="Sentiment Analysis App")

st.title("🕵‍♂ Sentiment Analysis App")
st.write(
    "This app uses a pretrained NLP model to analyze sentiment "
    "(Positive or Negative) from user input text."
)

user_input = st.text_area("Enter your text here:")

if st.button("Analyze Sentiment"):
    if user_input.strip() == "":
        st.warning("Please enter some text.")
    else:
        label, score = analyze_sentiment(user_input)

        if label == "POSITIVE":
            st.success(f"Sentiment: {label} 😊")
        else:
            st.error(f"Sentiment: {label} 😞")

        st.write(f"Confidence Score: {score}")
