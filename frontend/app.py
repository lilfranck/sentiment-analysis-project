
import streamlit as st
import requests

# Configuration de la page
st.set_page_config(
    page_title="Multilingual Sentiment Analysis",
    page_icon="💬",
    layout="centered"
)

# Adresse de notre API FastAPI
API_URL = "http://127.0.0.1:8000/analyze"

# Titre
st.title("💬 Multilingual Sentiment Analysis")

st.write(
    "Analyze the sentiment of a text using a pretrained "
    "multilingual machine learning model."
)

st.divider()

# Zone de saisie
text = st.text_area(
    "Enter your text:",
    placeholder="Example: I really love this application!",
    height=150
)

# Bouton d'analyse
if st.button("Analyze sentiment", type="primary"):

    if not text.strip():
        st.warning("Please enter some text first.")

    else:
        try:
            with st.spinner("Analyzing your text..."):

                response = requests.post(
                    API_URL,
                    json={"text": text},
                    timeout=120
                )

            if response.status_code == 200:
                result = response.json()

                st.success("Analysis completed!")

                st.subheader("Analysis result")

                sentiment = result["sentiment"].lower()

                if sentiment == "positive":
                    st.success(f"Detected sentiment: {sentiment.upper()}")
                elif sentiment == "negative":
                    st.error(f"Detected sentiment: {sentiment.upper()}")
                else:
                    st.info(f"Detected sentiment: {sentiment.upper()}")

                st.subheader("Confidence scores")

                for item in result["scores"]:
                    label = item["label"].upper()
                    score = item["score"]

                    st.write(f"**{label}: {score * 100:.2f}%**")
                    st.progress(score)

            else:
                st.error(
                    f"API error: {response.status_code} - "
                    f"{response.text}"
                )

        except requests.exceptions.ConnectionError:
            st.error(
                "Cannot connect to the API. "
                "Make sure the FastAPI server is running."
            )

        except requests.exceptions.RequestException as error:
            st.error(f"Request failed: {error}")

st.divider()

st.caption(
    "Academic project — Sentiment Analysis using a pretrained "
    "multilingual model."
)
