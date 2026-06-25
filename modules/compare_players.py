import streamlit as st
import pandas as pd
import google.generativeai as genai
from charts import create_radar_chart

# Gemini
genai.configure(api_key="YOUR_API_KEY")
model = genai.GenerativeModel("gemini-2.5-flash")


def show_compare_players(df):

    st.title("⚔️ Player Comparison")

    players = sorted(df["short_name"].dropna().unique())

    col1, col2 = st.columns(2)

    with col1:
        player1 = st.selectbox(
            "Select Player 1",
            players,
            index=players.index("L. Messi") if "L. Messi" in players else 0
        )

    with col2:
        player2 = st.selectbox(
            "Select Player 2",
            players,
            index=players.index("K. Mbappé") if "K. Mbappé" in players else 1
        )

    if player1 == player2:
        st.warning("⚠️ Please select two different players.")
        return

    p1 = df[df["short_name"] == player1].iloc[0]
    p2 = df[df["short_name"] == player2].iloc[0]

    # PLAYER CARDS
    c1, c2 = st.columns(2)

    with c1:
        st.subheader(player1)
        st.metric("Overall", p1["overall"])
        st.metric("Potential", p1["potential"])
        st.metric("Pace", p1["pace"])
        st.metric("Shooting", p1["shooting"])

    with c2:
        st.subheader(player2)
        st.metric("Overall", p2["overall"])
        st.metric("Potential", p2["potential"])
        st.metric("Pace", p2["pace"])
        st.metric("Shooting", p2["shooting"])

    tab1, tab2, tab3 = st.tabs(
        ["📋 Statistics", "📊 Radar Chart", "🤖 AI Analysis"]
    )

    # ---------------- STATISTICS ---------------- #

    with tab1:

        comparison_df = pd.DataFrame({

            "Attribute": [
                "Overall",
                "Potential",
                "Pace",
                "Shooting",
                "Passing",
                "Dribbling",
                "Defending",
                "Physical"
            ],

            player1: [
                p1["overall"],
                p1["potential"],
                p1["pace"],
                p1["shooting"],
                p1["passing"],
                p1["dribbling"],
                p1["defending"],
                p1["physic"]
            ],

            player2: [
                p2["overall"],
                p2["potential"],
                p2["pace"],
                p2["shooting"],
                p2["passing"],
                p2["dribbling"],
                p2["defending"],
                p2["physic"]
            ]

        })

        st.dataframe(
            comparison_df,
            use_container_width=True
        )

    # ---------------- RADAR CHART ---------------- #

    with tab2:

        fig = create_radar_chart(
            p1,
            p2,
            player1,
            player2
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    # ---------------- AI ANALYSIS ---------------- #

    with tab3:

        with st.spinner("ScoutGPT is analyzing..."):

            prompt = f"""
Compare these two football players.

{player1}

Overall: {p1['overall']}
Pace: {p1['pace']}
Shooting: {p1['shooting']}
Passing: {p1['passing']}
Dribbling: {p1['dribbling']}
Defending: {p1['defending']}
Physical: {p1['physic']}

{player2}

Overall: {p2['overall']}
Pace: {p2['pace']}
Shooting: {p2['shooting']}
Passing: {p2['passing']}
Dribbling: {p2['dribbling']}
Defending: {p2['defending']}
Physical: {p2['physic']}

Give:
1. Strengths of both players.
2. Main differences.
3. Which type of team each player suits.
4. Overall verdict.
"""

            try:

                response = model.generate_content(prompt)

                st.markdown(response.text)

            except Exception as e:

                st.error(e)