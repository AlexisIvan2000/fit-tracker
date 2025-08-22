import streamlit as st
import pandas as pd
import plotly.express as px
import matplotlib.pyplot as plt
from ui import inject_css, page_header, period_selector, section, kpi_grid

st.set_page_config(page_title="FitLytics – Workouts", page_icon="assets/icone.png", layout="wide")
inject_css()
page_header("FitLytics – Workouts", "Volume, time & calories")

@st.cache_data
def load_csv(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    if "date" in df.columns:
        df["date"] = pd.to_datetime(df["date"])
    return df

df_raw = load_csv("datas/workouts.csv")


start_date, end_date, global_min, global_max = period_selector(df_raw, col="date")


df = df_raw[(df_raw["date"] >= start_date) & (df_raw["date"] <= end_date)].copy().sort_values("date")
if df.empty:
    st.warning("No workout data in the selected period.")
    st.stop()

# ---------------- KPIs ----------------
sessions_days = df["date"].dt.date.nunique()
total_time = int(df["time"].sum())
total_cal = int(df["calories"].sum())

weekly_index = pd.date_range(start_date, end_date, freq="W-MON")
wk_weekly = (df.set_index("date")["calories"].resample("W-MON").sum()).reindex(weekly_index, fill_value=0)
avg_weekly_cal = int(wk_weekly.mean()) if len(wk_weekly) else 0

kpi_grid([
    {"label": "Training days", "value": f"{sessions_days}"},
    {"label": "Total time", "value": f"{total_time} min"},
    {"label": "Total calories", "value": f"{total_cal} kcal"},
    {"label": "Avg kcal/week", "value": f"{avg_weekly_cal} kcal"},
])

section(" Calories per day")
daily = df.groupby("date", as_index=False)["calories"].sum()
fig_daily = px.line(daily.sort_values("date"), x="date", y="calories", markers=True,
                    labels={"date": "Date", "calories": "kcal"})
st.plotly_chart(fig_daily, use_container_width=True)

col1, col2 = st.columns(2, gap="large")

with col1:
    section(" Calories by exercise")
    by_exo = df.groupby("exercise", as_index=False)["calories"].sum().sort_values("calories", ascending=False)
    fig_exo = px.bar(by_exo.head(12), x="exercise", y="calories",
                     labels={"exercise": "Exercise", "calories": "kcal"})
    st.plotly_chart(fig_exo, use_container_width=True)

with col2:
    section(" Time distribution (min) by exercise")
    time_exo = df.groupby("exercise", as_index=False)["time"].sum().sort_values("time", ascending=False)
    fig_time = px.bar(time_exo.head(12), x="exercise", y="time",
                      labels={"exercise": "Exercise", "time": "Minutes"})
    st.plotly_chart(fig_time, use_container_width=True)

section(" Weekly calories (resampled)")
weekly = df.set_index("date")["calories"].resample("W-MON").sum().reset_index()
fig_week = px.line(weekly, x="date", y="calories", markers=True,
                   labels={"date": "Week (Mon)", "calories": "kcal"})
st.plotly_chart(fig_week, use_container_width=True)

section(" Top exercises (calories)")
st.dataframe(by_exo.rename(columns={"calories": "Total kcal"}).head(15), use_container_width=True)

section(" Recommendations")
tips = []
if sessions_days < 3:
    tips.append("Low training frequency — aim for ≥ 3 days/week to keep momentum.")
if avg_weekly_cal < 1200:
    tips.append("Weekly calorie burn is modest; add a cardio finisher or extend sessions by ~10 min.")
if "Running" not in df["exercise"].unique() and "Cycling" not in df["exercise"].unique():
    tips.append("Consider adding steady‑state cardio (Running/Cycling) for aerobic base.")
if not tips:
    tips.append("Solid volume and frequency — keep stacking consistent weeks!")
for t in tips:
    st.markdown(f"- {t}")

st.markdown("---")
st.caption(f"Data coverage: from {global_min.date()} to {global_max.date()}.")
