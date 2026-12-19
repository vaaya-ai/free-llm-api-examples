#!/usr/bin/env bash
# Speech to text with Whisper Large v3 Turbo. Free: 30 minutes of audio a day.
# It detects the language by itself; pass -F language=hi (or es, ja, ...) to
# pin it. response_format: json, text, srt, vtt or verbose_json.
#
# Files up to 4.5 MB go in the form. For a bigger recording (up to 25 MB),
# send JSON with a link instead:
#   -H "Content-Type: application/json" \
#   -d '{"model": "vaaya/free", "url": "https://example.com/talk.mp3", "response_format": "srt"}'
#
#   export VAAYA_API_KEY=...
#   bash transcribe.sh meeting.mp3
set -euo pipefail

FILE="${1:-meeting.mp3}"

curl https://vaaya.ai/api/llm/v1/audio/transcriptions \
  -H "Authorization: Bearer $VAAYA_API_KEY" \
  -F model=vaaya/free \
  -F file=@"$FILE" \
  -F response_format=srt \
  -o "${FILE%.*}.srt"

echo "saved ${FILE%.*}.srt"
