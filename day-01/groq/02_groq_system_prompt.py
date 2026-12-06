"""Day 01 - Script 2: system prompt + two independent (stateless) calls."""
import llm

MODEL_ID = "groq/openai/gpt-oss-120b"

# Standing rule for each call ("system" role)
TUTOR_RULE = (
    "You are a Python tutor for beginners. "
    "Explain in 2 short sentences and give one simple example."
)

QUESTIONS = [
    ("list", "What is a Python list?"),
    ("dictionary - independent", "What is a Python dictionary?"),
]


def main():
    model = llm.get_model(MODEL_ID)

    # Each prompt() call is independent, so the system rule is passed every time.
    for number, (label, question) in enumerate(QUESTIONS, start=1):
        reply = model.prompt(question, system=TUTOR_RULE)
        print(f"Call {number} ({label}):")
        print(reply.text())
        print("-" * 40)


if __name__ == "__main__":
    main()
