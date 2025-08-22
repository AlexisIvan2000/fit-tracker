import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px
from ui import inject_css, page_header, period_selector, section, kpi_grid

st.set_page_config(page_title="FitLytics – Nutrition", page_icon="assets/icone.png", layout="wide")
inject_css()
page_header("FitLytics – Nutrition", "Calories, macros et trends")

@st.cache_data
def load_csv(path):
    df = pd.read_csv(path)
    if "date" in df.columns:
        df["date"] = pd.to_datetime(df["date"])
    return df

df = load_csv("datas/nutrition.csv")
start_date, end_date, gmin, gmax = period_selector(df, col="date")

df = df[(df["date"] >= start_date) & (df["date"] <= end_date)]
if df.empty:
    st.warning("No nutrition data in the selected period.")
    st.stop()

avg_cal  = int(df["calories"].mean())
avg_prot = int(df["protein"].mean())
avg_carbs= int(df["carbs"].mean())
avg_fats = int(df["fats"].mean())
total_cal= int(df["calories"].sum())

max_row = df.loc[df["calories"].idxmax()]
min_row = df.loc[df["calories"].idxmin()]
weekly_avg = int((df.set_index("date")["calories"].resample("W-MON").mean()).mean())

kpi_grid([
    {"label":"Avg. daily calories","value": f"{avg_cal} kcal"},
    {"label":"Protein / day", "value": f"{avg_prot} g"},
    {"label":"Carbs / day",   "value": f"{avg_carbs} g"},
    {"label":"Fats / day",    "value": f"{avg_fats} g"},
])

kpi_grid([
    {"label":"Highest day", "value": f"{int(max_row['calories'])} kcal ({str(max_row['date'].date())})", "tone":"warn"},
    {"label":"Lowest day",  "value": f"{int(min_row['calories'])} kcal ({str(min_row['date'].date())})"},
    {"label":"Weekly avg calories", "value": f"{weekly_avg} kcal"},
    {"label":"Total calories (period)","value": f"{total_cal} kcal"},
])

section("Daily calories")
fig_cal = px.line(df.sort_values("date"), x="date", y="calories", markers=True,
                  labels={"date":"Date","calories":"kcal"})
st.plotly_chart(fig_cal, use_container_width=True)

section(" Macros over time (stacked)")
df_melt = df.melt(id_vars=["date"], value_vars=["protein","carbs","fats"], var_name="macro", value_name="grams")
fig_mac = px.area(df_melt.sort_values("date"), x="date", y="grams", color="macro",
                  labels={"date":"Date","grams":"g","macro":"Macro"})
st.plotly_chart(fig_mac, use_container_width=True)

section("Average macro ratio")
total_macros = max(1e-9, (avg_prot + avg_carbs + avg_fats))
ratio_p = avg_prot / total_macros * 100
ratio_c = avg_carbs/ total_macros * 100
ratio_f = avg_fats / total_macros * 100
fig_d, ax_d = plt.subplots()
ax_d.pie([ratio_p, ratio_c, ratio_f],
         labels=[f"Protein {ratio_p:.1f}%", f"Carbs {ratio_c:.1f}%", f"Fats {ratio_f:.1f}%"],
         startangle=9, wedgeprops={"width":0.4})
st.pyplot(fig_d, use_container_width=True)

section(" Recommendations")
tips = []
if avg_prot < 150: tips.append("Increase daily protein to at least 150 g for better muscle retention.")
if avg_fats > 80:  tips.append("Fats are high; consider keeping them under ~80 g/day.")
if weekly_avg < 1900: tips.append("Your calorie intake is quite low; make sure recovery and energy are fine.")
if weekly_avg > 2600: tips.append("High average intake; consider a lighter dinner or reduce snacks.")
if not tips: tips.append("Great balance. Keep your current nutrition strategy!")
for t in tips:
    st.markdown(f"- {t}")
