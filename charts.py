import plotly.graph_objects as go

def create_radar_chart(player1, player2, name1, name2):

    categories = [
        "pace",
        "shooting",
        "passing",
        "dribbling",
        "defending",
        "physic"
    ]

    fig = go.Figure()

    fig.add_trace(go.Scatterpolar(
        r=[
            player1["pace"],
            player1["shooting"],
            player1["passing"],
            player1["dribbling"],
            player1["defending"],
            player1["physic"]
        ],
        theta=categories,
        fill='toself',
        name=name1
    ))

    fig.add_trace(go.Scatterpolar(
        r=[
            player2["pace"],
            player2["shooting"],
            player2["passing"],
            player2["dribbling"],
            player2["defending"],
            player2["physic"]
        ],
        theta=categories,
        fill='toself',
        name=name2
    ))

    fig.update_layout(
        polar=dict(radialaxis=dict(visible=True)),
        showlegend=True
    )

    return fig