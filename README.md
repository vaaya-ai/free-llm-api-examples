# free-llm-api-examples

Copy-paste examples for a free, OpenAI-compatible LLM API. Four open models (GPT-OSS 120B, DeepSeek V4.1 Flash, Gemma 4 26B, GPT-OSS 20B), plus text to speech and speech to text, on one key.

**Get a free key:** [vaaya.ai/free-llm-api](https://vaaya.ai/free-llm-api?utm_source=github&utm_medium=list&utm_campaign=free-llm-api&utm_content=examples-readme). Sign in, connect a GitHub account that is at least 90 days old, copy the key. No card.

We run this API (Vaaya) and wrote these examples. Issues and pull requests are welcome.

## What is free

| | |
| --- | --- |
| Base URL | `https://vaaya.ai/api/llm/v1` (OpenAI-compatible: chat completions, streaming, tool calls) |
| Tokens | 200,000 a day per key, shared across the four models |
| Rate | 30 requests a minute |
| Output | Up to 8,192 tokens per answer |
| Speech | 5,000 characters a day (Kokoro 82M, 54 voices in 8 languages) |
| Transcription | 30 minutes of audio a day (Whisper Large v3 Turbo) |
| Reset | Midnight IST, which is 18:30 UTC |
| Your data | Prompts are not used to train models |
| Who | One key per GitHub account at least 90 days old. Not available in mainland China |

| Model id | Model | Context | Good for |
| --- | --- | --- | --- |
| `openai/gpt-oss-120b:free` | GPT-OSS 120B | 131K | Reasoning and tool calling |
| `deepseek/deepseek-v4.1-flash:free` | DeepSeek V4.1 Flash | 1M | Long documents and coding |
| `google/gemma-4-26b-a4b-it:free` | Gemma 4 26B | 262K | Images in, many languages |
| `openai/gpt-oss-20b:free` | GPT-OSS 20B | 131K | The fastest replies |
| `vaaya/free` | GPT-OSS 120B, with DeepSeek V4.1 Flash as fallback | | When you don't want to pick |

Past the daily limit, free calls return HTTP 429 until the reset. To keep going the same day, add credit ($5 by card, or ₹99 by UPI in India) and switch to a paid model on the same key, for example `deepseek/deepseek-v4.1-flash`.

## Setup

```bash
git clone https://github.com/vaaya-ai/free-llm-api-examples && cd free-llm-api-examples
export VAAYA_API_KEY=...        # or copy .env.example to .env and load it your way
```

Every example reads the key from `VAAYA_API_KEY`. Never commit a real key.

## Examples

| Folder | File | What it shows |
| --- | --- | --- |
| python | `quickstart.py` | One call with the OpenAI SDK, and how many free tokens are left today |
| python | `streaming.py` | Streaming tokens as they arrive |
| python | `tool_calling.py` | A function the model calls, then a final answer |
| python | `telegram_bot.py` | A Telegram bot with per-chat memory |
| python | `chat_with_pdf.py` | Questions about a whole PDF with DeepSeek V4.1 Flash's 1M context |
| python | `langchain_example.py` | LangChain's `ChatOpenAI` pointed at the free API |
| node | `quickstart.mjs` | One call with the OpenAI SDK for Node |
| node | `ai-sdk.mjs` | The Vercel AI SDK: `generateText` and `streamText` |
| curl | `chat.sh`, `speech.sh`, `transcribe.sh` | Chat, text to speech and speech to text from the shell |
| n8n | `free-llm-chat-agent.json` | An n8n chat agent on a free model |
| opencode | `opencode.json` | The four free models in opencode |

Python: `pip install -r python/requirements.txt`, then `python python/quickstart.py`.
Node: `cd node && npm install && node quickstart.mjs`.

## n8n

1. In n8n, create an **OpenAI** credential. Paste your key as the API Key and set Base URL to `https://vaaya.ai/api/llm/v1`. Name it `Vaaya free LLM API`.
2. Import `n8n/free-llm-chat-agent.json` (Workflows, Import from file).
3. Open the model node and pick the credential. Open the chat and say hi.

If your n8n version shows a **Use Responses API** switch on the OpenAI Chat Model node, turn it off. This API speaks Chat Completions.

n8n's OpenAI node sends `whisper-1` for transcription, and that works here too, inside the 30 free minutes a day.

## opencode

Copy `opencode/opencode.json` into your project root (or merge it into `~/.config/opencode/opencode.json`), export `VAAYA_API_KEY`, run `opencode`, and pick a model with `/models`.

A coding agent sends a large system prompt and your files on every turn, so 200,000 tokens a day lasts roughly 10 to 30 agent turns. Use it for small tasks and to try the models, not for a full day of agent work.

## chat_with_pdf.py

The script puts the whole PDF in the prompt, so every question costs the PDF's tokens again. A 50,000-token PDF gives about three questions a day on the free tier. It stops before sending a PDF that is too big for the daily allowance.

## Errors

| You see | It means |
| --- | --- |
| 401 `invalid_api_key` | The key is wrong, or `VAAYA_API_KEY` is not set in this shell |
| "Free models need a one-time GitHub check" | Open the key page and connect GitHub, then retry |
| 429 "You have used today's 200,000 free tokens" | Wait for midnight IST, or add credit and use a paid model |
| 429 "Free models allow 30 requests a minute" | Slow down and retry after a minute |
| "Free models have reached today's limit for everyone" | The free pool is paused until midnight IST. Paid models still work |

## Licence

MIT. See [LICENSE](LICENSE).
