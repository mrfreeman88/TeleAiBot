import requests
from database import save_memory, get_memory
import state
from config import OPENROUTER_API_KEY


def ask_ai(user_id, text):

    history = get_memory(user_id)

    messages = [
        {
            "role": "system",
            "content": state.PERSONALITY
        }
    ]

    for msg in history:
        messages.append({
            "role": msg["role"],
            "content": msg["content"]
        })

    messages.append({
        "role": "user",
        "content": text
    })

    url = "https://openrouter.ai/api/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "openai/gpt-4o-mini",
        "messages": messages
    }

    response = requests.post(url, json=payload, headers=headers)

    print("STATUS:", response.status_code)
    print("TEXT:", response.text)

    data = response.json()

    try:
        answer = data["choices"][0]["message"]["content"]
    except Exception as e:
        print("PARSE ERROR:", e)
        answer = "خطا در دریافت پاسخ از AI"

    save_memory(user_id, "user", text)
    save_memory(user_id, "assistant", answer)

    return answer