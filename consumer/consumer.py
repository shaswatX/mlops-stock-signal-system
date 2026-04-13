from kafka import KafkaConsumer
import json
import pandas as pd
import os

# Ensure data folder exists
os.makedirs("data", exist_ok=True)

consumer = KafkaConsumer(
    'stock_prices',
    bootstrap_servers='localhost:9092',
    value_deserializer=lambda x: json.loads(x.decode('utf-8'))
)

data = []

def compute_features(df):
    # Convert numeric columns properly
    df['Close'] = df['Close'].astype(float)

    df['ma_5'] = df['Close'].rolling(5).mean()
    df['ema_5'] = df['Close'].ewm(span=5).mean()
    df['return'] = df['Close'].pct_change()

    return df

print("Consumer started...")

for message in consumer:
    record = message.value

    # Convert values safely
    clean_record = {}
    for k, v in record.items():
        try:
            clean_record[k] = float(v)
        except:
            clean_record[k] = v

    data.append(clean_record)

    df = pd.DataFrame(data)

    if len(df) > 10:
        df = compute_features(df)

        latest = df.tail(1)

        print("\nLatest Features:")
        print(latest[['Close', 'ma_5', 'ema_5', 'return']])

        # Save dataset
        df.to_csv("data/data.csv", index=False)