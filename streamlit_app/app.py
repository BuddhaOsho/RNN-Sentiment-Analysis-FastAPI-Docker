import streamlit as st
import pandas as pd
import pickle
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.sequence import pad_sequences
import numpy as np
from pathlib import Path

# Get project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Model path
MODEL_PATH = BASE_DIR / "models" / "rnn_model.h5"

#Tokenizer path

TOKENIZER_PATH = BASE_DIR / "models" / "tokenizer.pkl"

# Load model
model = load_model(MODEL_PATH)



#load tokenizer 

with open(TOKENIZER_PATH,"rb") as file:
   tokenizer= pickle.load(file)

st.title("Twitter Tweets Sentiment Analysis")

tweet= st.text_area("Enter the text: ")

if st.button("Predict Sentiment") and tweet.strip() :
    sequences =tokenizer.texts_to_sequences([tweet])
    sequences= pad_sequences(sequences, padding= "pre", maxlen=99)

    prediction = model.predict(sequences)
    predicted_class=np.argmax(prediction, axis=1)[0]
    sentiment_map = {
    0: "Negative",
    1: "Neutral",
    2: "Positive"}


    st.write("Sentiment", sentiment_map[predicted_class])



