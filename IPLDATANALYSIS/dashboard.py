import streamlit as st
import pandas as pd

from src.data_loader import load_data
from src.preprocessing import clean_data
from src.analysis import (
    top_scorers,
    strike_rate,
    win_rate,
    player_season_performance
)

st.set_page_config(page_title="IPL Dashboard", layout="wide")

# 🔥 Title
st.title("🏏 IPL Analytics Dashboard")

# 🔹 Load Data
matches, deliveries = load_data()
matches, deliveries = clean_data(matches, deliveries)

# 🔹 Sidebar Filters
st.sidebar.header("🔍 Filters")

selected_season = st.sidebar.selectbox(
    "Select Season",
    options=["All"] + sorted(matches['season'].unique())
)

# 🔹 Filter Data
if selected_season != "All":
    match_ids = matches[matches['season'] == selected_season]['id']
    deliveries = deliveries[deliveries['match_id'].isin(match_ids)]

# =========================
# 📊 Top Scorers
# =========================
st.subheader("🏆 Top 10 Run Scorers")

top = top_scorers(deliveries)
st.bar_chart(top)

# =========================
# ⚡ Strike Rate
# =========================
st.subheader("⚡ Top Strike Rate")

sr = strike_rate(deliveries)
st.bar_chart(sr)

# =========================
# 🏆 Win Rate
# =========================
st.subheader("🏆 Team Win Rate")

wr = win_rate(matches)
st.bar_chart(wr)

# =========================
# 📈 Player Performance
# =========================
st.subheader("📈 Player Performance Across Seasons")

psp = player_season_performance(deliveries, matches)

top_players = (
    psp.groupby('batter')['batsman_runs']
    .sum()
    .nlargest(5)
    .index
)

filtered = psp[psp['batter'].isin(top_players)]

pivot = filtered.pivot(
    index='season',
    columns='batter',
    values='batsman_runs'
)

st.line_chart(pivot)