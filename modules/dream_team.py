import streamlit as st
import pandas as pd
import google.generativeai as genai

# Gemini
genai.configure(api_key="YOUR_API_KEY")
model = genai.GenerativeModel("gemini-2.5-flash")


def show_dream_team(df):

    st.title("🏆 Dream Team Builder")

    col1, col2 = st.columns(2)

    with col1:

        formation = st.selectbox(
            "Formation",
            [
                "4-3-3",
                "4-4-2",
                "4-2-3-1"
            ]
        )

    with col2:

        budget = st.slider(
            "Budget (€ Million)",
            50,
            1000,
            300
        )

    budget_eur = budget * 1_000_000

    squad_df = df[
        df["value_eur"] <= budget_eur
    ].copy()

    formations = {

        "4-3-3": {
            "GK":1,
            "CB":2,
            "LB":1,
            "RB":1,
            "CM":3,
            "LW":1,
            "RW":1,
            "ST":1
        },

        "4-4-2": {
            "GK":1,
            "CB":2,
            "LB":1,
            "RB":1,
            "CM":4,
            "ST":2
        },

        "4-2-3-1": {
            "GK":1,
            "CB":2,
            "LB":1,
            "RB":1,
            "CDM":2,
            "CAM":1,
            "LW":1,
            "RW":1,
            "ST":1
        }

    }

    requirements = formations[formation]

    dream_team = []

    for position, count in requirements.items():

        players = (
            squad_df[
                squad_df["player_positions"]
                .str.contains(position)
            ]
            .sort_values(
                by="overall",
                ascending=False
            )
            .head(count)
        )

        dream_team.append(players)

    team = pd.concat(dream_team)

    team = (
        team
        .drop_duplicates(
            subset="short_name"
        )
        .reset_index(drop=True)
    )

    if team.empty:

        st.warning(
            "No players found."
        )

        return

    tab1, tab2, tab3 = st.tabs(
        [
            "🏆 Dream XI",
            "📊 Squad Stats",
            "🤖 ScoutGPT Analysis"
        ]
    )

    # ---------------- TEAM ---------------- #

    with tab1:

        st.subheader(
            "Dream XI"
        )

        st.dataframe(
            team[
                [
                    "short_name",
                    "player_positions",
                    "club_name",
                    "overall",
                    "value_eur"
                ]
            ],
            width="stretch"
        )

    # ---------------- STATS ---------------- #

    with tab2:

        c1, c2, c3 = st.columns(3)

        with c1:

            st.metric(
                "Average Overall",
                round(
                    team["overall"].mean(),
                    2
                )
            )

        with c2:

            st.metric(
                "Total Squad Value (€)",
                f"{team['value_eur'].sum():,.0f}"
            )

        with c3:

            st.metric(
                "Players",
                len(team)
            )

    # ---------------- AI ANALYSIS ---------------- #

    with tab3:

        with st.spinner(
            "ScoutGPT is analyzing..."
        ):

            try:

                prompt = f"""
Dream team:

Formation:
{formation}

Players:

{team[['short_name',
'player_positions',
'overall']].to_string()}

Provide:

1. Strengths.
2. Weaknesses.
3. Tactical style.
4. Key players.
5. Overall verdict.
"""

                response = model.generate_content(
                    prompt
                )

                st.markdown(
                    response.text
                )

            except Exception as e:

                st.error(e)