"""Stream the answer token by token.

    pip install openai
    export VAAYA_API_KEY=...
    python streaming.py "Write a 10-line Python CLI that renames photos by date"
"""

import os
import sys

from openai import OpenAI

client = OpenAI(
    base_url="https://vaaya.ai/api/llm/v1",
    api_key=os.environ["VAAYA_API_KEY"],
)

prompt = " ".join(sys.argv[1:]) or "Write a limerick about a flaky CI pipeline."

stream = client.chat.completions.create(
    model="openai/gpt-oss-20b:free",  # the fastest of the four free models
    messages=[{"role": "user", "content": prompt}],
    stream=True,
    stream_options={"include_usage": True},
)

for chunk in stream:
    if chunk.choices and chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
    if chunk.usage:  # the last chunk carries the token count
        print(f"\n\n[{chunk.usage.total_tokens} tokens]")
