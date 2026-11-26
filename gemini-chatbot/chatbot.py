"""Terminal chatbot powered by Google's Gemini API.

Keeps the whole conversation in memory, so the bot remembers what you said
earlier in the session.
"""
import os
import sys

from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.6-flash")
EXIT_WORDS = {"bye", "exit", "quit", "goodbye"}


def main() -> None:
    if not API_KEY:
        sys.exit("Missing GEMINI_API_KEY. Copy .env.example to .env and add your key.")

    client = genai.Client(api_key=API_KEY)
    chat = client.chats.create(model=MODEL)  # chat session = conversation memory

    name = input("Please enter your name to start chatting: ").strip() or "You"
    print("Type anything to chat, or 'bye' to exit.\n")

    while True:
        try:
            message = input(f"{name}: ").strip()
        except (KeyboardInterrupt, EOFError):
            print(f"\nBot: Goodbye, {name}!")
            break

        if not message:
            continue
        if message.lower() in EXIT_WORDS:
            print(f"Bot: Goodbye, {name}!")
            break

        print("Bot is typing...")
        try:
            response = chat.send_message(message)
            print("Bot:", response.text, "\n")
        except Exception as err:  # network / quota / key errors
            print(f"Bot: Something went wrong ({err}). Try again.\n")


if __name__ == "__main__":
    main()
