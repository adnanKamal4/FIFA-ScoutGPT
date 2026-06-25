import pandas as pd

df = pd.read_csv("data/fifa_players_small.csv")

print(df["short_name"].head(30).tolist())