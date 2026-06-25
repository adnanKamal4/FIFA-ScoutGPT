import streamlit as st
import plotly.graph_objects as go
import google.generativeai as genai

# Gemini
genai.configure(api_key="YOUR_API_KEY")
model = genai.GenerativeModel("gemini-2.5-flash")


def show_player_profile(df):

    st.title("👤 Player Profile")

    players = sorted(df["short_name"].dropna().unique())

    player_name = st.selectbox(
        "Choose Player",
        players
    )

    player = df[
        df["short_name"] == player_name
    ].iloc[0]

    # Header
    st.header(player["short_name"])

    c1, c2 = st.columns(2)

    with c1:

        st.metric(
            "⭐ Overall",
            player["overall"]
        )

        st.metric(
            "🚀 Potential",
            player["potential"]
        )

        st.metric(
            "🎂 Age",
            player["age"]
        )

        st.metric(
            "💰 Value (€)",
            f"{player['value_eur']:,}"
        )

        st.metric(
            "💵 Wage (€)",
            f"{player['wage_eur']:,}"
        )

    with c2:

        st.metric(
            "🏟 Club",
            player["club_name"]
        )

        st.metric(
            "🌍 Nationality",
            player["nationality_name"]
        )

        st.metric(
            "⚽ Position",
            player["player_positions"]
        )

    st.markdown("---")

    tab1, tab2, tab3 = st.tabs(
        [
            "📈 Attributes",
            "📊 Radar Chart",
            "🤖 AI Summary"
        ]
    )

    # ---------------- ATTRIBUTES ---------------- #

    with tab1:

        st.subheader("Player Attributes")

        attributes = {
            "Pace": player["pace"],
            "Shooting": player["shooting"],
            "Passing": player["passing"],
            "Dribbling": player["dribbling"],
            "Defending": player["defending"],
            "Physical": player["physic"]
        }

        for attr, val in attributes.items():

            st.write(f"**{attr}**")

            st.progress(
                int(val)/100
            )

            st.write(val)

    # ---------------- RADAR CHART ---------------- #

    with tab2:

        categories = [
            "Pace",
            "Shooting",
            "Passing",
            "Dribbling",
            "Defending",
            "Physical"
        ]

        values = [
            player["pace"],
            player["shooting"],
            player["passing"],
            player["dribbling"],
            player["defending"],
            player["physic"]
        ]

        values += values[:1]
        categories += categories[:1]

        fig = go.Figure()

        fig.add_trace(
            go.Scatterpolar(
                r=values,
                theta=categories,
                fill="toself",
                name=player_name
            )
        )

        fig.update_layout(
            polar=dict(
                radialaxis=dict(
                    visible=True,
                    range=[0,100]
                )
            ),
            showlegend=True
        )

        st.plotly_chart(
            fig,
            width="stretch"
        )

    # ---------------- AI SUMMARY ---------------- #

    with tab3:

        with st.spinner("ScoutGPT is analyzing..."):

            prompt = f"""
Analyze this football player.

Name: {player['short_name']}
Club: {player['club_name']}
Nationality: {player['nationality_name']}
Position: {player['player_positions']}

Overall: {player['overall']}
Potential: {player['potential']}
Pace: {player['pace']}
Shooting: {player['shooting']}
Passing: {player['passing']}
Dribbling: {player['dribbling']}
Defending: {player['defending']}
Physical: {player['physic']}

Provide:

1. Strengths
2. Weaknesses
3. Playing style
4. Suitable role
5. Overall scouting report
"""

            try:

                response = model.generate_content(
                    prompt
                )

                st.markdown(
                    response.text
                )

            except Exception as e:

                st.error(e)