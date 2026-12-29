# AI Agent — Learning Journey

Hands-on exercises for working with Large Language Models: local models with Ollama, hosted models with Groq, basic prompt engineering (zero-shot, few-shot, JSON output), Retrieval-Augmented Generation (RAG), and tool calling with the Model Context Protocol (MCP).

## Project structure

```
AI_Agent/
├── day1/
│   ├── groq/
│   │   ├── 01_groq_demo.py              + 01_groq_demo_output.txt
│   │   ├── 02_groq_system_prompt.py     + 02_groq_system_prompt_output.txt
│   │   ├── 03_groq_chat.py              + 03_groq_chat_output.txt
│   │   └── 04_groq_request_api.py       + 04_groq_request_api_output.txt
│   └── ollama/
│       ├── windows_powershell_guide.md
│       └── session_output.txt
├── day2/
│   ├── README.md                        (full write-up)
│   ├── prompts.md
│   ├── test_tickets.csv
│   ├── zero_shot_results.csv
│   ├── few_shot_results.csv
│   ├── json_results.json
│   └── evaluate.py                      + evaluation_output.txt
├── day3/
│   └── RAG_Skyharbor.ipynb              (RAG help-desk notebook)
├── day4/
│   └── Tool_calling-Model_Context_Potocol.ipynb   (tool calling + MCP notebook)
└── requirements.txt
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
cd day1/groq
python 01_groq_demo.py
```

