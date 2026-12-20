// The Vercel AI SDK with the free LLM API, through its OpenAI-compatible provider.
//
//   npm install
//   export VAAYA_API_KEY=...
//   node ai-sdk.mjs

import { createOpenAICompatible } from '@ai-sdk/openai-compatible'
import { generateText, streamText } from 'ai'

const vaaya = createOpenAICompatible({
  name: 'vaaya',
  baseURL: 'https://vaaya.ai/api/llm/v1',
  apiKey: process.env.VAAYA_API_KEY,
})

// One answer, all at once.
const { text, usage } = await generateText({
  model: vaaya('openai/gpt-oss-120b:free'),
  prompt: 'Give me three names for a CLI that cleans up old git branches.',
})
console.log(text)
console.log(usage)

// The same, streamed. In a Next.js route you would return result.toTextStreamResponse().
const result = streamText({
  model: vaaya('deepseek/deepseek-v4.1-flash:free'),
  prompt: 'Write a haiku about a merge conflict.',
})
for await (const part of result.textStream) process.stdout.write(part)
process.stdout.write('\n')
