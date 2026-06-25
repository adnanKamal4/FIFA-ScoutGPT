from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import getSampleStyleSheet


def generate_pdf(
        player_name,
        report,
        filename="scout_report.pdf"
):

    doc = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    story = []

    story.append(
        Paragraph(
            f"{player_name} Scout Report",
            styles["Title"]
        )
    )

    story.append(
        Spacer(
            1,
            12
        )
    )

    story.append(
        Paragraph(
            report.replace("\n", "<br/>"),
            styles["BodyText"]
        )
    )

    doc.build(story)


def classify_strengths(player):

    strengths = []
    weaknesses = []

    # Pace
    if player["pace"] >= 90:
        strengths.append("⚡ Elite Pace")
    elif player["pace"] >= 80:
        strengths.append("⚡ Good Acceleration")

    # Shooting
    if player["shooting"] >= 90:
        strengths.append("🎯 Clinical Finisher")
    elif player["shooting"] >= 80:
        strengths.append("🎯 Reliable Goal Scorer")

    # Passing
    if player["passing"] >= 90:
        strengths.append("🎨 Creative Playmaker")
    elif player["passing"] >= 80:
        strengths.append("🎨 Strong Passing Ability")

    # Dribbling
    if player["dribbling"] >= 90:
        strengths.append("🪄 Exceptional Dribbler")
    elif player["dribbling"] >= 80:
        strengths.append("🪄 Excellent Ball Control")

    # Defending
    if player["defending"] >= 85:
        strengths.append("🛡 Elite Defender")
    elif player["defending"] < 60:
        weaknesses.append("⚠ Limited Defensive Contribution")

    # Physical
    if player["physic"] >= 85:
        strengths.append("💪 Strong Physical Presence")
    elif player["physic"] < 70:
        weaknesses.append("⚠ Below-average Physical Presence")

    return strengths, weaknesses