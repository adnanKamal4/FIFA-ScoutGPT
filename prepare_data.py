import pandas as pd

columns_needed = [
    "short_name",
    "long_name",
    "age",
    "nationality_name",
    "club_name",
    "player_positions",
    "overall",
    "potential",
    "value_eur",
    "wage_eur",
    "pace",
    "shooting",
    "passing",
    "dribbling",
    "defending",
    "physic"
]

print("Loading only required columns...")

df = pd.read_csv(
    "data/male_players.csv",
    usecols=columns_needed,
    low_memory=False
)

# Keep only the top 50,000 players
df = df.head(50000)

# Remove duplicates
df = df.drop_duplicates()

print("Saving optimized dataset...")

df.to_csv(
    "data/fifa_players_small.csv",
    index=False
)

print("Done!")
print("Rows:", len(df))