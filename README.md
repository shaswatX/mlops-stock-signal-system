# 🚀 Real-Time Stock ML System

## 📌 Overview

This project implements a real-time machine learning pipeline for stock price direction prediction using streaming data, ML model, API, and dashboard.

---

## 🏗️ Architecture

```
Data Stream → Kafka → Feature Engineering → ML Model → API → Dashboard
```

---

## 📂 Project Structure

```
stock-ml-system/
│
├── producer/           # Kafka producer (data streaming)
├── consumer/           # Feature engineering pipeline
├── realtime/           # Real-time prediction consumer
├── training/           # Model training (XGBoost)
├── api/                # FastAPI inference service
├── dashboard/          # Streamlit UI
├── data/               # Generated dataset
│
├── model.pkl           # Trained model
├── requirements.txt    # Dependencies
└── README.md
```

---

## ⚙️ Tech Stack

* Python
* Kafka
* XGBoost
* MLflow
* FastAPI
* Streamlit

---

## ▶️ Run (Basic Steps)

```bash
# Install dependencies
pip install -r requirements.txt

# Run producer
python producer/producer.py

# Run consumer
python consumer/consumer.py

# Train model
python training/train.py

# Start API
uvicorn api.app:app --reload

# Run dashboard
streamlit run dashboard/app.py
```

---

## 👨‍💻 Author

Shaswat Shekhar Panda
