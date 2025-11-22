# 20 Questions (Mistral-powered CLI Game)

This is a command-line implementation of a **20 Questions**-style game where an AI assistant (powered by Mistral) tries to guess the secret word you, the user, are thinking of (a person, place, or thing) by asking up to 20 yes-or-no questions.

---

## Features

- AI assistant that asks yes/no questions to guess your word.
- Up to 20 questions per game; the assistant wins if it guesses in time, otherwise you win.
- Simple CLI interface (no web UI required).
- Configurable system prompt stored in a separate text file.
- Basic test suite with a fake Mistral client to validate game logic.

---

## Project Structure

```text
├── game.py             # Main game logic and entry point
├── system_prompt.txt   # System prompt that defines the game rules for the assistant
├── test.py             # Tests for the game logic using a fake Mistral client
├── .env                # Environment variables (e.g. MISTRAL_API_KEY)
└── README.md           # This file
```

---

## Run the Game

```bash
pip install -r requirements.txt
echo "MISTRAL_API_KEY=your_api_key" > .env
python game.py
```
