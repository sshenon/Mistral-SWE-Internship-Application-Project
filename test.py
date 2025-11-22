from types import SimpleNamespace
from game import play_game, norm_user_reply, load_api_key, load_system_prompt

# Fake Mistral client for testing
class FakeChat:
    def __init__(self, responses):
        self._responses = iter(responses)

    def complete(self, model, messages):
        content = next(self._responses)
        return SimpleNamespace(
                choices = [
                    SimpleNamespace(
                        message = SimpleNamespace(content=content)
                    )
                ]
        )

class FakeMistralClient:
    def __init__(self, responses):
        self.chat = FakeChat(responses)

def test_play_game(client: FakeMistralClient, inputs: iter, max_qs: int):
    outputs = []

    def fake_input(prompt: str) -> str:
        return next(inputs)
    
    # Collect assistant outputs
    def fake_print(message: str) -> None:
        outputs.append(message)
    
    messages, game_won = play_game(
        client, 
        system_prompt = "Prompt", 
        model = "mistral-small-2506",
        input_fn = fake_input, 
        print_fn = fake_print,
        max_questions = max_qs
    )

    return outputs, game_won

def test_play_game_assistant_wins():
    client = FakeMistralClient(["Is it a zebra?"])

    # Fake input: first call returns "that's correct"
    inputs = iter(["that's correct"])

    outputs, game_won = test_play_game(client, inputs, 5)

    assert game_won is True
    assert any("Assistant: Is it a zebra?" in line for line in outputs)
    assert any("Assistant wins! Game over." in line for line in outputs)

def test_play_game_user_wins():
    client = FakeMistralClient(["Q1", "Q2"])

    # Fake input: user only responds with no
    inputs = iter(["no", "no"])

    outputs, game_won = test_play_game(client, inputs, 2)

    assert game_won is False
    assert any("Assistant: Q1" in line for line in outputs)
    assert any("Assistant: Q2" in line for line in outputs)
    assert any("User wins! Game over." in line for line in outputs)
    
def main() -> None:
    test_play_game_assistant_wins()
    test_play_game_user_wins()

    # Testing norm_user_reply()
    for raw, expected in [
            ("Yes", "yes"),
            ("    No ", "no"),
            ("      That's correct   ", "that's correct"),
            ("", "")
    ]:
        result = norm_user_reply(raw)
        assert result == expected

    print("All tests passed.")

if __name__ == "__main__":
    main()