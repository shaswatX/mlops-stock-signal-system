import streamlit as st
import requests
import pandas as pd

st.set_page_config(page_title="AI Trading Dashboard", layout="wide")

# ---------------- HEADER ----------------
st.title("💹 AI Trading Signal Dashboard")
st.markdown("Real-time ML-powered stock direction prediction")

# ---------------- SIDEBAR ----------------
st.sidebar.header("📊 Feature Inputs")

return_1 = st.sidebar.slider("Return (1-step)", -0.05, 0.05, 0.001)
return_5 = st.sidebar.slider("Return (5-step)", -0.1, 0.1, 0.005)
volatility = st.sidebar.slider("Volatility", 0.0, 0.05, 0.002)
momentum = st.sidebar.slider("Momentum", -50.0, 50.0, 5.0)
ma_10 = st.sidebar.slider("MA_10", 2400.0, 2600.0, 2500.0)

API_URL = "http://127.0.0.1:8000/predict"

# ---------------- PREDICTION ----------------
if st.sidebar.button("🚀 Generate Signal"):

    payload = {
        "return_1": return_1,
        "return_5": return_5,
        "volatility": volatility,
        "momentum": momentum,
        "ma_10": ma_10
    }

    try:
        response = requests.post(API_URL, json=payload)

        if response.status_code == 200:
            result = response.json()

            col1, col2 = st.columns(2)

            # -------- SIGNAL DISPLAY --------
            with col1:
                st.subheader("📡 Trading Signal")

                if result["prediction"] == 1:
                    st.success("🟢 BUY / UP 📈")
                else:
                    st.error("🔴 SELL / DOWN 📉")

            # -------- CONFIDENCE --------
            with col2:
                if "confidence" in result:
                    confidence = result["confidence"]
                    st.subheader("📊 Confidence")

                    st.progress(confidence)

                    st.write(f"Confidence: {round(confidence*100, 2)}%")

            # -------- INPUT DATA --------
            st.markdown("### 📋 Feature Snapshot")
            df = pd.DataFrame([payload])
            st.dataframe(df, use_container_width=True)

        else:
            st.error("API Error")

    except Exception as e:
        st.error(f"Connection Error: {e}")

# ---------------- FOOTER ----------------
st.markdown("---")
st.markdown("⚡ Built with Kafka + MLflow + FastAPI + XGBoost")
st.markdown("👨‍💻 Shaswat Panda | AI/ML Engineer")