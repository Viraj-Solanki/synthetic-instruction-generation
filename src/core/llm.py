import requests

API_URL = "https://api.tensorstudio.ai/sglang/v1/chat/completions"
API_KEY = "AVTXOTWZab9v8WExZMNcGXdCFPCmon4LQPMWP6iS32w2"
MODEL = "openai/gpt-oss-120b"

cache = {}

def llm(prompt, system_msg="Return only the rewritten instruction ,no any metatext. No explanation."):

    key = prompt + system_msg

    if key in cache:
        return cache[key]

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": system_msg},
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.7,
        "chat_template_kwargs": {"enable_thinking": False}
    }

    try:
        r = requests.post(API_URL, headers=headers, json=payload, timeout=60)

        if r.status_code != 200:
            return ""

        result = r.json()["choices"][0]["message"]["content"].strip()
        cache[key] = result
        return result

    except:
        return ""