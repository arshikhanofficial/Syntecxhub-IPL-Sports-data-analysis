import pandas as pd   

def clean_data(matches, deliveries):
    matches.dropna(inplace=True)
    matches['date'] = pd.to_datetime(matches['date'])
    return matches, deliveries