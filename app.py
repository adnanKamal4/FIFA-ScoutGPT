import streamlit as st
import pandas as pd

# ---------------- PAGE CONFIG ---------------- #

st.set_page_config(
    page_title="⚽ FIFA ScoutGPT",
    page_icon="⚽",
    layout="wide"
)

with open("styles.css") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )

# ---------------- LOAD DATA ---------------- #

@st.cache_data
def load_data():
    return pd.read_csv("data/fifa_players_small.csv")

# Upload Dataset Option

uploaded_file = st.sidebar.file_uploader(
    "📂 Upload FIFA Dataset",
    type=["csv"]
)

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    st.sidebar.success(
        "Dataset Loaded Successfully ✅"
    )

else:

    df = load_data()

# ---------------- IMPORT MODULES ---------------- #

from modules.home import show_home
from modules.top_players import show_top_players
from modules.young_talents import show_young_talents
from modules.hidden_gems import show_hidden_gems
from modules.compare_players import show_compare_players
from modules.club_rankings import show_club_rankings
from modules.similar_players import show_similar_players
from modules.ai_scout import show_ai_scout
from modules.dream_team import show_dream_team
from modules.player_profile import show_player_profile
from modules.transfer_replacement import show_transfer_replacement
from modules.analytics_dashboard import show_analytics_dashboard
from modules.chat_assistant import show_chat_assistant

# ---------------- SIDEBAR ---------------- #

st.sidebar.title("⚽ FIFA ScoutGPT")

page = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Home",
        "🏆 Top Players",
        "⭐ Young Talents",
        "💎 Hidden Gems",
        "⚔️ Compare Players",
        "🔍 Similar Players",
        "👤 Player Profile",
        "🔄 Transfer Replacement",
        "🤖 AI Scout",
        "🔥 Dream Team",
        "📊 Analytics Dashboard",
        "🌍 Club Rankings",
        "💬 Chat Assistant"
    ]
)

# ---------------- ROUTING ---------------- #

if page == "🏠 Home":
    show_home(df)

elif page == "🏆 Top Players":
    show_top_players(df)

elif page == "⭐ Young Talents":
    show_young_talents(df)

elif page == "💎 Hidden Gems":
    show_hidden_gems(df)

elif page == "⚔️ Compare Players":
    show_compare_players(df)

elif page == "🔍 Similar Players":
    show_similar_players(df)

elif page == "👤 Player Profile":
    show_player_profile(df)

elif page == "🔄 Transfer Replacement":
    show_transfer_replacement(df)

elif page == "🤖 AI Scout":
    show_ai_scout(df)

elif page == "🔥 Dream Team":
    show_dream_team(df)

elif page == "📊 Analytics Dashboard":
    show_analytics_dashboard(df)

elif page == "🌍 Club Rankings":
    show_club_rankings(df)

elif page == "💬 Chat Assistant":
    show_chat_assistant(df)

st.markdown("---")

st.caption(
    "⚽ FIFA ScoutGPT | AI-Powered Football Scouting Platform"
)