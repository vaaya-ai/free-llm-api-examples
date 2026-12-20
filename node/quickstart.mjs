// The smallest useful call to the free LLM API, with the official OpenAI SDK.
//
//   npm install
//   export VAAYA_API_KEY=...
//   node quickstart.mjs

import OpenAI from 'openai'

const client = new OpenAI({
  baseURL: 'https://vaaya.ai/api/llm/v1',
  apiKey: process.env.VAAYA_API_KEY,
})

// .withResponse() returns the headers too. The free tier sends
// x-vaaya-free-tokens-left and x-vaaya-free-resets-in-seconds on every call.
const { data: reply, response } = await client.chat.completions
  .create({
    model: 'openai/gpt-oss-120b:free', // or 'vaaya/free' for DeepSeek V4.1 Flash
    messages: [{ role: 'user', content: 'Explain HTTP 429 to a new developer in three sentences.' }],
  })
  .withResponse()

console.log(reply.choices[0].message.content)
console.log()
console.log('tokens used:', reply.usage?.total_tokens)
console.log('free tokens left today:', response.headers.get('x-vaaya-free-tokens-left'))
