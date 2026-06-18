# AI Chat Bot 🤖

A simple, clean command-line chatbot powered by Anthropic's Claude API.

## Features

- Clean, minimal codebase (single file, easy to read and extend)
- Maintains conversation history during a session
- Reset command to start a fresh conversation
- Friendly CLI interface

## Project Structure

```
ai-chat-bot/
├── chatbot.py        # Main chatbot application
├── requirements.txt  # Python dependencies
└── README.md         # This file
```

## Setup

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Set your Anthropic API key** as an environment variable:

   macOS / Linux:
   ```bash
   export ANTHROPIC_API_KEY="your-api-key-here"
   ```

   Windows (PowerShell):
   ```powershell
   setx ANTHROPIC_API_KEY "your-api-key-here"
   ```

   Get a key at: https://console.anthropic.com/

3. **Run the chatbot:**
   ```bash
   python chatbot.py
   ```

## Usage

Once running, just type your messages and press Enter:

```
You: Hello!
Bot: Hi there! How can I help you today?

You: What's the capital of France?
Bot: The capital of France is Paris.
```

### Commands

| Command         | Description                        |
|-----------------|-------------------------------------|
| `reset`         | Clears the conversation history    |
| `exit` / `quit` | Exits the chatbot                  |

## Customization

You can change the model or personality by editing the `ChatBot` initialization in `chatbot.py`:

```python
bot = ChatBot(
    model="claude-sonnet-4-6",
    system_prompt="You are a witty pirate-themed assistant."
)
```

## License

Free to use and modify for personal or commercial projects.
