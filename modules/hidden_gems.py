import streamlit as st
import google.generativeai as genai

# Gemini
genai.configure(api_key="YOUR_API_KEY")
model = genai.GenerativeModel("gemini-2.5-flash")


def show_hidden_gems(df):

    st.title("💎 Hidden Gems")

    col1, col2, col3 = st.columns(3)

    with col1:
        max_age = st.slider(
            "Maximum Age",
            16,
            25,
            23
        )

    with col2:
        min_potential = st.slider(
            "Minimum Potential",
            80,
            95,
            85
        )

    with col3:
        max_value = st.slider(
            "Maximum Value (€ Million)",
            1,
            100,
            20
        )

    hidden_gems = df[
        (df["age"] <= max_age)
        & (df["potential"] >= min_potential)
        & (df["value_eur"] <= max_value * 1_000_000)
    ]

    hidden_gems = hidden_gems.sort_values(
        by="potential",
        ascending=False
    )

    if hidden_gems.empty:

        st.warning(
            "⚠️ No hidden gems found."
        )

        return

    tab1, tab2, tab3 = st.tabs(
        [
            "💎 Players",
            "📈 Value Score",
            "🤖 ScoutGPT Analysis"
        ]
    )

    # ================= PLAYERS ================= #

    with tab1:

        gems = hidden_gems.head(10)

        for _, row in gems.iterrows():

            with st.container():

                st.subheader(
                    row["short_name"]
                )

                c1, c2, c3 = st.columns(3)

                with c1:

                    st.metric(
                        "Age",
                        row["age"]
                    )

                    st.metric(
                        "Overall",
                        row["overall"]
                    )

                with c2:

                    st.metric(
                        "Potential",
                        row["potential"]
                    )

                    st.metric(
                        "Club",
                        row["club_name"]
                    )

                with c3:

                    st.metric(
                        "Value (€)",
                        f"{row['value_eur']:,}"
                    )

                st.markdown("---")

    # ================= VALUE SCORE ================= #

    with tab2:

        gems = hidden_gems.copy()

        gems["Value Score"] = (
            gems["potential"] /
            (gems["value_eur"] / 1_000_000)
        )

        gems = gems.sort_values(
            by="Value Score",
            ascending=False
        )

        st.dataframe(
            gems[
                [
                    "short_name",
                    "overall",
                    "potential",
                    "value_eur",
                    "Value Score"
                ]
            ],
            width="stretch"
        )

    # ================= AI ANALYSIS ================= #

    with tab3:

        with st.spinner(
            "ScoutGPT is analyzing..."
        ):

            try:

                top10 = hidden_gems.head(10)

                prompt = f"""
These are promising young football players.

{top10.to_string()}

Provide:

1. Best hidden gems.
2. Highest upside.
3. Best value signings.
4. Future stars.
5. Overall scouting recommendation.
"""

                response = model.generate_content(
                    prompt
                )

                st.markdown(
                    response.text
                )

            except Exception as e:

                st.error(e)