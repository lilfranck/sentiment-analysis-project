
import streamlit as st
from backend.model import analyze_sentiment

st.set_page_config(
    page_title="Multilingual Sentiment Analysis",
    page_icon="💬",
    layout="centered"
)

st.title("💬 Multilingual Sentiment Analysis")

st.write(
    "Analyze the sentiment of a text using a pretrained "
    "multilingual machine learning model."
)

st.divider()

text = st.text_area(
    "Enter your text:",
    placeholder="Example: I really love this application!",
    height=150
)

if st.button("Analyze sentiment", type="primary"):

    if not text.strip():
        st.warning("Please enter some text.")

    else:
        try:
            with st.spinner("Analyzing..."):
                result = analyze_sentiment(text)

            sentiment = result["sentiment"].lower()

            st.subheader("Analysis result")

            if sentiment == "positive":
                st.success(f"Detected sentiment: {sentiment.upper()}")
            elif sentiment == "negative":
                st.error(f"Detected sentiment: {sentiment.upper()}")
            else:
                st.info(f"Detected sentiment: {sentiment.upper()}")

            st.subheader("Confidence scores")

            for item in result["scores"]:
                score = item["score"]

                st.write(
                    f"**{item['label'].upper()}: {score * 100:.2f}%**"
                )
                st.progress(score)

        except Exception as error:
            st.error(f"Analysis failed: {error}")

st.divider()

st.caption(
    "Academic project — Sentiment Analysis using a pretrained "
    "multilingual model."
)
