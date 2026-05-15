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
if 'message' not in st.session_state:
    st.session_state.message = ""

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
    """Display the current story scene."""
    scene = st.session_state.story.get_scene(st.session_state.current_scene)
    if not scene:
        st.write("Game Over!")
        return

    st.title(scene["title"])
    st.write(scene["description"])

    # Display action
    st.write(f"**Action:** {scene['action']}")

    # Display villager dialogue
    st.write(f"**Villager says:** {scene['villager_says']}")

    # Display choices
    st.write("What do you do?")
    for i, choice in enumerate(scene["choices"]):
        if st.button(choice, key=f"choice_{i}"):
            handle_choice(i, scene)

    # Display message
    if st.session_state.message:
        st.write(st.session_state.message)

def handle_choice(choice_index, scene):
    """Handle player choice."""
    required_item = scene.get("required_item")
    if required_item and not st.session_state.player.has_item(required_item):
        st.session_state.message = f"You need the {required_item} to do that."
        return

    if choice_index == scene["correct_choice"]:
        # Correct choice
        st.session_state.message = "Good choice! You progress. ✅"
        st.session_state.player.add_score(10)
        # Learn words
        for spanish, english in scene["words"].items():
            st.session_state.vocab.add_word(spanish, english)
        # Add item
        if scene["item"]:
            st.session_state.player.add_item(scene["item"])
            st.session_state.message += f" You found: {scene['item']} 🎒"
        # Next level
        if st.session_state.current_scene < 6:
            st.session_state.current_scene += 1
            st.session_state.player.next_level()
        else:
            st.session_state.game_over = True
            st.session_state.message = "You escaped the village! Congratulations! 🎉"
    else:
        # Wrong choice
        st.session_state.message = "Wrong choice! Something spooky happens. 👻"
        st.session_state.player.take_damage(20)
        if st.session_state.player.health <= 0:
            st.session_state.game_over = True
            st.session_state.message = "You died! Game over. ☠️"

def main():
    st.set_page_config(page_title="Escape the Haunted Spanish Village", page_icon="👻")
    st.title("💀Escape the Haunted Spanish Village")
    st.write("Learn Spanish while surviving a horror adventure!")

    display_sidebar()

    if st.session_state.game_over:
        st.write(st.session_state.message)
        if st.button("Restart Game"):
            # Reset game
            st.session_state.player = Player()
            st.session_state.vocab = VocabularyNotebook()
            st.session_state.current_scene = 1
            st.session_state.game_over = False
            st.session_state.message = ""
            st.rerun()
    else:
        display_scene()

if __name__ == "__main__":
    main()