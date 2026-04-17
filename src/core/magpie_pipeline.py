# src/core/magpie_pipeline.py

import random
import requests
import pandas as pd
from concurrent.futures import ThreadPoolExecutor, as_completed
from tqdm import tqdm

from src.configs.magpie_domain import get_subdomains


# -------------------------
# GLOBAL CONFIG (CLEAN)
# -------------------------
API_URL = "https://api.tensorstudio.ai/sglang/v1/chat/completions"
API_KEY = "AVTXOTWZab9v8WExZMNcGXdCFPCmon4LQPMWP6iS32w2"
MODEL = "openai/gpt-oss-120b"


# -------------------------
# LLM CALL
# -------------------------
def call_llm(messages):

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": MODEL,
        "messages": messages,
        "temperature": 0.1,
        "max_tokens": 500
    }

    try:
        response = requests.post(API_URL, headers=headers, json=payload, timeout=60)
        return response.json()["choices"][0]["message"]["content"]
    except:
        return None


# -------------------------
# GENERATE INSTRUCTION
# -------------------------
def generate_instruction(domain, subdomain, difficulty):

    prompt = f"""
You are generating high-quality instructions for LLM training.

Domain: {domain}
Subdomain: {subdomain}
Difficulty: {difficulty}

Rules:
- Match difficulty
- Stay in subdomain
- No explanation
- Max 40 words

Return:
Instruction: <text>
"""

    output = call_llm([{"role": "system", "content": prompt}])

    if not output:
        return None

    try:
        return output.split("Instruction:")[1].strip()
    except:
        return None


# -------------------------
# GENERATE RESPONSE
# -------------------------
def generate_response(instruction):

    return call_llm([
        {"role": "system", "content": "Answer the instruction correctly and clearly."},
        {"role": "user", "content": instruction}
    ])


# -------------------------
# LLM JUDGE
# -------------------------
def llm_judge(instruction, response):

    prompt = f"""
Instruction:
{instruction}

Response:
{response}

Check correctness, completeness, and relevance.

Reply ONLY:
PASS or FAIL
"""

    result = call_llm([{"role": "user", "content": prompt}])

    if not result:
        return "fail"

    return "pass" if "PASS" in result.upper() else "fail"


# -------------------------
# GENERATE SAMPLE
# -------------------------
def generate_sample(domain, task):

    subdomain, difficulty = task

    instruction = generate_instruction(domain, subdomain, difficulty)
    if not instruction:
        return None

    response = generate_response(instruction)
    if not response:
        return None

    if len(instruction) < 20 or len(response) < 30:
        return None

    if llm_judge(instruction, response) == "fail":
        return None

    # ❗ REMOVE response from final output
    return {
        "Domain": domain,
        "Subdomain": subdomain,
        "Instruction": instruction,
        "Difficulty": difficulty
    }       


# -------------------------
# MAIN PIPELINE
# -------------------------
def run_pipeline(domain, samples_per_subdomain, max_workers, output_path):

    subdomains = get_subdomains(domain)
    difficulty_levels = [0, 1, 2, 3, 4]

    tasks = []
    for sub in subdomains:
        for _ in range(samples_per_subdomain):
            tasks.append((sub, random.choice(difficulty_levels)))

    random.shuffle(tasks)

    data = []

    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = [executor.submit(generate_sample, domain, t) for t in tasks]

        for future in tqdm(as_completed(futures), total=len(tasks)):
            res = future.result()
            if res:
                data.append(res)

    df = pd.DataFrame(data)
    df = df.drop_duplicates(subset=["Instruction"])

    df.to_parquet(output_path, index=False)

    print(f"Saved {len(df)} samples → {output_path}")