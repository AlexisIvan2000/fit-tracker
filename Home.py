
import streamlit as st, base64
from pathlib import Path

def bg_style(img="assets/home.png"):
    p = Path(__file__).parent / img
    b64 = base64.b64encode(p.read_bytes()).decode()
    return f"""
    <div style="
      background: url('data:image/png;base64,{b64}') center/cover no-repeat;
      border-radius: 16px; padding: 50px; min-height: 300px;">
      <h1 style="color:white;margin:0">FitLytics</h1>
      <p style="color:#eef">Bienvenue !</p>
    </div>
    """

st.markdown(bg_style(), unsafe_allow_html=True)
