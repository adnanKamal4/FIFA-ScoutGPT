import streamlit as st
import google.generativeai as genai
from analysis import get_similar_players

# Gemini
genai.configure(api_key="YOUR_API_KEY")
model = genai.GenerativeModel("gemini-2.5-flash")


def show_similar_players(df):

    st.title("🔍 AI Similar Player Finder")

    players = sorted(
        df["short_name"]
        .dropna()
        .unique()
    )

    player_name = st.selectbox(
        "Choose Player",
        players
    )

    col1, col2 = st.columns(2)

    with col1:

        top_n = st.slider(
            "Number of Recommendations",
            5,
            20,
            10
        )

        same_position = st.checkbox(
            "Same Position Only",
            value=True
        )

    with col2:

        age_tolerance = st.slider(
            "Age Tolerance",
            1,
            10,
            5
        )

        max_value = st.number_input(
            "Maximum Market Value (€)",
            min_value=0,
            value=100000000,
            step=1000000
        )

    if st.button("Find Similar Players"):

        similar_df = get_similar_players(
            df=df,
            player_name=player_name,
            top_n=top_n,
            same_position=same_position,
            age_tolerance=age_tolerance,
            max_value=max_value
        )

        if similar_df.empty:

            st.warning(
                "⚠️ No players match the selected filters."
            )

            return

        tab1, tab2, tab3 = st.tabs(
            [
                "⭐ Recommendations",
                "📊 Similarity Scores",
                "🤖 AI Analysis"
            ]
        )

        # ---------------- RECOMMENDATIONS ---------------- #

        with tab1:

            st.subheader(
                "Top Similar Players"
            )

            st.dataframe(
                similar_df,
                width="stretch"
            )

        # ---------------- SCORES ---------------- #

        with tab2:

            st.subheader(
                "Similarity Scores"
            )

            for _, row in similar_df.iterrows():

                st.write(
                    f"### {row['Player']}"
                )

                st.progress(
                    row["Similarity"] / 100
                )

                st.write(
                    f"Similarity: {round(row['Similarity'],2)}%"
                )

        # ---------------- AI ANALYSIS ---------------- #

        with tab3:

            with st.spinner(
                "ScoutGPT is analyzing..."
            ):

                try:

                    top5 = similar_df.head(5)

                    prompt = f"""
Player:
{player_name}

Top similar players:

{top5.to_string()}

Provide:

1. Why these players are similar.
2. Which player is the closest match.
3. Playing styles.
4. Strengths and weaknesses.
5. Overall scouting insight.
"""

                    response = model.generate_content(
                        prompt
                    )

                    st.markdown(
                        response.text
                    )

                except Exception as e:

                    st.error(e)