"""Streamlit dashboard."""
import streamlit as st
import plotly.express as px

st.set_page_config(page_title="Smart City IoT Dashboard", page_icon="🏙️", layout="wide")
st.title("🏙️ Smart City IoT Dashboard")

col1, col2, col3, col4 = st.columns(4)
col1.metric("Active Sensors", "127", "+3")
col2.metric("Avg Speed", "42 km/h", "-5")
col3.metric("Air Quality", "Moderate", "PM2.5: 28")
col4.metric("Active Alerts", "4", "-2")

st.subheader("📊 Traffic Volume (24h)")
hours = list(range(24))
traffic = [12,8,5,3,4,15,45,78,92,85,70,65,60,58,62,75,88,95,80,55,35,25,18,14]
st.plotly_chart(px.line(x=hours, y=traffic, labels={"x":"Hour","y":"Vehicles/min"}), use_container_width=True)
