# FitLytics (Fit-tracker)
A lightweight Streamlit app to track **weight**, **nutrition**, and **workouts**.  
The project uses **object‑oriented design (OOP)** with **Pandas** for data handling, **Streamlit** for the UI, and **Matplotlib** (plus optional Plotly) for charts. It ships with **synthetic CSV demo data** you can regenerate at any time.

## What's inside?
**Tech stack**: Python, **Streamlit**, **Pandas**, **Matplotlib** (Plotly optional).
- **OOP architecture**: `WeightTracker`, `WorkoutTracker`, `NutritionTracker` classes (see `trackers_classes.py`) encapsulate CRUD and analytics helpers.
- **Synthetic data**: `generate_datas.py` creates realistic demo CSVs (dates, weights, workouts, macros).
- **Pages**: `Dashboard`, `Nutrition`, `Progression`, `Workouts`, and a minimal `Home` page with a full‑screen background.
- **Unified period selector** across pages with robust validation (format, range, start ≤ end).

**Built with OOP, Pandas, Streamlit, and Matplotlib.** Replace the synthetic CSVs with your own data whenever you’re ready.

## Preview
![Demo](assets/demo1.png)
![Demo](assets/demo2.png)
![Python](https://img.shields.io/badge/Python-3.10-blue)
![Streamlit](https://img.shields.io/badge/Framework-Streamlit-red)
