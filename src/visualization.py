import os
import matplotlib.pyplot as plt

# ✅ Modern clean style base
plt.style.use('ggplot')

# Output folder
OUTPUT_DIR = "outputs/reports/charts"
os.makedirs(OUTPUT_DIR, exist_ok=True)


# 🎨 Custom color palettes
COLORS = {
    "primary": "#4C72B0",
    "secondary": "#55A868",
    "accent": "#C44E52",
    "dark": "#222222"
}


# 🔹 1. Top Scorers
def plot_top_scorers(data):
    plt.figure(figsize=(10, 6))

    data.plot(kind='bar', color=COLORS["primary"])

    plt.title("Top 10 Run Scorers", fontsize=16, fontweight='bold')
    plt.xlabel("Batter", fontsize=12)
    plt.ylabel("Runs", fontsize=12)

    plt.xticks(rotation=45)
    plt.grid(axis='y', linestyle='--', alpha=0.7)

    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/top_scorers.png", dpi=300)
    plt.close()


# 🔹 2. Strike Rate
def plot_strike_rate(sr):
    plt.figure(figsize=(10, 6))

    sr.plot(kind='bar', color=COLORS["secondary"])

    plt.title("Top 10 Strike Rates", fontsize=16, fontweight='bold')
    plt.xlabel("Batter", fontsize=12)
    plt.ylabel("Strike Rate", fontsize=12)

    plt.xticks(rotation=45)
    plt.grid(axis='y', linestyle='--', alpha=0.7)

    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/strike_rate.png", dpi=300)
    plt.close()


# 🔹 3. Team Win Rate
def plot_win_rate(win_rate):
    plt.figure(figsize=(10, 6))

    win_rate.plot(kind='bar', color=COLORS["accent"])

    plt.title("Team Win Rate (%)", fontsize=16, fontweight='bold')
    plt.xlabel("Team", fontsize=12)
    plt.ylabel("Win %", fontsize=12)

    plt.xticks(rotation=45)
    plt.grid(axis='y', linestyle='--', alpha=0.7)

    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/win_rate.png", dpi=300)
    plt.close()


# 🔹 4. Player Season Performance
def plot_player_season(performance):
    plt.figure(figsize=(10, 6))

    top_players = (
        performance.groupby('batter')['batsman_runs']
        .sum()
        .nlargest(5)
        .index
    )

    filtered = performance[performance['batter'].isin(top_players)]

    pivot = filtered.pivot(
        index='season',
        columns='batter',
        values='batsman_runs'
    )

    pivot.plot(linewidth=2)

    plt.title("Top Players Performance Across Seasons", fontsize=16, fontweight='bold')
    plt.xlabel("Season", fontsize=12)
    plt.ylabel("Runs", fontsize=12)

    plt.grid(True, linestyle='--', alpha=0.6)
    plt.legend(title="Players")

    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/player_season_performance.png", dpi=300)
    plt.close()