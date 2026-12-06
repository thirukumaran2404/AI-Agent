"""Day 01 - Script 4: call the Groq REST API directly with `requests`.

Set your key first (never hard-code it):
    export GROQ_API_KEY="your-key"        # macOS / Linux
    setx GROQ_API_KEY "your-key"          # Windows
"""
import json
import os
import sys

import requests

API_URL = "https://api.groq.com/openai/v1/chat/completions"
MODEL_ID = "qwen/qwen3.8-27b"


def build_payload():
    return {
        "model": MODEL_ID,
        "messages": [
            {"role": "system", "content": "You are a AI tutor."},
            {"role": "user", "content": "Explain Transformer in Simple terms."},
        ],
    }


def main():
    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key:
        sys.exit("Error: GROQ_API_KEY environment variable is not set.")

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }

    response = requests.post(API_URL, headers=headers, json=build_payload(), timeout=120)

    print("HTTP Status Code:", response.status_code)
    print(json.dumps(response.json(), indent=4))

    response.raise_for_status()


if __name__ == "__main__":
    main()
