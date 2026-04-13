import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from xgboost import XGBClassifier
import mlflow
import mlflow.xgboost

# Load data
df = pd.read_csv("data/data.csv")

df = df.dropna()

# 🔥 FEATURE ENGINEERING (VERY IMPORTANT)

df['Close'] = df['Close'].astype(float)

df['return_1'] = df['Close'].pct_change()
df['return_5'] = df['Close'].pct_change(5)

df['volatility'] = df['return_1'].rolling(5).std()

df['momentum'] = df['Close'] - df['Close'].shift(5)

df['ma_10'] = df['Close'].rolling(10).mean()

df = df.dropna()

# 🎯 TARGET (LESS NOISE)
# Instead of next tick, predict stronger move
df['target'] = (df['Close'].shift(-3) > df['Close']).astype(int)

X = df[['return_1', 'return_5', 'volatility', 'momentum', 'ma_10']]
y = df['target']

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, shuffle=False)

# 🔥 BETTER MODEL
model = XGBClassifier(
    n_estimators=200,
    max_depth=5,
    learning_rate=0.05,
    subsample=0.8,
    colsample_bytree=0.8,
    scale_pos_weight=1,
    random_state=42
)

# MLflow
mlflow.set_experiment("stock_prediction_v2")

with mlflow.start_run():
    model.fit(X_train, y_train)

    acc = model.score(X_test, y_test)

    mlflow.log_metric("accuracy", acc)
    mlflow.log_param("model", "XGBoost")

    mlflow.xgboost.log_model(model, "model")

    print("Accuracy:", acc)