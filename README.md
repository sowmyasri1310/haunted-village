# Escape the Haunted Spanish Village

An AI-powered horror language-learning adventure game built with Python and Streamlit.

## Description

"Escape the Haunted Spanish Village" is an immersive horror game where you learn Spanish naturally through gameplay. You wake up in a haunted abandoned hospital in a mysterious Spanish-speaking village. With zero Spanish knowledge at the start, you must survive and escape by understanding words and phrases through context, repetition, and AI-generated interactions.

The game combines psychological horror, mystery, and language immersion in a short, replayable experience.

## Features

- **Story-Driven Gameplay**: Multiple scenes with branching choices
- **AI-Generated Content**: Dynamic dialogue and narration using Cohere API
- **Language Learning**: Natural Spanish acquisition through gameplay
- **Player System**: Health, score, inventory, and vocabulary tracking
- **Horror Atmosphere**: Creepy narration and suspenseful pacing
- **Multiple Endings**: Win or lose based on your choices

## Screenshots

*(Add screenshots here after deployment)*

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/escape-haunted-spanish-village.git
   cd escape-haunted-spanish-village
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Set up API key:
   - Get a free Cohere API key from [cohere.com](https://cohere.com)
   - Create a `.env` file in the project root:
     ```
     COHERE_API_KEY=your_actual_api_key_here
     ```

## Running the Game

```bash
streamlit run app.py
```

The game will open in your browser at `http://localhost:8501`.

## Deployment

### Streamlit Cloud

1. Push your code to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your GitHub repo
4. Set the main file path to `app.py`
5. Add your `COHERE_API_KEY` in the secrets section
6. Deploy!

## API Setup

This game uses Cohere's API for generating dynamic content. You'll need:

- A Cohere account (free tier available)
- An API key stored in environment variables

The AI generates:
- Creepy villager dialogue
- Scene narration
- Hints and clues

## Gameplay Explanation

### Objective
Escape the haunted village by making correct choices and learning Spanish words.

### Mechanics
- **Choices**: Select from multiple options in each scene
- **Vocabulary**: Words are learned automatically as you progress
- **Inventory**: Collect items to aid your escape
- **Health**: Wrong choices reduce health; reach 0 and it's game over

### Levels
1. **Hospital**: Wake up and learn basic words
2. **Village**: Navigate the mysterious streets
3. **Church**: Discover ancient secrets
4. **Escape**: Final confrontation

### Language Learning
Start with cognates (words similar to English) and gradually learn:
- Articles: el, la
- Prepositions: en
- Verbs: está, corre
- Adjectives: rápido
- Nouns: llave, puerta

## Project Structure

```
escape-haunted-spanish-village/
├── app.py                 # Main Streamlit application
├── story.py               # Story scenes and progression
├── ai_engine.py           # Cohere API integration
├── game_logic.py          # Player and game mechanics
├── vocabulary.py          # Vocabulary tracking
├── requirements.txt       # Python dependencies
├── .env.example           # Environment variables template
└── README.md              # This file
```

## Technologies Used

- **Python**: Core programming language
- **Streamlit**: Web app framework
- **Cohere API**: AI content generation
- **python-dotenv**: Environment variable management

## Contributing

Feel free to fork and improve! This is a beginner-friendly project.

## License

MIT License - feel free to use and modify.