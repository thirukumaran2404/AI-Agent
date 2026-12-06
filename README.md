# AI Agent — Learning Journey

Hands-on exercises for working with Large Language Models: local models with **Ollama**, hosted models with **Groq**, and basic **prompt engineering** (zero-shot, few-shot, JSON output).

## Project structure

```text
AI_Agent/
├── day-01/
│   ├── groq/
│   │   ├── 01_groq_demo.py              + 01_groq_demo_output.txt
│   │   ├── 02_groq_system_prompt.py     + 02_groq_system_prompt_output.txt
│   │   ├── 03_groq_chat.py              + 03_groq_chat_output.txt
│   │   └── 04_groq_request_api.py       + 04_groq_request_api_output.txt
│   └── ollama/
│       ├── windows_powershell_guide.md
│       └── session_output.txt
├── day-02/
│   ├── README.md                        (full write-up)
│   ├── prompts.md
│   ├── test_tickets.csv
│   ├── zero_shot_results.csv
│   ├── few_shot_results.csv
│   ├── json_results.json
│   ├── evaluate.py                      + evaluation_output.txt
├── requirements.txt
└── .gitignore
```

## Setup

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# Groq key for the llm plugin and the REST script
llm keys set groq
export GROQ_API_KEY="your-key"   # Windows PowerShell: $env:GROQ_API_KEY="your-key"
```

## Day 01 — Talking to LLMs

| Script | What it shows |
|---|---|
| `01_groq_demo.py` | A single prompt to a Groq model |
| `02_groq_system_prompt.py` | System prompts; each call is stateless |
| `03_groq_chat.py` | Multi-turn conversation with memory |
| `04_groq_request_api.py` | Raw REST call with `requests` |

```bash
cd day-01/groq
python 01_groq_demo.py
```

Ollama (local models): see [`day-01/ollama/windows_powershell_guide.md`](day-01/ollama/windows_powershell_guide.md).

## Day 02 — Prompting for ticket classification

Five fictional support tickets are classified with zero-shot, few-shot and JSON prompts. Both prompt styles scored 5/5 and all JSON replies were valid.

```bash
cd day-02
python evaluate.py
```

Read the full write-up in [`day-02/README.md`](day-02/README.md).

## Notes

- Never commit API keys. Use environment variables.
- Output files are saved sample runs; model replies will vary slightly each time.
