import requests

OLLAMA_URL = "http://localhost:11434/api/chat"


def call_llm(messages):

    payload = {
        "model": "phi3:mini",
        "messages": messages,
        "stream": False,
        "options": {
            "num_predict": 100
        }
    }

    response = requests.post(OLLAMA_URL, json=payload)
    response.raise_for_status()

    return response.json()["message"]["content"]