"""Day 01 - Script 3: multi-turn chat using a Conversation object."""
import llm

MODEL_ID = "groq/openai/gpt-oss-120b"

TUTOR_RULE = (
    "You are a Python tutor for beginners. "
    "Explain in 2 short sentences and give one simple example."
)

TURNS = [
    "How do I loop through ['apple', 'milk', 'rice','maggi','mushroom','chat-masala']?",
    "How do I print only items starting with 'm'?",
]


def main():
    model = llm.get_model(MODEL_ID)

    # The conversation keeps earlier user + assistant turns and re-sends them.
    chat = model.conversation()

    for number, question in enumerate(TURNS, start=1):
        reply = chat.prompt(question, system=TUTOR_RULE)
        suffix = "" if number == 1 else " (remembers Turn 1)"
        print(f"Chat Turn {number}{suffix}:")
        print(reply.text())


if __name__ == "__main__":
    main()
