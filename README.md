# 🧠 Twitter Sentiment Analysis Using RNN

### Deep Learning | NLP | FastAPI | Streamlit | Docker

An end-to-end Deep Learning project that uses a **Recurrent Neural Network (RNN)** to classify Twitter tweets into three sentiment categories:

- 🔴 Negative
- 🟡 Neutral
- 🟢 Positive

The project features an interactive **Streamlit frontend** connected to a **Dockerized FastAPI REST API** deployed on Render.

The FastAPI backend handles text preprocessing, model inference, and sentiment prediction, while Streamlit provides a user-friendly interface.

## 🚀 Live Demo

- 🌐 **[Streamlit Web App](https://mynewapp-sentiment-analysis.streamlit.app/)**
- ⚡ **[FastAPI Swagger UI](https://rnn-sentiment-fastapi-docker.onrender.com/docs)**
- 💻 **[GitHub Repository](https://github.com/BuddhaOsho/RNN-Sentiment-Analysis-FastAPI-Docker)**

## 📸 Application Screenshots

### 🎨 Streamlit Web Application

![Streamlit Sentiment Analysis](screenshots/streamlit.png)

### ⚡ FastAPI REST API

![FastAPI Sentiment Prediction](screenshots/fastapi.png)

## ✨ Features

- Three-class tweet sentiment classification using RNN
- Text tokenization and sequence padding
- Interactive Streamlit web interface
- FastAPI REST API integration
- HTTP POST communication between frontend and backend
- Sentiment prediction with confidence score
- Error handling for API requests
- Docker containerization
- Cloud deployment using Render and Streamlit

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Programming language |
| TensorFlow/Keras | Deep learning model |
| RNN | Sentiment classification |
| NLP | Text preprocessing |
| NumPy | Numerical operations |
| FastAPI | Backend REST API |
| Streamlit | Frontend web application |
| Requests | HTTP API communication |
| Docker | Backend containerization |
| Render | FastAPI deployment |
| Streamlit Community Cloud | Frontend deployment |

## 🏗️ Application Architecture

The application follows a frontend-backend architecture.

**Prediction Flow:**

1. The user enters a tweet in the Streamlit application.
2. Streamlit sends the tweet to FastAPI using an HTTP POST request.
3. FastAPI validates the input text.
4. The tokenizer converts the text into numerical sequences.
5. Sequences are pre-padded to a maximum length of 99.
6. The trained RNN model predicts the sentiment.
7. FastAPI returns the sentiment and confidence score.
8. Streamlit displays the prediction to the user.

### Architecture Flow

```text
          User
           |
           v
    Streamlit Frontend
           |
           | HTTP POST /predict
           v
      FastAPI Backend
           |
           v
       Tokenizer
           |
           v
     Sequence Padding
           |
           v
      Trained RNN
           |
           v
   Sentiment Prediction
           |
           v
     FastAPI Response
           |
           v
    Streamlit Frontend
           |
           v
    Prediction Display
```

### Architecture Components

**Frontend:** Streamlit

**Backend:** FastAPI

**Deep Learning Model:** TensorFlow/Keras RNN

**Containerization:** Docker

**Backend Hosting:** Render

**Frontend Hosting:** Streamlit Community Cloud

## 📂 Project Structure

```text
RNN-Sentiment-Analysis-FastAPI-Docker/
│
├── app/
│   └── main.py                  # FastAPI backend
│
├── streamlit_app/
│   └── app.py                   # Streamlit frontend
│
├── models/
│   ├── rnn_model.h5             # Trained RNN model
│   └── tokenizer.pkl            # Saved tokenizer
│
├── screenshots/
│   ├── streamlit.png            # Streamlit screenshot
│   └── fastapi.png              # FastAPI screenshot
│
├── Dockerfile                   # Docker configuration
├── requirements.txt             # Python dependencies
└── README.md                    # Project documentation
```

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/BuddhaOsho/RNN-Sentiment-Analysis-FastAPI-Docker.git

cd RNN-Sentiment-Analysis-FastAPI-Docker
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run FastAPI

```bash
uvicorn app.main:app --reload
```

FastAPI will run at:

http://localhost:8000

API Documentation:

http://localhost:8000/docs

### 4. Configure Streamlit

The Streamlit application communicates with FastAPI through HTTP requests.

The deployed backend URL is:

```text
https://rnn-sentiment-fastapi-docker.onrender.com
```

The Streamlit application uses the `API_URL` environment variable to configure the backend address.

If the environment variable is not provided, the application uses the deployed Render backend by default.

For local backend testing, set:

```text
API_URL=http://127.0.0.1:8000
```

### 5. Run Streamlit

Open another terminal and execute:

```bash
streamlit run streamlit_app/app.py
```

Streamlit will run at:

http://localhost:8501

Enter a tweet and click **Predict Sentiment**.

Streamlit sends the input to FastAPI and displays the returned prediction.

## 🐳 Docker

The FastAPI backend is containerized using Docker.

### Build Docker Image

```bash
docker build -t rnn-sentiment-api .
```

### Run Docker Container

```bash
docker run -p 8000:8000 rnn-sentiment-api
```

### Access API Documentation

http://localhost:8000/docs

**Note:** Docker is used for the FastAPI backend. The Streamlit frontend runs separately and communicates with the backend through HTTP requests.

## 🚀 Deployment

### FastAPI Backend

The FastAPI application is containerized using Docker and deployed on Render.

**Backend URL:**

https://rnn-sentiment-fastapi-docker.onrender.com

**Swagger Documentation:**

https://rnn-sentiment-fastapi-docker.onrender.com/docs

### Streamlit Frontend

The Streamlit application is deployed using Streamlit Community Cloud.

**Frontend URL:**

https://mynewapp-sentiment-analysis.streamlit.app/

The frontend communicates with the deployed FastAPI backend using the Requests library.

### Deployment Workflow

```text
GitHub Repository
       |
       |
       +------> Render
       |          |
       |          v
       |     Dockerized FastAPI
       |          |
       |          v
       |      RNN Model
       |
       |
       +------> Streamlit Community Cloud
                  |
                  v
             Streamlit App
                  |
                  | HTTP Requests
                  v
             FastAPI Backend
```

## 🔮 API Usage

### Endpoint

```http
POST /predict
```

### Request

```json

```json
{
  "tweet": "I absolutely love this!",
  "sentiment": "Positive",
  "confidence": 0.95
}
```

*The response is illustrative. Actual predictions and confidence scores depend on the trained model.*

## 🧪 Example Prediction

**Input Tweet:**

```text
I really enjoyed this movie!
```

**Example Output:**

```text
Sentiment: Positive
Confidence Score: 95%
```

*This output is illustrative and does not represent a verified prediction.*

## 🎯 Applications

- Social Media Sentiment Analysis
- Customer Feedback Analysis
- Product Review Classification
- Opinion Mining
- Brand Sentiment Monitoring

## 👨‍💻 Author

**BuddhaOsho**

[GitHub Profile](https://github.com/BuddhaOsho)

---

⭐ If you find this project useful, consider giving it a star!
