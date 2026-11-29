
import os
import csv
import time
from datetime import datetime, timezone

import tiktoken
from dotenv import load_dotenv
from groq import Groq, APIStatusError

# Load API key
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found in .env file")

# Initialize Groq client
client = Groq(
    api_key=api_key,
    max_retries=0
)

MODEL = "openai/gpt-oss-20b"

# Price per million tokens (USD)
INPUT_PRICE = 0.075
OUTPUT_PRICE = 0.30

# Tokenizer
encoding = tiktoken.get_encoding("o200k_base")

LOG_FILE = "cost_log.csv"

# Create CSV file if it doesn't exist
if not os.path.exists(LOG_FILE):
    with open(LOG_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([
            "Timestamp",
            "Model",
            "Input Tokens",
            "Output Tokens",
            "Estimated Cost (USD)"
        ])


def estimate_tokens(text):
    return len(encoding.encode(text))


def log_usage(input_tokens, output_tokens):
    input_cost = (input_tokens / 1_000_000) * INPUT_PRICE
    output_cost = (output_tokens / 1_000_000) * OUTPUT_PRICE

    total_cost = input_cost + output_cost

    with open(LOG_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([
            datetime.now(timezone.utc).isoformat(),
            MODEL,
            input_tokens,
            output_tokens,
            round(total_cost, 10)
        ])

    print("\nToken Usage (estimated):")
    print("Input tokens:", input_tokens)
    print("Output tokens:", output_tokens)
    print("Estimated cost: $", round(total_cost, 10))


def get_stream_with_retry(messages):
    """Retry API requests for HTTP 429 and 5xx errors."""

    max_attempts = 3

    for attempt in range(max_attempts):
        try:
            return client.chat.completions.create(
                model=MODEL,
                messages=messages,
                stream=True
            )

        except APIStatusError as error:
            status = error.status_code

            if status == 429 or 500 <= status <= 599:
                if attempt == max_attempts - 1:
                    raise

                wait_time = 2 ** attempt

                print(
                    f"\nRequest failed with HTTP {status}. "
                    f"Retrying in {wait_time} seconds..."
                )

                time.sleep(wait_time)

            else:
                raise


# Conversation history
messages = [
    {
        "role": "system",
        "content": "You are a helpful and friendly AI assistant."
    }
]

print("\n===== AI CHATBOT =====")
print("Type 'exit' or 'quit' to stop.\n")

while True:
    user_input = input("You: ").strip()

    if user_input.lower() in ["exit", "quit"]:
        print("Bot: Goodbye!")
        break

    if not user_input:
        continue

    messages.append({
        "role": "user",
        "content": user_input
    })

    try:
        # Estimate input tokens
        input_text = "\n".join(
            message["content"] for message in messages
        )
        input_tokens = estimate_tokens(input_text)

        # Get streaming response with retry handling
        response = get_stream_with_retry(messages)

        print("\nBot: ", end="", flush=True)

        bot_reply = ""

        for chunk in response:
            if chunk.choices:
                content = chunk.choices[0].delta.content

                if content:
                    print(content, end="", flush=True)
                    bot_reply += content

        print("\n")

        # Save response to conversation history
        messages.append({
            "role": "assistant",
            "content": bot_reply
        })

        # Estimate output tokens and log cost
        output_tokens = estimate_tokens(bot_reply)

        log_usage(input_tokens, output_tokens)

    except Exception as error:
        print("\nError:", error)

        # Remove unsuccessful user message
        messages.pop()


