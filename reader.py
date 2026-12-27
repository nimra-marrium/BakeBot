
import os
from dotenv import load_dotenv
from openai import OpenAI
from pydantic import ValidationError
from schema import Order

load_dotenv()

# Connect to Gemini API
client = OpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

# Send messages to Gemini
def ask_model(messages):
    reply = client.chat.completions.create(
        model=os.getenv("MODEL", "gemini-3.5-flash-lite"),
        messages=messages,
        response_format={"type": "json_object"},
    )

    return reply.choices[0].message.content

# Extract and validate customer order
def read_order(text):

    # Read bakery instructions
    with open("prompt.txt", encoding="utf-8") as file:
        prompt = file.read()

    # Prepare messages
    messages = [
        {"role": "system", "content": prompt},
        {"role": "user", "content": text},
    ]

    # Get Gemini response
    answer = ask_model(messages)

    try:
        # Validate JSON using Pydantic
        return Order.model_validate_json(answer)

    except ValidationError as error:

        # Ask Gemini to fix invalid JSON
        messages.append({"role": "assistant", "content": answer})

        messages.append({
            "role": "user",
            "content": f"Fix this JSON to match the schema. Reply with JSON only: {error}"
        })

        answer = ask_model(messages)

        # Validate corrected response
        return Order.model_validate_json(answer)