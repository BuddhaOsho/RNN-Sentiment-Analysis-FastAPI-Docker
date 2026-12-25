import streamlit as st
import requests
import os

# Page configuration
st.set_page_config(
    page_title="Twitter Sentiment Analysis",
    page_icon="🧠",
    layout="centered"
)

# Deployed FastAPI backend URL
API_URL = os.getenv(
    "API_URL",
    "https://rnn-sentiment-fastapi-docker.onrender.com"
)

# Application title
st.title("🧠 Twitter Tweets Sentiment Analysis")

st.write("Predict whether a tweet is Negative, Neutral, or Positive.")

# User input
tweet = st.text_area(
    "Enter your tweet:",
    placeholder="Type your tweet here..."
)

# Prediction button
if st.button("Predict Sentiment"):

    if tweet.strip():

        try:
            # Send tweet to FastAPI backend
            with st.spinner("Analyzing sentiment..."):

                response = requests.post(
                    f"{API_URL.rstrip('/')}/predict",
                    json={"text": tweet},
                    timeout=60
                )

                response.raise_for_status()

                # Convert response to Python dictionary
                result = response.json()

            # Extract sentiment
            sentiment = result["sentiment"]

            # Display prediction
            if sentiment == "Positive":
                st.success(f"😊 Sentiment: {sentiment}")

            elif sentiment == "Negative":
                st.error(f"😞 Sentiment: {sentiment}")

            elif sentiment == "Neutral":
                st.info(f"😐 Sentiment: {sentiment}")

            else:
                st.write(f"Sentiment: {sentiment}")

            # Display confidence score
            if "confidence" in result:

                confidence = float(result["confidence"])

                st.write(
                    f"Confidence Score: {confidence:.2%}"
                )

        except requests.exceptions.ConnectionError:
            st.error(
                "Cannot connect to FastAPI. "
                "Please check whether your backend is running."
            )

        except requests.exceptions.Timeout:
            st.error(
                "FastAPI request timed out. "
                "Please try again."
            )

        except requests.exceptions.RequestException as e:
            st.error(f"API request failed: {e}")

        except (KeyError, TypeError, ValueError) as e:
            st.error(f"Unexpected API response: {e}")

    else:
        st.warning("Please enter a tweet before predicting.")
