import streamlit as st
import google.generativeai as genai

from modules.top_players import show_top_players
from modules.young_talents import show_young_talents
from modules.compare_players import show_compare_players
from modules.similar_players import show_similar_players
from modules.transfer_replacement import show_transfer_replacement

import streamlit as st
import google.generativeai as genai

from modules.top_players import show_top_players
from modules.young_talents import show_young_talents
from modules.compare_players import show_compare_players
from modules.similar_players import show_similar_players
from modules.transfer_replacement import show_transfer_replacement

# Configure Gemini
genai.configure(api_key="YOUR_API_KEY")

# Load model
model = genai.GenerativeModel("gemini-2.5-flash")


def show_chat_assistant(df):

    st.title("💬 ScoutGPT Assistant")

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

    query = st.chat_input(
        "Ask ScoutGPT..."
    )

    if query:

        st.session_state.messages.append(
            {
                "role": "user",
                "content": query
            }
        )

        with st.chat_message("user"):

            st.markdown(query)

        with st.chat_message("assistant"):

            with st.spinner("ScoutGPT is thinking..."):

                try:

                    q = query.lower()

                    # ---------------- TOP PLAYERS ---------------- #

                    if (
                        "top" in q
                        and "player" in q
                    ):

                        st.success(
                            "🏆 Opening Top Players"
                        )

                        show_top_players(df)

                    # ---------------- YOUNG TALENTS ---------------- #

                    elif (
                        "young" in q
                        or "talent" in q
                    ):

                        st.success(
                            "⭐ Opening Young Talents"
                        )

                        show_young_talents(df)

                    # ---------------- COMPARE ---------------- #

                    elif "compare" in q:

                        st.success(
                            "⚔️ Opening Compare Players"
                        )

                        show_compare_players(df)

                    # ---------------- SIMILAR PLAYERS ---------------- #

                    elif "similar" in q:

                        st.success(
                            "🔍 Opening Similar Players"
                        )

                        show_similar_players(df)

                    # ---------------- TRANSFER REPLACEMENT ---------------- #

                    elif (
                        "replace" in q
                        or "replacement" in q
                    ):

                        st.success(
                            "🔄 Opening Transfer Replacement Engine"
                        )

                        show_transfer_replacement(df)

                    # ---------------- GEMINI GENERAL CHAT ---------------- #

                    else:

                        prompt = f"""
You are ScoutGPT, an AI football analyst.

Answer football-related questions professionally.

Question:

{query}
"""

                        response = model.generate_content(
                            prompt
                        )

                        st.markdown(
                            response.text
                        )

                        st.session_state.messages.append(
                            {
                                "role": "assistant",
                                "content": response.text
                            }
                        )

                except Exception as e:

                    st.error(
                        f"Error: {e}"
                    )