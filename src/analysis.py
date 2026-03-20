# Top Scorers
def top_scorers(deliveries):
    runs = deliveries.groupby('batter')['batsman_runs'].sum()
    return runs.sort_values(ascending=False).head(10)


# Strike Rate
def strike_rate(deliveries):
    runs = deliveries.groupby('batter')['batsman_runs'].sum()
    balls = deliveries.groupby('batter')['ball'].count()
    sr = (runs / balls) * 100
    return sr.sort_values(ascending=False).head(10)


# Team Win Rate
def win_rate(matches):
    wins = matches['winner'].value_counts()
    total = matches['team1'].value_counts() + matches['team2'].value_counts()
    return (wins / total * 100).sort_values(ascending=False)


# Player Season Performance
def player_season_performance(deliveries, matches):
    merged = deliveries.merge(
        matches[['id', 'season']],
        left_on='match_id',
        right_on='id'
    )

    return merged.groupby(
        ['season', 'batter']
    )['batsman_runs'].sum().reset_index()