# Groq Chat App

A simple, fast chat application powered by the [Groq API](https://console.groq.com).
FastAPI backend with streaming responses and a single-file web UI.

## Features
- Token-by-token streaming replies
- Chat history kept in the browser (localStorage), "New chat" button
- Light/dark theme following your system setting
- Your Groq API key stays on the server, never in the browser

## Setup
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env        # add your GROQ_API_KEY
uvicorn app.main:app --reload --port 8000
```
Open http://localhost:8000

## Docker
```bash
docker build -t groq-chat .
docker run --env-file .env -p 8000:8000 groq-chat
```

## Configuration
| Variable | Required | Description |
|---|---|---|
| `GROQ_API_KEY` | Yes | Your Groq API key |
| `GROQ_MODEL` | No | Default `llama-3.3-70b-versatile`; check the Groq console for current models |
| `SYSTEM_PROMPT` | No | Controls the assistant's personality |

## Notes
- There is no login or rate limiting. Before deploying publicly, add authentication and
  rate limits, otherwise anyone can spend your Groq quota.
- Never commit `.env`.
