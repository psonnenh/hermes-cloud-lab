
import os
import requests


API_URL = "https://api.deepseek.com/chat/completions"


def ask_deepseek(prompt, model="deepseek-chat"):
    """Envía una consulta a DeepSeek."""

    api_key = os.environ.get("DEEPSEEK_API_KEY")

    if not api_key:
        raise ValueError(
            "Falta configurar DEEPSEEK_API_KEY"
        )

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": model,
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],
        "temperature": 0.2
    }

    response = requests.post(
        API_URL,
        headers=headers,
        json=payload,
        timeout=120
    )

    response.raise_for_status()

    return response.json()["choices"][0]["message"]["content"]
  
