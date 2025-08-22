# ui.py
import streamlit as st
import pandas as pd
import plotly.io as pio

PALETTE = {
    "bg": "#0dacf1c0",
    "card": "rgba(255,255,255,0.06)",
    "border": "rgba(255,255,255,0.18)",
    "text": "#0f1223",
    "muted": "#0f1223",
    "grad1": "linear-gradient(135deg,#6E8EF5 0%, #A777E3 50%, #F7A1C4 100%)",
    "accent": "#7c9dff",
    "good": "#44A37A",
    "warn": "#48A83D",
    "bad": "#FF6B6B",
}

def inject_css():
    st.markdown(f"""
    <style>
      /* Global */
      .stApp {{
        background: radial-gradient(1200px 600px at 10% 10%, rgba(126,156,255,0.18) 0%, rgba(0,0,0,0) 40%),
                    radial-gradient(1200px 600px at 90% 10%, rgba(246,130,217,0.14) 0%, rgba(0,0,0,0) 45%),
                    {PALETTE["bg"]};
        color: {PALETTE["text"]};
      }}
      h1,h2,h3,h4,h5,h6 {{ color: {PALETTE["text"]}; }}
      .muted {{ color: {PALETTE["muted"]}; }}

      /* Cards */
      .glass {{
        background: {PALETTE["card"]};
        border: 1px solid {PALETTE["border"]};
        box-shadow: 0 10px 30px rgba(0,0,0,.25), inset 0 1px 0 rgba(255,255,255,.06);
        backdrop-filter: blur(8px);
        -webkit-backdrop-filter: blur(8px);
        border-radius: 18px;
        padding: 18px 18px;
      }}

      /* KPI grid */
      .kpi-grid {{
        display: grid;
        grid-template-columns: repeat(4, minmax(0,1fr));
        gap: 14px;
        margin-bottom: 8px;
      }}
      .kpi {{
        background: {PALETTE["card"]};
        border: 1px solid {PALETTE["border"]};
        border-radius: 16px;
        padding: 16px;
      }}
      .kpi .label {{ font-size: 0.85rem; color: {PALETTE["muted"]}; }}
      .kpi .value {{ font-size: 1.4rem; font-weight: 700; margin-top: 6px; }}
      .kpi.good .value {{ color: {PALETTE["good"]}; }}
      .kpi.warn .value {{ color: {PALETTE["warn"]}; }}
      .kpi.bad  .value {{ color: {PALETTE["bad"]}; }}

      /* Section titles */
      .section-title {{
        display:flex; align-items:center; gap:10px; margin: 8px 0 8px;
        font-weight:700;
      }}
      .dot {{
        width:10px; height:10px; border-radius:50%;
        background: {PALETTE["accent"]};
        box-shadow: 0 0 10px {PALETTE["accent"]};
      }}

      /* Banner */
      .banner {{
        background: {PALETTE["card"]};
        border: 1px dashed {PALETTE["border"]};
        border-radius: 14px;
        padding: 10px 14px;
        margin: 6px 0 8px;
        font-size: 0.95rem;
      }}

      /* Inputs (make them darker) */
      .stTextInput input {{
        background: rgba(255,255,255,0.06);
        border: 1px solid {PALETTE["border"]};
        color: {PALETTE["text"]};
        border-radius: 12px;
      }}
    </style>
    """, unsafe_allow_html=True)

  
    pio.templates["fitly"] = pio.templates["plotly_dark"]
    pio.templates["fitly"].layout.paper_bgcolor = "rgba(0,0,0,0)"
    pio.templates["fitly"].layout.plot_bgcolor = "rgba(0,0,0,0)"
    pio.templates["fitly"].layout.font.color = PALETTE["text"]
    pio.templates["fitly"].layout.xaxis.gridcolor = "rgba(255,255,255,0.08)"
    pio.templates["fitly"].layout.yaxis.gridcolor = "rgba(255,255,255,0.08)"
    pio.templates.default = "fitly"

def page_header(title:str, subtitle:str="", logo_path:str="assets/icone.png"):
    col1, col2 = st.columns([1, 8])
    with col1:
        try:
            st.image(logo_path, width=72)
        except Exception:
            st.markdown(f"<div class='glass' style='width:72px;height:72px;background:{PALETTE['grad1']};border-radius:16px;'></div>", unsafe_allow_html=True)
    with col2:
        st.markdown(f"<h1 style='margin-bottom:0'>{title}</h1>", unsafe_allow_html=True)
        if subtitle:
            st.markdown(f"<div class='muted'>{subtitle}</div>", unsafe_allow_html=True)

def section(title:str):
    st.markdown(f"<div class='section-title'><span class='dot'></span><span>{title}</span></div>", unsafe_allow_html=True)

def info_banner(text:str):
    st.markdown(f"<div class='banner'>{text}</div>", unsafe_allow_html=True)

def kpi_grid(items):
    """items: list of dict(label, value, tone in {default,good,warn,bad})"""
    st.markdown("<div class='kpi-grid'>", unsafe_allow_html=True)
    for it in items:
        tone = it.get("tone","default")
        st.markdown(
            f"<div class='kpi {tone}'><div class='label'>{it['label']}</div>"
            f"<div class='value'>{it['value']}</div></div>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

def period_selector(df: pd.DataFrame, col="date", subtitle: str = "Select a period (YYYY-MM-DD)"):
    section(" Period")
    c1, c2 = st.columns(2)
    global_min = pd.to_datetime(df[col]).min()
    global_max = pd.to_datetime(df[col]).max()
    with c1:
        start_str = st.text_input("Start date", str(global_min.date()))
    with c2:
        end_str = st.text_input("End date", str(global_max.date()))
    start_date = pd.to_datetime(start_str, errors="coerce")
    end_date   = pd.to_datetime(end_str, errors="coerce")

    if pd.isna(start_date) or pd.isna(end_date):
        st.error(f"Invalid date format. Use YYYY-MM-DD between {global_min.date()} and {global_max.date()}.")
        st.stop()
    if start_date < global_min or end_date > global_max:
        st.error(f"Datas not found. Please try a date between {global_min.date()} and {global_max.date()}.")
        st.stop()
    if end_date < start_date:
        st.error("End date must be after start date.")
        st.stop()

    info_banner(f"Showing data from <b>{start_date.date()}</b> to <b>{end_date.date()}</b>")
    return start_date, end_date, global_min, global_max
