import streamlit as st

def show_top_players(df):

    st.title("🏆 Top Players")

    top_players = (
        df.sort_values(
            by="overall",
            ascending=False
        )
        .head(10)
    )

    st.dataframe(
        top_players[
            [
                "short_name",
                "club_name",
                "overall",
                "potential",
                "value_eur"
            ]
        ]
    )