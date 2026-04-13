import yfinance as yf
from kafka import KafkaProducer
import json
import time

producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

symbol = "RELIANCE.NS"

df = yf.download(symbol, period="5d", interval="1m")

# 🔥 FIX 1: Flatten columns
df.columns = [col[0] if isinstance(col, tuple) else col for col in df.columns]

df = df.reset_index()

print("Starting simulated stream...")

for _, row in df.iterrows():
    record = row.to_dict()

    # 🔥 FIX 2: Convert all values safely
    clean_record = {}
    for k, v in record.items():
        clean_record[str(k)] = str(v)

    producer.send("stock_prices", clean_record)
    print("Sent:", clean_record)

    time.sleep(0.5)