import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px
from PIL import Image
from ui import inject_css, page_header, period_selector, section, kpi_grid

st.set_page_config(page_title="FitLytics – Dashboard", page_icon="assets/icone.png", layout="wide")
inject_css()
page_header("FitLytics – Dashboard", "Overview of your progress", "assets/icone.png")

@st.cache_data
def load_csv(path):
    df = pd.read_csv(path)
    if "date" in df.columns:
        df["date"] = pd.to_datetime(df["date"])
    return df

df_weight = load_csv("datas/weights.csv")
df_nut    = load_csv("datas/nutrition.csv")
df_wko    = load_csv("datas/workouts.csv")


all_dates = pd.concat([df_weight[["date"]], df_nut[["date"]], df_wko[["date"]]], ignore_index=True)
start_date, end_date, gmin, gmax = period_selector(all_dates, col="date")


df_weight = df_weight[(df_weight["date"] >= start_date) & (df_weight["date"] <= end_date)]
df_nut    = df_nut[(df_nut["date"] >= start_date) & (df_nut["date"] <= end_date)]
df_wko    = df_wko[(df_wko["date"] >= start_date) & (df_wko["date"] <= end_date)]

if df_weight.empty or df_nut.empty or df_wko.empty:
    st.warning("No data available for the selected period.")
    st.stop()


current_weight = float(df_weight.sort_values("date")["weight"].iloc[-1])
initial_weight = float(df_weight.sort_values("date")["weight"].iloc[0])
weight_loss    = round(initial_weight - current_weight, 1)

weekly_index   = pd.date_range(start_date, end_date, freq="W-MON")
wko_weekly     = (df_wko.set_index("date")["calories"].resample("W-MON").sum()).reindex(weekly_index, fill_value=0)
weekly_burned  = int(wko_weekly.mean())
avg_daily_cal  = int(df_nut["calories"].mean())

kpi_grid([
    {"label": "Current weight", "value": f"{current_weight:.1f} kg"},
    {"label": "Weight lost", "value": f"{weight_loss} kg", "tone": ("good" if weight_loss>0 else "warn")},
    {"label": "Avg. daily calories", "value": f"{avg_daily_cal} kcal"},
    {"label": "Calories burned / week", "value": f"{weekly_burned} kcal"},
])

# Graphiques
section(" Weight Progression")
with st.container():
    dfw = df_weight.sort_values("date")
    fig_w = px.line(dfw, x="date", y="weight", markers=True,
                    labels={"date":"Date","weight":"Weight (kg)"},
                    title=None)
    st.plotly_chart(fig_w, use_container_width=True)

section(" Calories: intake vs burned")
with st.container():
    df_cal = pd.DataFrame({"date": df_nut["date"], "intake": df_nut["calories"]})
    wko_by_day = df_wko.groupby("date")["calories"].sum().reset_index()
    df_cal = df_cal.merge(wko_by_day, on="date", how="left").fillna(0).rename(columns={"calories": "burned"})
    fig_c = px.line(df_cal.sort_values("date"), x="date", y=["intake","burned"], markers=True,
                    labels={"value":"kcal","variable":"Series","date":"Date"})
    st.plotly_chart(fig_c, use_container_width=True)


section(" Goals")
go1, go2 = st.columns(2, gap="large")
with go1:
    target_weight = 90
    denom = max(1e-9, (initial_weight - target_weight))
    progress = max(0, min(100, (initial_weight - current_weight)/denom*100))
    fig1, ax1 = plt.subplots()
    ax1.pie([progress, 100-progress], labels=["Achieved","Remaining"], startangle=90,
            colors=["#2E86C1", "#3a3f58"], wedgeprops={"width":0.4})
    ax1.text(0,0,f"{progress:.1f}%", ha="center", va="center", fontsize=16, color="white")
    st.pyplot(fig1, use_container_width=True)

with go2:
    target_sessions = 72
    progress_wko = max(0, min(100, len(df_wko)/target_sessions*100))
    fig2, ax2 = plt.subplots()
    ax2.pie([progress_wko, 100-progress_wko], labels=["Achieved","Remaining"], startangle=90,
            colors=["#28B463", "#3a3f58"], wedgeprops={"width":0.4})
    ax2.text(0,0,f"{progress_wko:.1f}%", ha="center", va="center", fontsize=16, color="white")
    st.pyplot(fig2, use_container_width=True)

section(" Recommendations")
tips = []
if avg_daily_cal < 2000: 
    tips.append("Increase your daily intake to avoid fatigue.")
if weight_loss < 2:      
    tips.append("Weight loss is slow, add more cardio.")
if len(df_wko) < 20:     
    tips.append("Add one more workout session per week.")
if not tips:             
    tips.append("Keep going, you're on the right track!")
for t in tips:
    st.markdown(f"- {t}")
