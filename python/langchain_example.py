"""LangChain with the free LLM API. ChatOpenAI takes any OpenAI-compatible base URL.

    pip install langchain-openai
    export VAAYA_API_KEY=...
    python langchain_example.py
"""

import os

from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(
    model="google/gemma-4-26b-a4b-it:free",  # the free model that is best with other languages
    base_url="https://vaaya.ai/api/llm/v1",
    api_key=os.environ["VAAYA_API_KEY"],
    max_tokens=500,
)

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "Translate the user's text into {language}. Reply with the translation only."),
        ("user", "{text}"),
    ]
)

chain = prompt | llm | StrOutputParser()

for language in ["Spanish", "Japanese", "Indonesian", "Hindi"]:
    print(language, "->", chain.invoke({"language": language, "text": "The build is green, ship it."}))
