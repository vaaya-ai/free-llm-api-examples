#!/usr/bin/env bash
# Text to speech with Kokoro 82M. Free: 5,000 characters a day, up to 4,096 per
# request. Voices start with the language and f/m: af_heart (US English),
# bf_emma (UK English), hf_alpha (Hindi), ef_dora (Spanish), jf_alpha
# (Japanese), pf_dora (Portuguese). Formats: mp3, wav, opus, flac, pcm.
#
#   export VAAYA_API_KEY=...
#   bash speech.sh
set -euo pipefail

curl https://vaaya.ai/api/llm/v1/audio/speech \
  -H "Authorization: Bearer $VAAYA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "vaaya/free",
    "voice": "af_heart",
    "input": "Your build finished. Two tests failed, both in the payments module.",
    "response_format": "mp3"
  }' \
  -o speech.mp3

echo "saved speech.mp3"