Ollama (local models): see [day1/ollama/windows_powershell_guide.md](https://github.com/thirukumaran2404/AI-Agent/blob/main/day1/ollama/windows_powershell_guide.md).

To save a script's output to a file (run inside `day1/groq`; repeat for scripts 02 to 04):

```bash
python 01_groq_demo.py > 01_groq_demo_output.txt
```

On Windows, first run `$env:PYTHONIOENCODING="utf-8"` in PowerShell.

## Day 02 — Prompting for ticket classification

Five fictional support tickets are classified with zero-shot, few-shot and JSON prompts. Both prompt styles scored 5/5 and all JSON replies were valid.

```bash
cd day2
python evaluate.py
```

Read the full write-up in [day2/README.md](https://github.com/thirukumaran2404/AI-Agent/blob/main/day2/README.md).

## Day 03 — Retrieval-Augmented Generation (RAG): SkyHarbor Airships Help Desk

**Notebook:** [`day3/RAG_Skyharbor.ipynb`](day3/RAG_Skyharbor.ipynb)

**Scenario:** SkyHarbor Airships runs luxury helium-airship voyages between coastal cities. Its help-desk bot must answer passenger questions about double bookings, weather holds, cabin changes and pets, using **only** the company's five official policies (AIR-01 to AIR-05).

The notebook diagnoses retrieval, grounding and policy gaps step by step, and ends with a student lab comparing `top_k` settings.

### Models used

| Role | Model | Notes |
|---|---|---|
| Generator (LLM) | `Qwen/Qwen2.5-3B-Instruct` on GPU, `Qwen/Qwen2.5-1.5B-Instruct` on CPU | Greedy decoding (`do_sample=False`), so answers are deterministic. Selection is device-based, not an automatic retry. |
| Embedder | `sentence-transformers/all-MiniLM-L6-v2` | Normalized embeddings ranked by cosine similarity |

> Both models are required. Enable internet access (e.g. on Kaggle) if the weights are not cached. A GPU is recommended: the lab generates six answers per run.

### What the notebook covers

| Step | Section | What it shows |
|---|---|---|
| 0 | Load the LLM | Loads Qwen and defines `ask_llm()` using the chat template and greedy decoding |
| 1 | No RAG baseline | The bot answers a refund question with no policy evidence. Which claims can you trust? |
| 2 | Chunking | Fixed 180-character chunks vs. section-aware chunks. Keeps each rule together with its conditions (10-day reporting deadline, "same voyage" condition, 7-business-day refund timing) |
| 3 | Retrieval comparison | Keyword overlap (not BM25) vs. MiniLM vector search. Compare the retrieved passages and ranks, not the score scales |
| 4 | Grounded answers | Same question, same prompt, same settings. Only the retrieved evidence changes. A citation is not proof of support |
| 5 | Student lab: `TOP_K` | Run at `TOP_K` = 1, 2 and optionally 3. Compare retrieval coverage and live answers against expected policy IDs |
| 6 | More context is not always better | All five policies vs. only AIR-01 vs. deliberately wrong evidence (AIR-05) |

### Key ideas

- **Chunk by section, not by character, word or sentence.** A chunk should stay on one topic yet hold every rule, condition and exception needed to answer without guessing. Sentence chunks can separate "100% refund" from the 10-day deadline.
- **Keyword overlap has limits.** No synonym or word-form awareness, every word weighs the same, and there is no length normalization. If nothing overlaps, the retriever reports "No keyword match" rather than returning an arbitrary chunk.
- **Vector similarity is not proof of relevance.** Always read the retrieved passage to check why it helps.
- **Grounding prompt rules.** The system prompt restricts the model to the supplied excerpts, requires policy-ID citations, and tells it to say *"The supplied policy does not specify."* when the evidence has no answer.
- **More context is not always better.** One run does not prove extra context caused an error, but it is worth comparing.

### Student lab

Work in pairs (about 30 minutes): one partner runs the notebook while the other audits claims, then swap halfway.

1. Run with `TOP_K = 1`, then `2`. Try `3` if time permits.
2. Set `SHOW_EVIDENCE = True` to print the full retrieved passages.
3. Report one improvement, one thing that did not improve, and one claim you verified or rejected against a passage.

`EXPECTED` policy IDs are evaluation labels only. They are never given to the model.

### Run it

```bash
pip install torch transformers sentence-transformers accelerate jupyter
jupyter notebook day3/RAG_Skyharbor.ipynb
```

Run the cells in order. The notebook can also be uploaded to Kaggle with GPU and internet enabled.

## Day 04 — Tool Calling & Model Context Protocol (MCP)

**Notebook:** [`day4/Tool_calling-Model_Context_Potocol.ipynb`](day4/Tool_calling-Model_Context_Potocol.ipynb)

**Driving question:** How can an LLM access live information and external capabilities without being retrained?

An AcmeCloud customer-support assistant is built through three experiments:

1. **Direct function calling:** the host registers and executes Python functions.
2. **MCP without an LLM:** discover and invoke capabilities through a standard protocol.
3. **LLM + MCP:** reuse the same assistant with dynamically discovered tools.

### Models and libraries

| Role | Tool | Notes |
|---|---|---|
| Generator (LLM) | `Qwen/Qwen2.5-3B-Instruct` on GPU, `Qwen/Qwen2.5-1.5B-Instruct` on CPU | Greedy decoding; tool schemas are inserted by Qwen's chat template |
| Protocol | `mcp[cli]` (Python SDK) | Local server and client over **stdio**, so no public endpoint is needed |
| Validation | `jsonschema` | Checks tool names and arguments before execution |

### What the notebook covers

| Step | Section | What it shows |
|---|---|---|
| 1 | LLM without tools | The model cannot know the live status of refund `R101`. A plausible answer is not evidence of access to a transaction system |
| 2 | Direct function calling | Define tool schemas, then parse, validate, execute and return the result in one round trip. The model generates a request; the host runs the code |
| 3 | Why MCP? | Compares direct calling with MCP-based calling and shows the host / client / server architecture. Writes `acme_server.py` with tools, a resource and a prompt |
| 4 | MCP without an LLM | `tools/list` discovers schemas and `tools/call` invokes a tool directly, with no model inference |
| 5 | LLM + MCP | The same `ask_llm()`, `validate_call()` and `run_assistant()` are reused. Only the execution adapter changes, and it enforces a read-only allowlist |
| 6 | Other MCP capabilities | **Tools** (operations), **Resources** (data by URI) and **Prompts** (reusable templates) |
| 7 | Discovery vs. authorization | `unlock_account` is discoverable but denied by the host policy. An unknown refund ID (`R999`) tests whether the model reports the error instead of inventing a status |
| 8 | Student lab | Extend the assistant with a new account-status tool without changing the orchestration code |

### Key ideas

- **The model never executes Python.** It generates a tool request, and the host parses, validates and runs it.
- **Function calling and MCP are different layers.** Function calling is how a model requests an operation. MCP standardizes discovery and invocation between clients and servers. MCP does not replace function calling and is not a central intermediary service.
- **Validation is not authorization.** Schema validation checks the name and arguments. Authorization decides whether the operation is permitted. A valid request can still be denied.
- **Discovery does not grant permission.** Tool descriptions and results are untrusted data and cannot grant permission.
- **Single round trip only.** The notebook supports one tool call per turn. A repeated tool-execution loop is left for a later agentic AI session.
- **This is not a production security boundary.** Real systems need server-side identity, least privilege, approval for sensitive actions and audit logs.

### Files generated by the notebook

| File | Purpose |
|---|---|
| `acme_data.py` | Shared business logic (`get_refund_status`, `get_account_status`, `unlock_account`) used by both the notebook and the server |
| `acme_server.py` | The MCP server, started as a separate process over stdio |
| `acme_server.log` | Server logs (stdout is reserved for protocol messages) |

### Student lab

About 30 minutes. Extend the assistant without modifying the host or execution adapter.

1. Run the account-status question before registering the tool. Record the discovered tools and the model's response.
2. Uncomment `server.tool()(get_account_status)` in the server cell and rerun it.
3. Repeat the question. Each call starts a fresh server, so discovery reflects the new registration.
4. Try another customer ID and an unknown ID. Compare the arguments, tool results and final answers.
5. Try the unauthorized unlock and tell a host denial apart from a model-selection failure.

**Optional extension:** define a new read-only tool, observe discovery, then explicitly authorize it in the host policy.

**Report:** one successful call, one failure or denial, and why discovery does not imply authorization. Restore the commented registration afterwards.

### Run it

```bash
pip install --upgrade "mcp[cli]" torch transformers jsonschema accelerate jupyter
jupyter notebook day4/Tool_calling-Model_Context_Potocol.ipynb
```

Run the cells in order. The server code uses `mcp.server.mcpserver`, so a recent MCP SDK version is needed. The notebook can also run on Kaggle with GPU and internet enabled.

## Notes

- Never commit API keys. Use environment variables.
- Model replies may differ between runs.
