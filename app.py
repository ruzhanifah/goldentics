import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Goldentics", layout="wide")

# ================= LOAD DATA =================
df = pd.read_csv('gold.csv')

df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
df = df.dropna(subset=['Date']).sort_values('Date')

# ================= TITLE =================
st.title("📊 Goldentics Dashboard")
st.markdown("Prediksi Harga Emas dengan Machine Learning")

# ================= METRICS =================
latest_price = df['Close'].iloc[-1]
prev_price = df['Close'].iloc[-2]
change = latest_price - prev_price

col1, col2 = st.columns(2)

col1.metric("Harga Terakhir", f"${latest_price:.2f}")
col2.metric("Perubahan", f"{change:.2f}")

# ================= FILTER =================
st.subheader("Filter Data")

start_date = st.date_input("Start Date", df['Date'].min())
end_date = st.date_input("End Date", df['Date'].max())

filtered = df[(df['Date'] >= str(start_date)) & (df['Date'] <= str(end_date))]

# ================= CHART =================
st.subheader("Harga Emas")

fig, ax = plt.subplots()
ax.plot(filtered['Date'], filtered['Close'])
ax.set_title("Gold Price")
plt.xticks(rotation=45)

st.pyplot(fig)

# ================= FORECAST (DUMMY) =================
st.subheader("Forecast (Simulasi)")

future_days = 30
last_price = df['Close'].iloc[-1]

forecast = [last_price * (1 + 0.001*i) for i in range(future_days)]

st.line_chart(forecast)

# ================= INSIGHT =================
st.subheader("Insight")

trend = df['Close'].iloc[-1] - df['Close'].iloc[0]

if trend > 0:
    st.success("Harga emas menunjukkan tren naik 📈")
else:
    st.warning("Harga emas menunjukkan tren turun 📉")
