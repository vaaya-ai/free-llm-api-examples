"""A Telegram bot that answers with a free model.

    pip install openai python-telegram-bot
    export VAAYA_API_KEY=...          # free key: see the README
    export TELEGRAM_BOT_TOKEN=...     # from @BotFather on Telegram
    python telegram_bot.py

The bot keeps the last 10 messages of each chat in memory, so it follows a
conversation. Restarting the bot forgets everything.

The free tier is 200,000 tokens a day for your whole key, shared by everyone
who talks to the bot. Fine for you and a few friends, not for a public bot.
"""

import os
from collections import defaultdict, deque

from openai import APIStatusError, AsyncOpenAI
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes, MessageHandler, filters

client = AsyncOpenAI(
    base_url="https://vaaya.ai/api/llm/v1",
    api_key=os.environ["VAAYA_API_KEY"],
)
MODEL = "vaaya/free"  # DeepSeek V4.1 Flash, falls back to GPT-OSS 120B if it is busy
SYSTEM = "You are a helpful assistant in a Telegram chat. Keep answers short and use plain text."

history: dict[int, deque] = defaultdict(lambda: deque(maxlen=10))


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    history[update.effective_chat.id].clear()
    await update.message.reply_text("Hi. Ask me anything. /start clears the conversation.")


async def answer(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    chat_id = update.effective_chat.id
    history[chat_id].append({"role": "user", "content": update.message.text})
    await context.bot.send_chat_action(chat_id, "typing")

    try:
        reply = await client.chat.completions.create(
            model=MODEL,
            messages=[{"role": "system", "content": SYSTEM}, *history[chat_id]],
            max_tokens=800,
        )
        text = reply.choices[0].message.content or "(empty answer)"
        history[chat_id].append({"role": "assistant", "content": text})
    except APIStatusError as e:
        # 429 means the daily allowance or the 30-a-minute limit is used up.
        # The API's error message says which, and when it resets.
        body = e.body if isinstance(e.body, dict) else {}
        text = (body.get("error") or {}).get("message") or f"API error {e.status_code}"

    # Telegram caps a message at 4,096 characters.
    for i in range(0, len(text), 4000):
        await update.message.reply_text(text[i : i + 4000])


def main() -> None:
    app = Application.builder().token(os.environ["TELEGRAM_BOT_TOKEN"]).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, answer))
    app.run_polling()


if __name__ == "__main__":
    main()
