import requests
from config import config

OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"


def call_llm(prompt: str) -> str:
    # Fallback when API key is missing
    if not config.OPENROUTER_API_KEY:
        return "LLM unavailable: OPENROUTER_API_KEY not set."

    headers = {
        "Authorization": f"Bearer {config.OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": config.MODEL,
        "messages": [
            {"role": "user", "content": prompt}
        ]
    }

    response = requests.post(OPENROUTER_URL, headers=headers, json=data)

    if response.status_code == 401:
        return "LLM unavailable: OpenRouter authentication failed (check OPENROUTER_API_KEY)."

    if response.status_code != 200:
        return f"Error: {response.text}"

    result = response.json()
    return result["choices"][0]["message"]["content"]