import streamlit as st
import plotly.express as px


def show_home(df):

    # ================= HERO ================= #

    st.title("⚽ FIFA ScoutGPT")

    st.subheader(
        "AI-Powered Football Analytics Platform"
    )

    st.markdown(
        """
Discover hidden gems • Compare players • Build dream teams • AI-powered scouting
"""
    )

    st.markdown("---")

    # ================= KPI CARDS ================= #

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "⚽ Players",
            len(df)
        )

    with col2:
        st.metric(
            "🏟 Clubs",
            df["club_name"].nunique()
        )

    with col3:
        st.metric(
            "🌍 Countries",
            df["nationality_name"].nunique()
        )

    with col4:
        st.metric(
            "⭐ Avg Rating",
            round(df["overall"].mean(), 1)
        )

    st.markdown("---")

    # ================= SCOUTGPT HIGHLIGHTS ================= #

    st.header("🎯 ScoutGPT Highlights")

    highest_rated = df.sort_values(
        "overall",
        ascending=False
    ).iloc[0]

    best_young = df[
        df["age"] <= 23
    ].sort_values(
        "potential",
        ascending=False
    ).iloc[0]

    most_valuable = df.sort_values(
        "value_eur",
        ascending=False
    ).iloc[0]

    top_nation = (
        df["nationality_name"]
        .value_counts()
        .idxmax()
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:

        st.success(
            f"""
🏆 Highest Rated Player

{highest_rated['short_name']}

Overall: {highest_rated['overall']}
"""
        )

    with c2:

        st.info(
            f"""
⭐ Best Young Talent

{best_young['short_name']}

Potential: {best_young['potential']}
"""
        )

    with c3:

        st.warning(
            f"""
💰 Most Valuable Player

{most_valuable['short_name']}

€{most_valuable['value_eur']:,}
"""
        )

    with c4:

        st.error(
            f"""
🌍 Top Football Nation

{top_nation}
"""
        )

    st.markdown("---")

    # ================= FOOTBALL INSIGHTS ================= #

    st.header("📊 Football Insights")

    col1, col2 = st.columns(2)

    with col1:

        clubs = (
            df.groupby("club_name")["overall"]
            .mean()
            .sort_values(ascending=False)
            .head(10)
            .reset_index()
        )

        fig1 = px.bar(
            clubs,
            x="club_name",
            y="overall",
            title="Top Clubs by Average Rating"
        )

        fig1.update_layout(
            xaxis_title="Club",
            yaxis_title="Average Rating"
        )

        st.plotly_chart(
            fig1,
            width="stretch"
        )

    with col2:

        nations = (
            df["nationality_name"]
            .value_counts()
            .head(10)
            .reset_index()
        )

        nations.columns = [
            "Nationality",
            "Players"
        ]

        fig2 = px.pie(
            nations,
            names="Nationality",
            values="Players",
            title="Top Football Nations"
        )

        st.plotly_chart(
            fig2,
            width="stretch"
        )

    st.markdown("---")

    # ================= FEATURES ================= #

    st.header("🚀 Key Features")

    col1, col2 = st.columns(2)

    with col1:

        st.info(
            """
🏆 Top Players

⭐ Young Talents

💎 Hidden Gems

⚔️ Compare Players

🔍 Similar Players

👤 Player Profiles
"""
        )

        st.info(
            """
🔄 Transfer Replacement Engine

🔥 Dream Team Builder

🤖 AI Scout Reports
"""
        )

    with col2:

        st.info(
            """
💬 Chat Assistant

📊 Analytics Dashboard

🌍 Club Rankings

📂 CSV Upload Support
"""
        )

        st.info(
            """
⚡ Similarity Engine

📈 Visual Analytics

🎯 Football Intelligence
"""
        )

    st.markdown("---")

    # ================= DATASET OVERVIEW ================= #

    st.header("📂 Dataset Overview")

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric(
            "Rows",
            len(df)
        )

    with c2:
        st.metric(
            "Columns",
            len(df.columns)
        )

    with c3:
        st.metric(
            "Unique Players",
            df["short_name"].nunique()
        )

    with c4:
        st.metric(
            "Unique Clubs",
            df["club_name"].nunique()
        )

    st.markdown("---")

    # ================= DATASET PREVIEW ================= #

    with st.expander(
        "📄 View Dataset Preview"
    ):

        st.dataframe(
            df.head(20),
            width="stretch"
        )

    st.markdown("---")

    # ================= TECH STACK ================= #

    st.header("🛠 Tech Stack")

    st.markdown(
        """
- Python
- Streamlit
- Pandas
- Scikit-Learn
- Plotly
- Google Gemini AI
- NumPy
"""
    )

    st.markdown("---")

    st.success(
        "⚽ FIFA ScoutGPT | AI-Powered Football Analytics & Scouting Platform"
    )