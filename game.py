from dotenv import load_dotenv
import os
from mistralai import Mistral

MODEL_NAME = "mistral-small-2506"
SYSTEM_PROMPT_PATH = "system_prompt.txt"
MAX_QUESTIONS = 20

def load_api_key() -> str:
    # Load API key from environment
    load_dotenv()
    api_key = os.getenv("MISTRAL_API_KEY")
    if not api_key:
        raise RuntimeError("API key has not been set. Check environment.")
    return api_key

def load_system_prompt(path: str) -> str:
    try:
        with open(path, "r") as f:
            return f.read()
        
    # See if there is a FileNotFoundError first, then check for other OS errors
    except FileNotFoundError:
        raise RuntimeError(f"File not found: {path}")
    except OSError as e:
        raise RuntimeError(f"Error opening file '{path}': {e}")
    
def norm_user_reply(raw_version: str) -> str:
    # Normalize the user's input for game robustness
    return raw_version.strip().lower()

def play_game(client: Mistral, system_prompt: str, model: str, input_fn = input, print_fn = print, max_questions: int = MAX_QUESTIONS):
    messages = [{"role": "system", "content": system_prompt}]
    game_won = False

    print_fn("20 Questions game. Now playing.")

    for turn in range(max_questions):
        assistant_response = client.chat.complete(
            model = model,
            messages = messages
        )

        # Extract the assistant message text
        assistant_content = assistant_response.choices[0].message.content
        print_fn(f"Assistant: {assistant_content}")

        # Get user reply from input() for normal game play
        user_reply = norm_user_reply(input_fn("You (Yes/No or \"that's correct\"): "))
        messages.append({"role": "assistant", "content": assistant_content})
        messages.append({"role": "user", "content": user_reply})

        if user_reply == "that's correct":
            print_fn("Secret word successfully guessed. Assistant wins! Game over.")
            game_won = True
            break

    if not game_won:
        print_fn("Secret word never correctly guessed. User wins! Game over.")

    return messages, game_won # For testing

def main() -> None:
    api_key = load_api_key()
    system_prompt = load_system_prompt(SYSTEM_PROMPT_PATH)
    client = Mistral(api_key = api_key)

    play_game(client, system_prompt, MODEL_NAME)

if __name__ == "__main__":
    main()