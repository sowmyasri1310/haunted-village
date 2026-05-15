import streamlit as st
from story import Story
from game_logic import Player
from vocabulary import VocabularyNotebook
import time

# Initialize session state
if 'player' not in st.session_state:
    st.session_state.player = Player()

if 'vocab' not in st.session_state:
    st.session_state.vocab = VocabularyNotebook()

if 'story' not in st.session_state:
    st.session_state.story = Story()

if 'current_scene' not in st.session_state:
    st.session_state.current_scene = 1

if 'game_over' not in st.session_state:
    st.session_state.game_over = False

# NEW
if 'game_won' not in st.session_state:
    st.session_state.game_won = False

if 'message' not in st.session_state:
    st.session_state.message = ""

if 'learned_words_count' not in st.session_state:
    st.session_state.learned_words_count = 0

if 'level_completed_trigger' not in st.session_state:
    st.session_state.level_completed_trigger = False


def set_custom_style():
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@400;600;700&family=Cormorant+Garamond:wght@400;500;600;700&family=Playfair+Display:wght@400;500;600;700&display=swap');

        :root {
            --bg-1: #05070d;
            --bg-2: #0b1120;
            --bg-3: #111827;
            --sidebar-bg: #141c2b;
            --accent: #3b82f6;
            --text: #d1d5db;
            --silver: #e5e7eb;
            --gold: #bfa76a;
            --panel: rgba(10, 14, 24, 0.92);
            --panel-border: rgba(255, 255, 255, 0.08);
            --panel-border-strong: rgba(59, 130, 246, 0.18);
            --vocab-bg: rgba(10, 40, 20, 0.95);
            --vocab-glow: rgba(0, 255, 100, 0.08);
            --shadow: 0 24px 68px rgba(0, 0, 0, 0.38);
        }

        html, body, [data-testid="stAppViewContainer"], .css-18e3th9 {
            background: radial-gradient(circle at top, var(--bg-1) 0%, var(--bg-2) 45%, var(--bg-3) 100%) fixed !important;
            color: var(--text) !important;
            font-family: 'Cormorant Garamond', 'Playfair Display', serif !important;
        }

        [data-testid="stSidebar"] {
            background: var(--sidebar-bg) !important;
            border-right: 1px solid rgba(255, 255, 255, 0.06) !important;
            box-shadow: inset -10px 0 40px rgba(0, 0, 0, 0.28) !important;
            padding: 1.2rem 1rem !important;
        }

        [data-testid="stSidebar"] h1,
        [data-testid="stSidebar"] h2,
        [data-testid="stSidebar"] h3 {
            color: var(--gold) !important;
        }

        [data-testid="stSidebar"] p,
        [data-testid="stSidebar"] li,
        [data-testid="stSidebar"] span {
            color: var(--silver) !important;
        }

        h1 {
            font-size: 2.6rem !important;
            line-height: 1.05 !important;
            letter-spacing: 0.24em !important;
            text-transform: uppercase !important;
            color: var(--gold) !important;
            margin-bottom: 0.45rem !important;
            font-family: 'Cinzel', serif !important;
        }

        h2 {
            font-size: 1.8rem !important;
            line-height: 1.15 !important;
            margin-bottom: 0.7rem !important;
            color: var(--silver) !important;
            font-family: 'Cinzel', serif !important;
        }

        h3 {
            font-size: 1.2rem !important;
            line-height: 1.4 !important;
            margin-bottom: 0.55rem !important;
            color: var(--silver) !important;
            font-family: 'Cinzel', serif !important;
        }

        /* Sidebar-specific heading styles */
        [data-testid="stSidebar"] h1 {
            font-size: 0.95rem !important;
            letter-spacing: 0.12em !important;
            margin-bottom: 0.6rem !important;
            margin-top: 1rem !important;
            font-weight: 600 !important;
            text-transform: uppercase !important;
        }

        [data-testid="stSidebar"] h2 {
            font-size: 0.85rem !important;
            margin-bottom: 0.5rem !important;
            margin-top: 0.8rem !important;
            font-weight: 600 !important;
        }

        [data-testid="stSidebar"] h3 {
            font-size: 0.75rem !important;
            margin-bottom: 0.4rem !important;
            margin-top: 0.6rem !important;
            font-weight: 600 !important;
        }

        /* Compact sidebar spacing */
        [data-testid="stSidebar"] {
            padding: 0.8rem 0.75rem !important;
        }

        [data-testid="stSidebar"] .element-container {
            margin-bottom: 0.3rem !important;
        }

        /* Vocabulary display */
        [data-testid="stSidebar"] .stMarkdown {
            margin-bottom: 0.25rem !important;
        }

        [data-testid="stSidebar"] p {
            margin-bottom: 0.35rem !important;
            font-size: 0.9rem !important;
            line-height: 1.4 !important;
        }

        p, span, li, label {
            color: var(--text) !important;
            font-size: 1rem !important;
            line-height: 1.7 !important;
        }

        .block-container {
            padding: 2rem 2.4rem 2.8rem 2.4rem !important;
            max-width: 1060px;
        }

        .stButton>button {
            background: rgba(12, 16, 28, 0.96) !important;
            color: var(--silver) !important;
            border: 1px solid rgba(59, 130, 246, 0.22) !important;
            border-radius: 14px !important;
            padding: 0.95rem 1rem !important;
            box-shadow: 0 18px 34px rgba(0, 0, 0, 0.24) !important;
            transition: transform 0.22s ease, box-shadow 0.22s ease, border-color 0.22s ease !important;
            font-family: 'Cormorant Garamond', serif !important;
        }

        .stButton>button:hover {
            background: rgba(24, 38, 58, 0.95) !important;
            color: var(--silver) !important;
            border-color: rgba(59, 130, 246, 0.5) !important;
            box-shadow: 0 20px 44px rgba(59, 130, 246, 0.18) !important;
            transform: translateY(-1px) !important;
        }

        </style>
        """,
        unsafe_allow_html=True,
    )


def display_sidebar():
    """Display player stats and vocabulary in sidebar."""

    st.sidebar.title("Player Status")

    st.sidebar.write(f"Health: {st.session_state.player.health}")
    st.sidebar.write(f"Score: {st.session_state.player.score}")
    st.sidebar.write(f"Level: {st.session_state.player.level}")

    st.sidebar.write("Inventory:")

    for item in st.session_state.player.inventory:
        st.sidebar.write(f"- {item}")

    st.sidebar.title("Vocabulary Notebook")

    words = st.session_state.vocab.get_words()

    if words:
        for spanish, english in words:
            st.sidebar.write(f"{spanish} - {english}")
    else:
        st.sidebar.write("No words learned yet.")


def display_scene():
    """Display current story scene."""

    scene = st.session_state.story.get_scene(
        st.session_state.current_scene
    )

    if not scene:
        st.write("Game Over!")
        return

    st.title(scene["title"])

    st.write(scene["description"])

    st.write(f"**Action:** {scene['action']}")

    st.write(f"**Villager says:** {scene['villager_says']}")

    st.write("What do you do?")

    for i, choice in enumerate(scene["choices"]):

        if st.button(choice, key=f"choice_{i}"):

            handle_choice(i, scene)

    if st.session_state.message:
        st.write(st.session_state.message)


def handle_choice(choice_index, scene):
    """Handle player choice."""

    required_item = scene.get("required_item")

    if required_item and not st.session_state.player.has_item(required_item):

        st.session_state.message = (
            f"You need the {required_item} to do that."
        )

        return

    # CORRECT CHOICE
    if choice_index == scene["correct_choice"]:

        st.session_state.message = (
            "Good choice! You progress. ✅"
        )

        st.session_state.player.add_score(10)

        # Learn words
        words_before = len(st.session_state.vocab.words)

        for spanish, english in scene["words"].items():
            st.session_state.vocab.add_word(spanish, english)

        words_after = len(st.session_state.vocab.words)

        st.session_state.learned_words_count = words_after

        # Add item
        if scene["item"]:

            st.session_state.player.add_item(scene["item"])

            st.session_state.message += (
                f" You found: {scene['item']} 🎒"
            )

        # Next level
        if st.session_state.current_scene < 6:

            st.session_state.current_scene += 1

            st.session_state.player.next_level()

            st.session_state.level_completed_trigger = True

        # FINAL ESCAPE
        else:

            st.session_state.game_over = True

            st.session_state.game_won = True

            st.session_state.message = (
                "You escaped the village! Congratulations! 🎉"
            )

    # WRONG CHOICE
    else:

        st.session_state.message = (
            "Wrong choice! Something spooky happens. 👻"
        )

        st.session_state.player.take_damage(20)

        # PLAYER DIED
        if st.session_state.player.health <= 0:

            st.session_state.game_over = True

            st.session_state.game_won = False

            st.session_state.message = (
                "You died! Game over. ☠️"
            )


def main():

    st.set_page_config(
        page_title="Escape the Haunted Spanish Village",
        page_icon="👻"
    )

    set_custom_style()

    st.title("💀Escape the Haunted Spanish Village")

    st.write(
        "Learn Spanish while surviving a horror adventure!"
    )

    display_sidebar()

    # GAME OVER SCREEN
    if st.session_state.game_over:

        # WIN SCREEN
        if st.session_state.game_won:

            st.balloons()

            st.success(
                "🎉 You Escaped The Haunted Village!"
            )

        # DEATH SCREEN
        else:

            st.error(
                "☠️ You Died In The Haunted Village!"
            )

        st.write(st.session_state.message)

        if st.button("Restart Game"):

            # Reset game
            st.session_state.player = Player()

            st.session_state.vocab = VocabularyNotebook()

            st.session_state.current_scene = 1

            st.session_state.game_over = False

            st.session_state.game_won = False

            st.session_state.message = ""

            st.rerun()

    else:

        display_scene()


if __name__ == "__main__":
    main()