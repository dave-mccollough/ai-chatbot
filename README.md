# AI Chatbot

- A simple AI assistant app.

## Requirements

- Install [Ollama](https://ollama.com/)

- Download qwen3:4b model
  - `ollama pull qwen3:4b`
- Install [Python](https://www.python.org/downloads/)

- Create Python virtual environment
  - Mac/Linux
    - `python3 -m venv .venv`
  - Windows
    - `python -m venv .venv`

- Activate virtual environment
  - Mac/Linux
    - `source .venv/bin/activate`
  - Windows
    - `.venv\Scripts\activate`

- Install `python-dotenv`
  - `pip install python-dotenv`

- Install OpenAI SDK
  - `pip install openai`

- Add .env file
  ```
  BASE_URL=http://localhost:11434/v1
  API_KEY=ollama
  MODEL=qwen3:4b
  ```

## Running the app

- `python3 chatbot.py`

## Exit virtual environment

- `deactivate`
