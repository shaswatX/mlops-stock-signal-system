from fastapi import FastAPI
import mlflow.pyfunc
import pandas as pd

app = FastAPI()

RUN_ID = "557992266be345328e0f9285333d195b"

model = mlflow.pyfunc.load_model(f"runs:/{RUN_ID}/model")

@app.get("/")
def home():
    return {"message": "Stock Prediction API Running"}

@app.post("/predict")
def predict(data: dict):
    df = pd.DataFrame([data])

    # Ensure correct feature order
    df = df[['return_1', 'return_5', 'volatility', 'momentum', 'ma_10']]

    prediction = model.predict(df)

    return {
        "prediction": int(prediction[0]),
        "meaning": "UP 📈" if prediction[0] == 1 else "DOWN 📉"
    }