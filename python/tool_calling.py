"""Tool calling: the model asks for a function, we run it, the model answers.

    pip install openai
    export VAAYA_API_KEY=...
    python tool_calling.py

GPT-OSS 120B is the free model to use for tools.
"""

import json
import os
from datetime import date

from openai import OpenAI

client = OpenAI(
    base_url="https://vaaya.ai/api/llm/v1",
    api_key=os.environ["VAAYA_API_KEY"],
)
MODEL = "openai/gpt-oss-120b:free"


def days_between(start: str, end: str) -> dict:
    """The one tool. Dates are YYYY-MM-DD."""
    d = (date.fromisoformat(end) - date.fromisoformat(start)).days
    return {"start": start, "end": end, "days": d}


TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "days_between",
            "description": "Count the days between two dates.",
            "parameters": {
                "type": "object",
                "properties": {
                    "start": {"type": "string", "description": "Start date, YYYY-MM-DD"},
                    "end": {"type": "string", "description": "End date, YYYY-MM-DD"},
                },
                "required": ["start", "end"],
            },
        },
    }
]

messages = [
    {
        "role": "user",
        "content": f"Today is {date.today().isoformat()}. How many days until 15 August 2027?",
    }
]

first = client.chat.completions.create(model=MODEL, messages=messages, tools=TOOLS)
msg = first.choices[0].message
messages.append(msg)

for call in msg.tool_calls or []:
    args = json.loads(call.function.arguments)
    result = days_between(**args)
    print(f"model called days_between({args}) -> {result}")
    messages.append({"role": "tool", "tool_call_id": call.id, "content": json.dumps(result)})

final = client.chat.completions.create(model=MODEL, messages=messages, tools=TOOLS)
print(final.choices[0].message.content)
