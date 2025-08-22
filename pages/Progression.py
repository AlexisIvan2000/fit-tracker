import streamlit as st
import pandas as pd
import plotly.express as px
import matplotlib.pyplot as plt
from ui import inject_css, page_header, period_selector, section, kpi_grid

st.set_page_config(page_title="FitLytics – Progression", page_icon="assets/icone.png", layout="wide")
inject_css()
page_header("FitLytics – Progression", "Weight & trends")

@st.cache_data
def load_csv(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    if "date" in df.columns:
        df["date"] = pd.to_datetime(df["date"])
    return df

df_weight = load_csv("datas/weights.csv")


start_date, end_date, global_min, global_max = period_selector(df_weight, col="date")


df = df_weight[(df_weight["date"] >= start_date) & (df_weight["date"] <= end_date)].sort_values("date")
if df.empty:
    st.warning("No weight data in the selected period.")
    st.stop()


current_weight = float(df["weight"].iloc[-1])
initial_weight = float(df["weight"].iloc[0])
delta = round(current_weight - initial_weight, 1)
nb_points = len(df)

kpi_grid([
    {"label": "Current weight", "value": f"{current_weight:.1f} kg"},
    {"label": "Start weight", "value": f"{initial_weight:.1f} kg"},
    {"label": "Change (period)", "value": f"{delta:+.1f} kg", "tone": ("good" if delta < 0 else ("bad" if delta > 0 else "default"))},
    {"label": "Measurements", "value": f"{nb_points}"},
])

section("Weight over time")
fig_line = px.line(df, x="date", y="weight", markers=True,
                   labels={"date": "Date", "weight": "Weight (kg)"})
st.plotly_chart(fig_line, use_container_width=True)

section(" Weekly average (resampled)")
weekly = df.set_index("date")["weight"].resample("W-MON").mean().reset_index()
if not weekly.empty:
 
    weekly["diff"] = weekly["weight"].diff()
    mean_weekly_change = weekly["diff"].mean()
    kpi_grid([{"label": "Avg weekly change", "value": f"{(mean_weekly_change or 0):+.2f} kg/week"}])
fig_week = px.line(weekly, x="date", y="weight", markers=True,
                   labels={"date": "Week (Mon)", "weight": "Avg weight (kg)"})
st.plotly_chart(fig_week, use_container_width=True)

section("Smoothed trend (Moving Average)")

max_window = max(2, min(8, max(2, len(df)//2 if len(df)//2 >= 2 else 2)))
window = st.slider("Moving average window (points)", 2, max_window, value=min(3, max_window))
df_ma = df.copy()
df_ma["MA"] = df_ma["weight"].rolling(window=window, min_periods=1).mean()
fig_ma = px.line(df_ma, x="date", y=["weight", "MA"], markers=True,
                 labels={"value": "Weight (kg)", "variable": "Series", "date": "Date"})
st.plotly_chart(fig_ma, use_container_width=True)

section("Recommendations")
tips = []
weight_loss_abs = round(initial_weight - current_weight, 1)
if weight_loss_abs < 2 and len(df) >= 4:
    tips.append("Weight loss is modest; consider slightly increasing activity or tightening calorie control.")
if delta > 0.5:
    tips.append("Weight has increased over the period. If fat loss is the goal, review late‑night snacks and cardio volume.")
if not tips:
    tips.append("Nice trend! Keep consistent habits and track weekly.")
for t in tips:
    st.markdown(f"- {t}")

st.markdown("---")
st.caption(f"Data coverage: from {global_min.date()} to {global_max.date()}.")
