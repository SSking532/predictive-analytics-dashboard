import streamlit as st
import pandas as pd
import numpy as np

from utils.preprocessing import preprocess
from models.predictor import train_model, predict_future
from utils.visualization import create_chart

st.set_page_config(
    page_title="Predictive Analytics Dashboard",
    page_icon="📈",
    layout="wide"
)

st.markdown("""
<style>

.main {
    background-color: #0E1117;
}

</style>
""", unsafe_allow_html=True)

st.title("📈 Predictive Analytics Dashboard")

st.write(
    "Upload historical sales data and forecast future trends using Machine Learning."
)

# ---------------- Upload Dataset ---------------- #

uploaded_file = st.file_uploader(
    "Upload CSV File",
    type=["csv"]
)

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
else:
    df = pd.read_csv("data/sample_sales.csv")

# ---------------- Clean Data ---------------- #

df = preprocess(df)

# ---------------- KPI Cards ---------------- #

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Records", len(df))

with col2:
    st.metric("Average Sales", f"{df['Sales'].mean():.2f}")

with col3:
    st.metric("Maximum Sales", f"{df['Sales'].max():.0f}")

st.divider()

# ---------------- Dataset ---------------- #

st.subheader("Dataset Preview")

st.dataframe(df, use_container_width=True)

# ---------------- Forecast Settings ---------------- #

periods = st.slider(
    "Forecast Months",
    min_value=1,
    max_value=24,
    value=6
)

# ---------------- Train Model ---------------- #

model = train_model(df)

forecast = predict_future(
    model,
    periods,
    len(df)
)

# ---------------- Future Dates ---------------- #

last_date = df["Date"].max()

future_dates = pd.date_range(
    start=last_date + pd.DateOffset(months=1),
    periods=periods,
    freq="MS"
)

# ---------------- Chart ---------------- #

fig = create_chart(
    df["Date"],
    df["Sales"],
    future_dates,
    forecast
)

st.subheader("Sales Forecast")

st.plotly_chart(fig, use_container_width=True)

# ---------------- Forecast Table ---------------- #

forecast_df = pd.DataFrame({
    "Date": future_dates,
    "Predicted Sales": np.round(forecast, 2)
})

st.subheader("Forecast Data")

st.dataframe(
    forecast_df,
    use_container_width=True
)

# ---------------- Download Button ---------------- #

csv = forecast_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="📥 Download Forecast CSV",
    data=csv,
    file_name="forecast.csv",
    mime="text/csv"
)

st.success("Forecast generated successfully!")