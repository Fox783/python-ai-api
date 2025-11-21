import requests

OLLAMA_URL = "http://localhost:11434/api/generate"

def ollama(prompt: str) -> str:
    payload = {
        "model": "llama3.2:1b",
        "prompt": prompt,
        "stream": False
    }

    r = requests.post(OLLAMA_URL, json=payload)

    if r.status_code != 200:
        return "ERROR: Ollama no respondió correctamente"

    return r.json().get("response", "").strip()
