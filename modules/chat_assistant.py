import streamlit as st
import pandas as pd
import google.generativeai as genai
import os

from dotenv import load_dotenv

# ================= GEMINI ================= #

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel(
    "gemini-2.5-flash"
)


def show_chat_assistant(df):

    st.title("💬 FIFA ScoutGPT Assistant")

    st.info("""
### Try Asking

• Top Players

• Best Young Talents

• Best Clubs

• Best Value Players

• Dataset Statistics

• Who is Lionel Messi?

• Who is Mbappe?

• Best Striker

• Best Defender

• Explain Gegenpressing
""")

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    query = st.chat_input("Ask ScoutGPT...")

    if not query:
        return

    st.session_state.messages.append(
        {
            "role": "user",
            "content": query
        }
    )

    with st.chat_message("user"):
        st.markdown(query)

    q = query.lower()

    with st.chat_message("assistant"):

        with st.spinner("ScoutGPT is analyzing..."):

            try:

                # ==========================================
                # TOP PLAYERS
                # ==========================================

                if (
                    "top" in q
                    and (
                        "player" in q
                        or "players" in q
                    )
                ):

                    st.subheader("🏆 Top Players")

                    result = (
                        df.sort_values(
                            "overall",
                            ascending=False
                        )
                        .head(10)
                    )

                    display_df = result[
                        [
                            "short_name",
                            "club_name",
                            "overall",
                            "potential",
                            "value_eur"
                        ]
                    ]

                    st.dataframe(
                        display_df.reset_index(drop=True),
                        use_container_width=True
                    )

                    response = model.generate_content(
                        f"""
Analyze these top football players:

{display_df.to_string(index=False)}

Provide key scouting insights.
"""
                    )

                    st.markdown(response.text)

                # ==========================================
                # YOUNG TALENTS
                # ==========================================

                elif (
                    "young" in q
                    or "talent" in q
                    or "youngster" in q
                ):

                    st.subheader("⭐ Best Young Talents")

                    result = (
                        df[df["age"] <= 23]
                        .sort_values(
                            "potential",
                            ascending=False
                        )
                        .head(10)
                    )

                    display_df = result[
                        [
                            "short_name",
                            "age",
                            "club_name",
                            "overall",
                            "potential"
                        ]
                    ]

                    st.dataframe(
                        display_df.reset_index(drop=True),
                        use_container_width=True
                    )

                    response = model.generate_content(
                        f"""
Analyze these young talents:

{display_df.to_string(index=False)}

Explain who has the highest future potential.
"""
                    )

                    st.markdown(response.text)

                # ==========================================
                # BEST CLUBS
                # ==========================================

                elif (
                    "best club" in q
                    or "top club" in q
                    or "club ranking" in q
                    or "clubs" in q
                ):

                    st.subheader("🌍 Best Clubs")

                    club_df = (
                        df.groupby("club_name")
                        .agg(
                            Average_Rating=("overall", "mean"),
                            Players=("short_name", "count")
                        )
                        .reset_index()
                    )

                    club_df = (
                        club_df[
                            club_df["Players"] >= 5
                        ]
                        .sort_values(
                            "Average_Rating",
                            ascending=False
                        )
                        .head(10)
                    )

                    st.dataframe(
                        club_df.reset_index(drop=True),
                        use_container_width=True
                    )

                    response = model.generate_content(
                        f"""
Analyze these football clubs:

{club_df.to_string(index=False)}

Provide scouting insights.
"""
                    )

                    st.markdown(response.text)

                # ==========================================
                # BEST VALUE PLAYERS
                # ==========================================

                elif (
                    "value" in q
                    or "underrated" in q
                ):

                    st.subheader("💰 Best Value Players")

                    value_df = df.copy()

                    value_df["value_score"] = (
                        value_df["overall"]
                        /
                        (
                            value_df["value_eur"] + 1
                        )
                    )

                    value_df = (
                        value_df.sort_values(
                            "value_score",
                            ascending=False
                        )
                        .head(10)
                    )

                    display_df = value_df[
                        [
                            "short_name",
                            "club_name",
                            "overall",
                            "value_eur"
                        ]
                    ]

                    st.dataframe(
                        display_df.reset_index(drop=True),
                        use_container_width=True
                    )

                # ==========================================
                # BEST STRIKERS
                # ==========================================

                elif "striker" in q:

                    st.subheader("⚽ Best Strikers")

                    result = (
                        df[
                            df["player_positions"]
                            .str.contains(
                                "ST",
                                na=False
                            )
                        ]
                        .sort_values(
                            "overall",
                            ascending=False
                        )
                        .head(10)
                    )

                    st.dataframe(
                        result[
                            [
                                "short_name",
                                "club_name",
                                "overall",
                                "shooting"
                            ]
                        ].reset_index(drop=True),
                        use_container_width=True
                    )

                # ==========================================
                # BEST DEFENDERS
                # ==========================================

                elif "defender" in q:

                    st.subheader("🛡 Best Defenders")

                    result = (
                        df[
                            df["player_positions"]
                            .str.contains(
                                "CB",
                                na=False
                            )
                        ]
                        .sort_values(
                            "overall",
                            ascending=False
                        )
                        .head(10)
                    )

                    st.dataframe(
                        result[
                            [
                                "short_name",
                                "club_name",
                                "overall",
                                "defending"
                            ]
                        ].reset_index(drop=True),
                        use_container_width=True
                    )

                # ==========================================
                # DATASET STATS
                # ==========================================

                elif (
                    "dataset" in q
                    or "stats" in q
                    or "statistics" in q
                ):

                    c1, c2, c3, c4 = st.columns(4)

                    c1.metric(
                        "Players",
                        len(df)
                    )

                    c2.metric(
                        "Clubs",
                        df["club_name"].nunique()
                    )

                    c3.metric(
                        "Countries",
                        df["nationality_name"].nunique()
                    )

                    c4.metric(
                        "Average Rating",
                        round(
                            df["overall"].mean(),
                            2
                        )
                    )

                # ==========================================
                # PLAYER LOOKUP
                # ==========================================

                else:

                    found = None

                    for player in df["short_name"].dropna():

                        if player.lower() in q:
                            found = player
                            break

                    if found:

                        player = df[
                            df["short_name"] == found
                        ].iloc[0]

                        st.subheader(
                            f"👤 {found}"
                        )

                        c1, c2, c3 = st.columns(3)

                        c1.metric(
                            "Overall",
                            player["overall"]
                        )

                        c2.metric(
                            "Potential",
                            player["potential"]
                        )

                        c3.metric(
                            "Age",
                            player["age"]
                        )

                        st.write(
                            f"**Club:** {player['club_name']}"
                        )

                        st.write(
                            f"**Nationality:** {player['nationality_name']}"
                        )

                        st.write(
                            f"**Position:** {player['player_positions']}"
                        )

                        response = model.generate_content(
                            f"""
Provide a professional scouting report.

Player: {found}

Overall: {player['overall']}
Potential: {player['potential']}
Pace: {player['pace']}
Shooting: {player['shooting']}
Passing: {player['passing']}
Dribbling: {player['dribbling']}
Defending: {player['defending']}
Physical: {player['physic']}
"""
                        )

                        st.markdown(
                            response.text
                        )

                    else:

                        response = model.generate_content(
                            f"""
You are ScoutGPT.

Expert football scout.

Answer:

{query}
"""
                        )

                        st.markdown(
                            response.text
                        )

            except Exception as e:

                st.error(
                    f"Error: {e}"
                )