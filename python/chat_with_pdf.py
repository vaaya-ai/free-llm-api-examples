"""Ask questions about a long PDF with DeepSeek V4.1 Flash (1M token context).

    pip install openai pypdf
    export VAAYA_API_KEY=...
    python chat_with_pdf.py annual-report.pdf

No chunking and no vector database: the whole PDF goes into the prompt, so the
model sees every page.

Do the maths before you start. Every question sends the whole PDF again, and
the free tier is 200,000 tokens a day. A 50,000-token PDF (about 100 pages of
text) gives you around three questions a day. Ask several questions in one
message to get more out of it. For bigger files or more questions, add credit
and pass --model deepseek/deepseek-v4.1-flash (the paid version of the same model).
"""

import argparse
import os

from openai import APIStatusError, OpenAI
from pypdf import PdfReader

FREE_DAILY_TOKENS = 200_000

parser = argparse.ArgumentParser()
parser.add_argument("pdf")
parser.add_argument("--model", default="deepseek/deepseek-v4.1-flash:free")
args = parser.parse_args()

client = OpenAI(
    base_url="https://vaaya.ai/api/llm/v1",
    api_key=os.environ["VAAYA_API_KEY"],
)

pages = PdfReader(args.pdf).pages
text = "\n\n".join(f"[page {i + 1}]\n{p.extract_text() or ''}" for i, p in enumerate(pages))
approx_tokens = len(text) // 4  # rough rule for English: 4 characters a token

print(f"{len(pages)} pages, about {approx_tokens:,} tokens.")
if args.model.endswith(":free"):
    if approx_tokens > FREE_DAILY_TOKENS * 0.8:
        raise SystemExit(
            "This PDF is too big for the free daily allowance. "
            "Use a smaller file or a paid model with --model deepseek/deepseek-v4.1-flash."
        )
    print(
        "Each question costs at least that much. Expect about "
        f"{max(1, FREE_DAILY_TOKENS // max(approx_tokens, 1))} questions today on the free tier."
    )

system = (
    "Answer questions about the document below. Quote the page number for every claim, "
    "like [page 12]. If the document does not say, reply that it does not say.\n\n" + text
)

while True:
    try:
        question = input("\nquestion> ").strip()
    except (EOFError, KeyboardInterrupt):
        break
    if not question:
        continue
    try:
        reply = client.chat.completions.create(
            model=args.model,
            messages=[{"role": "system", "content": system}, {"role": "user", "content": question}],
            max_tokens=1500,
        )
    except APIStatusError as e:
        body = e.body if isinstance(e.body, dict) else {}
        print((body.get("error") or {}).get("message") or f"API error {e.status_code}")
        continue
    print(reply.choices[0].message.content)
    print(f"[{reply.usage.prompt_tokens:,} in, {reply.usage.completion_tokens:,} out]")
