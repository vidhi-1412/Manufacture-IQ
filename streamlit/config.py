import os
from dotenv import load_dotenv
load_dotenv()

def get_llm():
    from langchain_openai import ChatOpenAI
    api_key = os.environ.get("OPENROUTER_API_KEY", "").strip()
    if not api_key:
        raise ValueError("OPENROUTER_API_KEY not set.")
    return ChatOpenAI(
        model="openai/gpt-3.5-turbo",
        openai_api_key=api_key,
        openai_api_base="https://openrouter.ai/api/v1",
        temperature=0.7,
        max_tokens=2048,
        default_headers={
            "HTTP-Referer": "http://localhost:8501",
            "X-Title": "ManufactureIQ",
        },
    )
