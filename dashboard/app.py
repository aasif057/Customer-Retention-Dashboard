import streamlit as st
import pandas as pd

st.title("📊 Telco Customer Churn - Real-Time Dashboard")

alerts = pd.read_csv("../alerts.csv", names=["customerID", "churn_risk"])
st.dataframe(alerts)

