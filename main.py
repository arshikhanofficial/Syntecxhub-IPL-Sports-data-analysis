from src.data_loader import load_data
from src.preprocessing import clean_data

# 🔹 Analysis Functions
from src.analysis import (
    top_scorers,
    strike_rate,
    win_rate,
    player_season_performance
)

# 🔹 Visualization Functions
from src.visualization import (
    plot_top_scorers,
    plot_strike_rate,
    plot_win_rate,
    plot_player_season
)

import os


def main():
    try:
        print("🚀 Starting IPL Data Analysis Project...\n")

        # 🔹 Create Output Folders (IMPORTANT FIX)
        os.makedirs("outputs/reports/charts", exist_ok=True)

        # 🔹 Load Data
        print("📂 Loading data...")
        matches, deliveries = load_data()

        # 🔹 Debug (IMPORTANT)
        print("\n🧾 Deliveries Columns:")
        print(deliveries.columns)

        # 🔹 Clean Data
        print("\n🧹 Cleaning data...")
        matches, deliveries = clean_data(matches, deliveries)

        # ==============================
        # 📊 1. TOP SCORERS
        # ==============================
        print("\n🏏 Calculating Top Scorers...")
        top = top_scorers(deliveries)

        print("\n🏆 Top 10 Scorers:")
        print(top)

        top.to_csv("outputs/reports/top_scorers.csv")
        plot_top_scorers(top)

        # ==============================
        # ⚡ 2. STRIKE RATE
        # ==============================
        print("\n⚡ Calculating Strike Rate...")
        sr = strike_rate(deliveries)

        print("\n🔥 Top Strike Rates:")
        print(sr)

        sr.to_csv("outputs/reports/strike_rate.csv")
        plot_strike_rate(sr)

        # ==============================
        # 🏆 3. TEAM WIN RATE
        # ==============================
        print("\n🏆 Calculating Team Win Rate...")
        wr = win_rate(matches)

        print("\n📊 Team Win Rates:")
        print(wr)

        wr.to_csv("outputs/reports/win_rate.csv")
        plot_win_rate(wr)

        # ==============================
        # 📈 4. PLAYER SEASON PERFORMANCE
        # ==============================
        print("\n📈 Calculating Player Season Performance...")
        psp = player_season_performance(deliveries, matches)

        print("\n📊 Sample Data:")
        print(psp.head())

        psp.to_csv("outputs/reports/player_season_performance.csv", index=False)
        plot_player_season(psp)

        print("\n✅ All analysis & visualizations completed successfully!")

    except Exception as e:
        print("\n❌ Error occurred:")
        print(e)


# 🔥 Entry Point
if __name__ == "__main__":
    main()