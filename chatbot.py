"""
AI Chat Bot
-----------
A simple, clean command-line chatbot powered by the Anthropic Claude API.

Usage:
    python chatbot.py

Setup:
    1. pip install -r requirements.txt
    2. Set your API key as an environment variable:
         export ANTHROPIC_API_KEY="your-key-here"   (Mac/Linux)
         setx ANTHROPIC_API_KEY "your-key-here"      (Windows)
    3. Run: python chatbot.py
"""

import os
import sys
from anthropic import Anthropic


class ChatBot:
    """A simple conversational AI chatbot with memory of the current session."""

    def __init__(self, model: str = "claude-sonnet-4-6", system_prompt: str = None):
        api_key = os.environ.get("ANTHROPIC_API_KEY")
        if not api_key:
            print("Error: ANTHROPIC_API_KEY environment variable not set.")
            print('Set it using: export ANTHROPIC_API_KEY="your-key-here"')
            sys.exit(1)

        self.client = Anthropic(api_key=api_key)
        self.model = model
        self.system_prompt = system_prompt or "You are a helpful, friendly AI assistant."
        self.history = []  # stores the conversation as a list of {"role", "content"} dicts

    def ask(self, user_message: str) -> str:
        """Send a message to Claude and return the reply, updating conversation history."""
        self.history.append({"role": "user", "content": user_message})

        response = self.client.messages.create(
            model=self.model,
            max_tokens=1024,
            system=self.system_prompt,
            messages=self.history,
        )

        reply = response.content[0].text
        self.history.append({"role": "assistant", "content": reply})
        return reply

    def reset(self):
        """Clear conversation history to start a fresh chat."""
        self.history = []


def print_banner():
    print("=" * 50)
    print("           🤖  AI CHAT BOT  🤖")
    print("=" * 50)
    print("Type your message and press Enter to chat.")
    print("Commands: 'reset' to clear history, 'exit' or 'quit' to leave.")
    print("-" * 50)


def main():
    bot = ChatBot(
        model="claude-sonnet-4-6",
        system_prompt="You are a witty pirate-themed assistant."
    )
    print_banner()

    while True:
        try:
            user_input = input("\nYou: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\n\nGoodbye!")
            break

        if not user_input:
            continue

        if user_input.lower() in ("exit", "quit"):
            print("Goodbye!")
            break

        if user_input.lower() == "reset":
            bot.reset()
            print("(Conversation history cleared.)")
            continue

        try:
            reply = bot.ask(user_input)
            print(f"\nBot: {reply}")
        except Exception as e:
            print(f"\nError: {e}")


if __name__ == "__main__":
    main()
