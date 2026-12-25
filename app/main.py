from fastapi import FastAPI
from pydantic import BaseModel, Field
from pathlib import Path
import pickle
import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.sequence import pad_sequences


app = FastAPI(
    title="RNN Sentiment Analysis API",
    description="API for predicting sentiment using an RNN model",
    version="1.0.0"
)
# Locate project root
BASE_DIR = Path(__file__).resolve().parent.parent

# Model paths
MODEL_PATH = BASE_DIR / "models" / "rnn_model.h5"
TOKENIZER_PATH = BASE_DIR / "models" / "tokenizer.pkl"

# Load trained model
model = load_model(MODEL_PATH)

# Load tokenizer
with open(TOKENIZER_PATH, "rb") as file:
    tokenizer = pickle.load(file)

# Sequence length used during training
MAX_LENGTH = 99

SENTIMENT_LABELS = {
    0: "Negative",
    1: "Neutral",
    2: "Positive"
}


# Request validation
class SentimentRequest(BaseModel):
    text: str = Field(min_length=1)

#home endpoint
@app.get("/")
def home():
   return {
        "message": "RNN Sentiment API is running"
    }
# Prediction endpoint
@app.post("/predict")
def predict_sentiment(request:SentimentRequest):
    
        #convert text to sequences
        sequences = tokenizer.texts_to_sequences([request.text])
           
        #pad sequences
        padded_sequences= pad_sequences(
            sequences,
            padding="pre
            maxlen= MAX_LENGTH)

        #Generate Prediction
        prediction= model.predict(
            padded_sequences,
            verbose=0
        )
        #find class with highest probablity
        predicted_class= int(
            np.argmax(prediction[0])
        )
        #get confidence
        confidence = float(
            np.max(prediction[0])

        )
        #covert class index in sentiment label
        sentiment = SENTIMENT_LABELS[predicted_class]

        return{
            "tweet": request.text,
            "sentiment": sentiment,
            "confidence": confidence
        }



        
    
