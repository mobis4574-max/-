# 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

import requests

API_URL = "https://openrouter.ai/api/v1/chat/completions"
HEADERS = {
    "Authorization": "Bearer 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",
    "Content-Type": "application/json"
}

def ask(prompt):
    payload = {
        "model": "mistralai/devstral-2512:free",
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "max_tokens": 150
    }

    r = requests.post(API_URL, headers=HEADERS, json=payload)
    return r.json()['choices'][0]['message']['content']