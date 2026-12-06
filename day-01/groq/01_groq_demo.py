"""Day 01 - Script 1: simplest possible call to a Groq-hosted model."""
import llm

MODEL_ID = "groq/openai/gpt-oss-120b"
QUESTION = "Explain artificial intelligence in simple words"


def main():
    model = llm.get_model(MODEL_ID)
    reply = model.prompt(QUESTION)
    print(f"[Model: {MODEL_ID}]")
    print(reply.text())


if __name__ == "__main__":
    main()
