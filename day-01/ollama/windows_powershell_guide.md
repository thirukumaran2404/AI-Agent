# Student Guide: Installing and Running Ollama on Windows (PowerShell)

This guide walks you through installing **Ollama** on a Windows computer, downloading a local Large Language Model (LLM), and running it using **Windows PowerShell**.

---

## Prerequisites

Before starting, make sure your computer meets these basic requirements:
* **Operating System:** Windows 10 or Windows 11
* **RAM:** At least **8 GB RAM** (16 GB+ recommended for smoother performance)
* **Free Disk Space:** At least **10 GB** of available storage
* **Internet Connection:** Required once to download Ollama and the model files (after that, models run completely offline)

---

## Step 1: Install Ollama on Windows

1. Open your web browser and go to the official Ollama website: [https://ollama.com/download](https://ollama.com/download)
2. Click **Download for Windows** to download `OllamaSetup.exe`.
3. Once downloaded, double-click **`OllamaSetup.exe`** and click **Install**.
4. Wait for the installation to finish. Once complete, Ollama will automatically run in the background (you will see a small llama icon in your Windows taskbar system tray).

---

## Step 2: Open Windows PowerShell and Verify Installation

1. Press the **Windows Key** on your keyboard, type **`PowerShell`**, and select **Windows PowerShell**.
2. Verify that Ollama is installed properly by typing the following command and pressing **Enter**:

   ```powershell
   ollama --version
   ```
   *You should see a version number printed on the screen (for example, `ollama version is 0.x.x`).*

3. Check that the local Ollama background service is active:

   ```powershell
   Invoke-RestMethod -Uri "http://localhost:11434"
   ```
   *If successful, PowerShell will output: `Ollama is running`.*

---

## Step 3: Download and Run Your First Model

We will use **`llama3.2`** (a lightweight, fast model ideal for student laptops).

1. In PowerShell, run:

   ```powershell
   ollama run llama3.2
   ```

2. **First-time download:** Because this is your first time running the model, Ollama will automatically download it (around 2 GB). Wait for the progress bar to reach 100%.
3. **Start chatting:** Once loaded, you will see the `>>>` prompt. Type a question and press **Enter**:

   ```text
   >>> Explain how an API works in 3 bullet points.
   ```

4. **Exit the chat:** When you are finished, type `/bye` and press **Enter** to return to the normal PowerShell prompt:

   ```text
   >>> /bye
   ```

---

## Step 4: Run a Single Prompt Without Interactive Mode

If you want to send a single question directly from PowerShell and get an immediate response:

```powershell
ollama run llama3.2 "Write a short Python function to check if a number is prime."
```

---

## Step 5: Invoke the Model via PowerShell REST API (Optional)

Developers often call local LLMs programmatically via HTTP requests. You can test Ollama's local REST API directly in PowerShell using `Invoke-RestMethod`:

```powershell
$body = @{
    model = "llama3.2"
    messages = @(
        @{
            role = "user"
            content = "Give me two tips for writing clean code."
        }
    )
    stream = $false
} | ConvertTo-Json -Depth 3

$response = Invoke-RestMethod -Uri "http://localhost:11434/api/chat" -Method Post -Body $body -ContentType "application/json"
$response.message.content
```

---

## Helpful Commands Reference

Keep this cheat sheet handy when working with Ollama in PowerShell:

| Command | Description |
| :--- | :--- |
| `ollama list` | View all models downloaded on your computer |
| `ollama pull <model-name>` | Download a model without starting a chat session |
| `ollama run <model-name>` | Start an interactive chat with a model |
| `ollama ps` | See which models are currently loaded in memory (RAM/VRAM) |
| `ollama stop <model-name>` | Unload a running model from memory |
| `ollama rm <model-name>` | Delete a model from your hard drive to free up space |

---

## Troubleshooting Tips

* **`'ollama' is not recognized as the name of a cmdlet...`**
  Close your current PowerShell window and open a **new** PowerShell window so Windows refreshes your system `PATH` environment variable.
* **Connection refused on `localhost:11434`**
  Make sure the Ollama desktop app is running. You can launch it from the **Start Menu** by searching for **Ollama**, or start the server manually in PowerShell with `ollama serve`.
* **Slow responses**
  Close heavy browser tabs or applications to free up RAM, or try a smaller model such as `llama3.2:1b` (`ollama run llama3.2:1b`).