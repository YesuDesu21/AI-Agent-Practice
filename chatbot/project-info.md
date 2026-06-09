## Auto expense auditor

Scenario: You receive a text or voice message from your phone via Telegram containing details of a business expense (e.g., "Spent 450 PHP on coffee with the dev team for a project review"), or you drop a raw text receipt file into a local directory.  Your custom OpenClaw agent will autonomously detect the new entry, use a local, free LLM to extract the data structures (Item, Amount, Category, Currency), validate it, append it to a local CSV expense tracker, and send a structured summary log back to your chat app

## Tech Stack

- Python 
- OpenClaw (OpenClawd) Model: gemma4
- Local LLM (Ollama | llama 3.1)
- CSV for expense tracking
- Telegram API for chat integration