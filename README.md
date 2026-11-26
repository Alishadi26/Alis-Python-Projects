# Python Projects

Python projects I'm building as I go deeper into the language, with a focus on **AI, APIs and automation**.

| Project | What it does | Tech |
|---|---|---|
| [Gemini Chatbot](gemini-chatbot/) | Terminal chatbot that remembers the conversation | `google-genai`, `python-dotenv` |

## Gemini Chatbot

A command-line chatbot built on Google's Gemini API.

- **Conversation memory**: uses a chat session, so follow-up questions work
- **Keeps your key out of the code**: the API key is read from `.env` and is never committed
- Handles errors cleanly: a missing key, a network failure or Ctrl+C won't crash it
- The model can be changed with the `GEMINI_MODEL` variable

```bash
cd gemini-chatbot
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env        # then paste your Gemini API key
python chatbot.py
```

```
Please enter your name to start chatting: Ali
Ali: what's a linked list in one line?
Bot is typing...
Bot: A chain of nodes where each node stores data and a pointer to the next one.
```

## Coming next
- [ ] Connect the chatbot to a web front-end ([Web-playground](https://github.com/Alishadi26/Web-playground))
- [ ] Automation scripts from *Automate the Boring Stuff with Python*
