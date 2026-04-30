import os
from dotenv import load_dotenv

load_dotenv()

def get_llm():
    # Key is injected at runtime from sidebar input via run_agents() in app.py
    api_key = os.environ.get("OPENROUTER_API_KEY", "")
    if not api_key:
        raise ValueError("OPENROUTER_API_KEY not set. Please enter it in the sidebar.")
    return "openrouter/openai/gpt-3.5-turbo"