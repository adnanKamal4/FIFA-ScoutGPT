import streamlit as st
import plotly.express as px


def show_analytics_dashboard(df):

    st.title("📈 Football Analytics Dashboard")

    # ================= KPI CARDS ================= #

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric(
            "⚽ Players",
            len(df)
        )

    with c2:
        st.metric(
            "🏟 Clubs",
            df["club_name"].nunique()
        )

    with c3:
        st.metric(
            "🌍 Countries",
            df["nationality_name"].nunique()
        )

    with c4:
        st.metric(
            "⭐ Avg Rating",
            round(
                df["overall"].mean(),
                1
            )
        )

    tab1, tab2, tab3 = st.tabs(
        [
            "📊 Performance",
            "🌍 Distribution",
            "💰 Market"
        ]
    )

    # ================= PERFORMANCE ================= #

    with tab1:

        st.subheader(
            "Overall vs Potential"
        )

        fig1 = px.scatter(
            df,
            x="overall",
            y="potential",
            color="age",
            hover_name="short_name"
        )

        fig1.update_layout(
            paper_bgcolor="#0F172A",
            plot_bgcolor="#0F172A",
            font_color="white"
        )

        st.plotly_chart(
            fig1,
            width="stretch"
        )

        st.subheader(
            "Top Clubs by Average Rating"
        )

        clubs = (
            df.groupby("club_name")["overall"]
            .mean()
            .sort_values(
                ascending=False
            )
            .head(10)
            .reset_index()
        )

        fig2 = px.bar(
            clubs,
            x="club_name",
            y="overall",
            color="overall"
        )

        fig2.update_layout(
            paper_bgcolor="#0F172A",
            plot_bgcolor="#0F172A",
            font_color="white"
        )

        st.plotly_chart(
            fig2,
            width="stretch"
        )

    # ================= DISTRIBUTION ================= #

    with tab2:

        st.subheader(
            "Top Nationalities"
        )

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

        fig3 = px.pie(
            nations,
            names="Nationality",
            values="Players"
        )

        fig3.update_layout(
            paper_bgcolor="#0F172A",
            font_color="white"
        )

        st.plotly_chart(
            fig3,
            width="stretch"
        )

        st.subheader(
            "Position Distribution"
        )

        positions = (
            df["player_positions"]
            .str.split(",")
            .str[0]
            .value_counts()
            .reset_index()
        )

        positions.columns = [
            "Position",
            "Count"
        ]

        fig4 = px.bar(
            positions,
            x="Position",
            y="Count",
            color="Count"
        )

        fig4.update_layout(
            paper_bgcolor="#0F172A",
            plot_bgcolor="#0F172A",
            font_color="white"
        )

        st.plotly_chart(
            fig4,
            width="stretch"
        )

    # ================= MARKET ================= #

    with tab3:

        st.subheader(
            "Market Value Distribution"
        )

        fig5 = px.histogram(
            df,
            x="value_eur",
            nbins=30
        )

        fig5.update_layout(
            paper_bgcolor="#0F172A",
            plot_bgcolor="#0F172A",
            font_color="white"
        )

        st.plotly_chart(
            fig5,
            width="stretch"
        )

        st.subheader(
            "Age Distribution"
        )

        fig6 = px.histogram(
            df,
            x="age",
            nbins=20
        )

        fig6.update_layout(
            paper_bgcolor="#0F172A",
            plot_bgcolor="#0F172A",
            font_color="white"
        )

        st.plotly_chart(
            fig6,
            width="stretch"
        )