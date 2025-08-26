# PythonProject1 — Gemini Chat CLI

An interactive command-line chat script that talks to Google’s Gemini model and saves a summary of your conversation to a JSON file.

## Features
- Chat interactively with a Gemini model from your terminal.
- End the session by typing `quit`.
- Automatically summarizes the session and appends it to `conversation_data.json`.

## Requirements
- Python 3.8+
- A Google Generative AI API key
- Dependencies:
  - `google-generativeai`

## Installation
1. Create and activate a virtual environment (recommended):
   - macOS/Linux:
     - `python3 -m venv .venv`
     - `source .venv/bin/activate`
   - Windows (PowerShell):
     - `py -m venv .venv`
     - `.venv\Scripts\Activate.ps1`

2. Install dependencies:
   - `pip install google-generativeai`

## Configuration
The script expects a Google Generative AI API key. In `chat.py`, the API key is currently configured with:

```python
import google.generativeai as genai
# Replace "YOUR_API_KEY" with the actual API key
genai.configure(api_key="YOUR_API_KEY")
```

For better security, consider using an environment variable instead of hardcoding the key. Example change in `chat.py`:

```python
import os
import google.generativeai as genai
api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    raise RuntimeError("Set GOOGLE_API_KEY environment variable with your API key.")
genai.configure(api_key=api_key)
```

Then set the environment variable before running:
- macOS/Linux: `export GOOGLE_API_KEY="your_key_here"`
- Windows (PowerShell): `$env:GOOGLE_API_KEY = "your_key_here"`

### Model
The script uses the model name `gemini-2.0-flash` by default inside `chat.py`. You can change it where `chat_with_gemini` and `summarize_conversation` are called if you want a different model.

## Usage
From the project root:

```
python chat.py
```

- Type your messages at the `You:` prompt.
- Type `quit` (lowercase) to end the conversation.
- After quitting, the script will summarize the conversation and append the summary to `conversation_data.json`.

## Output Data
- `conversation_data.json`: A JSON array where each element represents one session’s summary, e.g.:

```json
[
  {
    "summary": "...session summary text..."
  }
]
```

If the file does not exist, it will be created. If it exists but contains invalid JSON, the script will start a fresh array.

## Troubleshooting
- Missing dependency: Run `pip install google-generativeai`.
- Invalid/absent API key: Ensure the key is correctly set (hardcoded or via `GOOGLE_API_KEY`).
- Permission issues writing `conversation_data.json`: Ensure you have write permissions in the project directory.

## Notes
- Avoid committing real API keys to version control. Prefer environment variables or a local untracked configuration file.
- The script contains two `chat_with_gemini` function definitions; Python will use the second one. This does not break functionality, but you may consolidate them for clarity.

## License
Add your preferred license here (e.g., MIT).