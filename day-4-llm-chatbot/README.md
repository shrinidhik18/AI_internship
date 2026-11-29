
# Day 4 - LLM APIs & Token Economics

## Project Overview
A streaming command-line chatbot built using the Groq API. It maintains conversation history, estimates token usage, calculates API costs, and logs usage in a CSV file.

## Features
- Groq API integration
- Secure API key management using environment variables
- Interactive chatbot with conversation history
- Streaming responses
- Token estimation using tiktoken
- Estimated API cost calculation
- CSV usage logging
- Retry handling for HTTP 429 and 5xx errors using exponential backoff

## Technologies Used
- Python
- Groq API
- Groq Python SDK
- python-dotenv
- tiktoken

## Setup Instructions

### Install dependencies
```bash
uv pip install groq python-dotenv tiktoken
```

### Configure API key
Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Never commit your actual API key.

### Run the chatbot
```bash
uv run --no-project --active chat.py
```

Type `exit` or `quit` to stop the chatbot.

## Token Economics
Input and output tokens are estimated using tiktoken. Estimated costs are calculated using the configured model rates.

All usage records are stored in `cost_log.csv`.

Note: Token counts and costs are estimates, not exact provider-reported usage.

## Retry Handling
HTTP 429 and 5xx request errors are retried up to three attempts using exponential backoff.

## Deliverables
- `chat.py`
- `.env.example`
- `.gitignore`
- `cost_log.csv`
- `README.md`
