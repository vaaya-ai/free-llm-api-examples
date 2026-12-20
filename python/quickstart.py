"""The smallest useful call to the free LLM API.

    pip install openai
    export VAAYA_API_KEY=...      # free key: see the README
    python quickstart.py

Prints the answer, the tokens it used and how many free tokens are left today.
"""

import os

from openai import OpenAI

client = OpenAI(
    base_url="https://vaaya.ai/api/llm/v1",
    api_key=os.environ["VAAYA_API_KEY"],
)

# with_raw_response gives us the headers too. The free tier sends
# x-vaaya-free-tokens-left and x-vaaya-free-resets-in-seconds on every call.
raw = client.chat.completions.with_raw_response.create(
    model="openai/gpt-oss-120b:free",  # or "vaaya/free" for DeepSeek V4.1 Flash
    messages=[
        {"role": "user", "content": "Explain HTTP 429 to a new developer in three sentences."}
    ],
)
reply = raw.parse()

print(reply.choices[0].message.content)
print()
print(f"tokens used: {reply.usage.total_tokens}")
print(f"free tokens left today: {raw.headers.get('x-vaaya-free-tokens-left')}")
print(f"resets in: {int(raw.headers.get('x-vaaya-free-resets-in-seconds', 0)) // 60} minutes")
