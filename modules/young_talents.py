import streamlit as st

def show_young_talents(df):

    st.title("⭐ Young Talents")

    young_players = (
        df[df["age"] <= 23]
        .sort_values(
            by="potential",
            ascending=False
        )
        .head(20)
    )

    st.dataframe(
        young_players[
            [
                "short_name",
                "age",
                "club_name",
                "overall",
                "potential",
                "value_eur"
            ]
        ]
    )