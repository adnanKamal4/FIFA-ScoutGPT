import streamlit as st
from analysis import get_similar_players
from utils import generate_pdf, classify_strengths


def generate_report(df, player):

    # Strengths and weaknesses
    strengths, weaknesses = classify_strengths(player)

    # Similar players
    similar = get_similar_players(
        df,
        player["short_name"],
        top_n=3
    )

    report = f"""
# 📝 AI Scout Report

## 👤 Player Information

- **Name:** {player['short_name']}
- **Club:** {player['club_name']}
- **Nationality:** {player['nationality_name']}
- **Age:** {player['age']}
- **Overall Rating:** {player['overall']}
- **Potential:** {player['potential']}
- **Market Value:** €{player['value_eur']:,}

---

## ✅ Strengths

"""

    for strength in strengths:
        report += f"- {strength}\n"

    report += "\n## ⚠ Weaknesses\n\n"

    if weaknesses:
        for weakness in weaknesses:
            report += f"- {weakness}\n"
    else:
        report += "- No major weaknesses detected.\n"

    report += f"""

---

## ⚽ Playing Style

{player['short_name']} is a highly talented player with strong technical qualities and excellent long-term potential.

---

## 📈 Development Outlook

With a potential rating of {player['potential']}, this player can become even more influential in future seasons.

---

## 🔄 Similar Players

"""

    for i, row in similar.iterrows():
        report += (
            f"{i + 1}. "
            f"{row['Player']} "
            f"({row['Similarity']}%)\n"
        )

    return report


def show_ai_scout(df):

    st.title("🤖 AI Scout Report Generator")

    players = sorted(
        df["short_name"]
        .dropna()
        .unique()
    )

    player_name = st.selectbox(
        "Select Player",
        players
    )

    player = df[
        df["short_name"] == player_name
    ].iloc[0]

    if st.button("Generate AI Report"):

        report = generate_report(
            df,
            player
        )

        st.markdown(report)

        # Generate PDF
        generate_pdf(
            player_name,
            report
        )

        # Download button
        with open(
            "scout_report.pdf",
            "rb"
        ) as file:

            st.download_button(
                "⬇ Download Report",
                file,
                file_name=f"{player_name}_scout_report.pdf",
                mime="application/pdf"
            )