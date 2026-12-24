# 🧠 Twitter Sentiment Analysis Using RNN

### Deep Learning | NLP | FastAPI | Streamlit | Docker

An end-to-end Deep Learning project that uses a **Recurrent Neural Network (RNN)** to classify Twitter tweets into three sentiment categories:

- 🔴 Negative
- 🟡 Neutral
- 🟢 Positive

The project includes an interactive **Streamlit web application** and a **Dockerized FastAPI REST API** deployed on Render.

## 🚀 Live Demo

- 🌐 **[Streamlit Web App](https://mynewapp-sentiment-analysis.streamlit.app/)**
- ⚡ **[FastAPI Swagger UI](https://rnn-sentiment-fastapi-docker.onrender.com/docs)**
- 💻 **[GitHub Repository](https://github.com/BuddhaOsho/RNN-Sentiment-Analysis-FastAPI-Docker)**
- ## 📸 Application Screenshots

### 🎨 Streamlit Web Application

![Streamlit Sentiment Analysis](screenshots/streamlit.png)

### ⚡ FastAPI REST API

![FastAPI Sentiment Prediction](screenshots/fastapi.png)

## ✨ Features

- Three-class tweet sentiment classification using RNN
- Text tokenization and sequence padding
- Interactive sentiment prediction with Streamlit
- REST API with FastAPI
- Sentiment prediction with confidence score
- Docker containerization and cloud deployment

## 🛠️ Tech Stack

**Python | TensorFlow/Keras | RNN | NLP | NumPy | FastAPI | Streamlit | Docker | Render**

## 🧠 How It Works

1. User enters a tweet through Streamlit or sends text to FastAPI.
2. The saved tokenizer converts text into numerical sequences.
3. Sequences are pre-padded to a maximum length of 99.
4. The trained RNN model predicts the sentiment.
5. The application returns Negative, Neutral, or Positive.

**Note:** Streamlit and FastAPI load the trained model independently.

## 📂 Project Structure

```text
RNN-Sentiment-Analysis-FastAPI-Docker/
│
├── app/
│   └── main.py                  # FastAPI backend
│
├── streamlit_app/
│   └── app.py                   # Streamlit web application
│
├── models/
│   ├── rnn_model.h5             # Trained RNN model
│   └── tokenizer.pkl            # Saved tokenizer
│
├── screenshots/
│   ├── streamlit.png            # Streamlit application screenshot
│   └── fastapi.png              # FastAPI prediction screenshot
│
├── Dockerfile                   # Docker configuration
├── requirements.txt             # Python dependencies
└── README.md                    # Project documentation
```

## ⚙️ Installation

```bash
git clone https://github.com/BuddhaOsho/RNN-Sentiment-Analysis-FastAPI-Docker.git
cd RNN-Sentiment-Analysis-FastAPI-Docker
pip install -r requirements.txt
```

### Run Streamlit

```bash
streamlit run streamlit_app/app.py
```

### Run FastAPI

```bash
uvicorn app.main:app --reload
```

API Documentation: http://localhost:8000/docs

## 🐳 Docker

Build the Docker image:

```bash
docker build -t rnn-sentiment-api .
```

Run the container:

```bash
docker run -p 8000:8000 rnn-sentiment-api
```

Access Swagger UI at:

http://localhost:8000/docs

## 🔮 API Usage

**Endpoint:** `POST /predict`

### Request

```json
{
  "text": "I absolutely love this!"
}
```

### Example Response

```json
{
  "tweet": "I absolutely love this!",
  "sentiment": "Positive",
  "confidence": 0.95
}
```

*The response is illustrative. Actual predictions and confidence scores depend on the trained model.*

## 🎯 Applications

- Social Media Sentiment Analysis
- Customer Feedback Analysis
- Product Review Classification
- Opinion Mining

## 👨‍💻 Author

**BuddhaOsho**

[GitHub Profile](https://github.com/BuddhaOsho)

---

⭐ If you find this project useful, consider giving it a star!
