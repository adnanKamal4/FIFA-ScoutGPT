import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.metrics.pairwise import cosine_similarity


def get_similar_players(
        df,
        player_name,
        top_n=10,
        same_position=True,
        age_tolerance=5,
        max_value=None
):

    features = [
        "overall",
        "potential",
        "pace",
        "shooting",
        "passing",
        "dribbling",
        "defending",
        "physic"
    ]

    # Make copy
    temp_df = df.copy()

    # Find selected player
    player_row = temp_df[
        temp_df["short_name"] == player_name
    ]

    if player_row.empty:
        return pd.DataFrame()

    player_row = player_row.iloc[0]

    # Same position filter
    if same_position:

        primary_position = (
            player_row["player_positions"]
            .split(",")[0]
            .strip()
        )

        temp_df = temp_df[
            temp_df["player_positions"]
            .str.contains(primary_position)
        ]

    # Age filter
    player_age = player_row["age"]

    temp_df = temp_df[
        (temp_df["age"] >= player_age - age_tolerance)
        &
        (temp_df["age"] <= player_age + age_tolerance)
    ]

    # Budget filter
    if max_value is not None:

        temp_df = temp_df[
            temp_df["value_eur"] <= max_value
        ]

    # Reset index
    temp_df = temp_df.reset_index(drop=True)

    if temp_df.empty:
        return pd.DataFrame()

    # Feature matrix
    X = temp_df[features].fillna(0)

    scaler = StandardScaler()

    X_scaled = scaler.fit_transform(X)

    players = temp_df["short_name"].tolist()

    if player_name not in players:
        return pd.DataFrame()

    player_index = players.index(player_name)

    similarities = cosine_similarity(
        X_scaled[player_index].reshape(1, -1),
        X_scaled
    )[0]

    result = pd.DataFrame({
        "Player": temp_df["short_name"],
        "Similarity": similarities,
        "Overall": temp_df["overall"],
        "Potential": temp_df["potential"],
        "Age": temp_df["age"],
        "Club": temp_df["club_name"],
        "Value (€)": temp_df["value_eur"],
        "Position": temp_df["player_positions"]
    })

    # Remove selected player
    result = result[
        result["Player"] != player_name
    ]

    # Sort
    result = (
        result
        .sort_values(
            by="Similarity",
            ascending=False
        )
        .head(top_n)
        .reset_index(drop=True)
    )

    # Percentage similarity
    result["Similarity"] = (
        result["Similarity"] * 100
    ).round(2)

    return result