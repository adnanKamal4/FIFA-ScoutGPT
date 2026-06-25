import streamlit as st
import google.generativeai as genai
from analysis import get_similar_players

# Gemini
genai.configure(api_key="YOUR_API_KEY")
model = genai.GenerativeModel("gemini-2.5-flash")


def show_transfer_replacement(df):

    st.title("🔄 Transfer Replacement Engine")

    players = sorted(
        df["short_name"]
        .dropna()
        .unique()
    )

    player_name = st.selectbox(
        "Player to Replace",
        players
    )

    col1, col2 = st.columns(2)

    with col1:

        budget = st.slider(
            "Budget (€ Million)",
            1,
            300,
            100
        )

    with col2:

        age_limit = st.slider(
            "Maximum Age",
            16,
            40,
            30
        )

    if st.button("Find Replacements"):

        replacements = get_similar_players(
            df=df,
            player_name=player_name,
            top_n=10,
            same_position=True,
            age_tolerance=15,
            max_value=budget * 1_000_000
        )

        replacements = replacements[
            replacements["Age"] <= age_limit
        ]

        if replacements.empty:

            st.warning(
                "⚠ No suitable replacements found."
            )

            return

        tab1, tab2, tab3 = st.tabs(
            [
                "🏆 Replacements",
                "📈 Similarity",
                "🤖 AI Scout Report"
            ]
        )

        # ---------------- REPLACEMENTS ---------------- #

        with tab1:

            st.subheader(
                f"Best Replacements for {player_name}"
            )

            st.dataframe(
                replacements,
                width="stretch"
            )

        # ---------------- SIMILARITY ---------------- #

        with tab2:

            for _, row in replacements.iterrows():

                st.write(
                    f"### {row['Player']}"
                )

                st.progress(
                    row["Similarity"] / 100
                )

                st.write(
                    f"Similarity Score: {round(row['Similarity'],2)}%"
                )

        # ---------------- AI REPORT ---------------- #

        with tab3:

            with st.spinner(
                "ScoutGPT is scouting..."
            ):

                try:

                    top5 = replacements.head(5)

                    prompt = f"""
Player being replaced:

{player_name}

Possible replacements:

{top5.to_string()}

Provide:

1. Best replacement.
2. Cost effectiveness.
3. Playing style differences.
4. Pros and cons.
5. Overall recommendation.
"""

                    response = model.generate_content(
                        prompt
                    )

                    st.markdown(
                        response.text
                    )

                except Exception as e:

                    st.error(e)