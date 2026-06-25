import streamlit as st


def show_club_rankings(df):

    st.title("🌍 Club Rankings")

    club_df = (
        df.groupby("club_name")
        .agg(
            Average_Rating=("overall", "mean"),
            Players=("short_name", "count"),
            Average_Value=("value_eur", "mean")
        )
        .reset_index()
    )

    club_df = club_df[club_df["Players"] >= 5]

    club_df = club_df.sort_values(
        by="Average_Rating",
        ascending=False
    ).head(20)

    if club_df.empty:
        st.warning("⚠️ No clubs found.")
        return

    st.dataframe(club_df)