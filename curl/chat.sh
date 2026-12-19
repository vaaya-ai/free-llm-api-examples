#!/usr/bin/env bash
# Chat with a free model. -i prints the headers, including
# x-vaaya-free-tokens-left.
#
#   export VAAYA_API_KEY=...
#   bash chat.sh
set -euo pipefail

curl -i https://vaaya.ai/api/llm/v1/chat/completions \
  -H "Authorization: Bearer $VAAYA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "vaaya/free",
    "messages": [{"role": "user", "content": "Write a haiku about a 3am deploy"}]
  }'
