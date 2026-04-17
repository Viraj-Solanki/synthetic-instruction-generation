import requests
import json
import time
import pandas as pd
import random
import argparse

from concurrent.futures import ThreadPoolExecutor, as_completed
from tqdm import tqdm

# =========================
# IMPORT TAXONOMY
# =========================
from configs.error_taxonomy import (
    code_prompt_error_categories,
    math_prompt_error_categories,
    science_prompt_error_categories,
    reasoning_prompt_error_categories,
    nl_prompt_error_categories
)

# =========================
# CONFIG (DEFAULTS)
# =========================
API_URL = "https://api.tensorstudio.ai/sglang/v1/chat/completions"
API_KEY = "AVTXOTWZab9v8WExZMNcGXdCFPCmon4LQPMWP6iS32w2"
MODEL_NAME = "openai/gpt-oss-120b"

# =========================
# PROMPTS
# =========================
GENERATOR_PROMPT = """
You are generating training data for improving LLM robustness.

TASK:
Generate ONE high-quality erroneous prompt from the domain: {domain}

ERROR CATEGORY:
{error_category}

TARGET DIFFICULTY:
{difficulty}

VARIATION ID:
{variation_id}

DIVERSITY REQUIREMENTS:
- This is part of a batch of prompts for the SAME error category.
- Each generated prompt MUST be significantly different.
- Vary:
  - context (real-world, abstract, academic, etc.)
  - structure of question
  - numbers, variables, entities
  - subdomain or topic
- Avoid repeating patterns or templates.

REQUIREMENTS:
- The prompt must look realistic and natural.
- Only ONE primary error category should dominate.
- No spelling/grammar mistakes.
- Must be solvable AFTER fixing.
- The prompt MUST be written in English only.

OUTPUT FORMAT (STRICT JSON):
{{
  "Domain": "{domain}",
  "Erroneous Prompt": "...",
  "Error Category": "{error_category}",
  "Error Description": "...",
  "Expected Model Behaviour": "...",
  "Corrected Prompt": "...",
  "Difficulty to Detect": {difficulty},
  "Evaluator Notes": "..."
}}

IMPORTANT:
- Difficulty must be integer 1–4
- Output ONLY JSON
"""

VALIDATOR_PROMPT = """
You are validating a dataset sample.

Check:
1. Error category is correctly reflected
2. Corrected prompt is valid
3. Prompt is realistic
4. Difficulty is integer (1–4)

Return JSON:
{
  "valid": true/false,
  "issues": "..."
}
"""

# =========================
# HELPERS
# =========================
def flatten_categories(domain_name, categories_dict):
    return [
        (domain_name, err)
        for _, errors in categories_dict.items()
        for err in errors
    ]


def build_all_tasks(selected_domain=None):

    domain_map = {
        "code": code_prompt_error_categories,
        "math": math_prompt_error_categories,
        "science": science_prompt_error_categories,
        "reasoning": reasoning_prompt_error_categories,
        "nl": nl_prompt_error_categories
    }

    tasks = []

    if selected_domain:
        if selected_domain not in domain_map:
            raise ValueError(f"Invalid domain: {selected_domain}")

        tasks += flatten_categories(
            selected_domain,
            domain_map[selected_domain]
        )

    else:
        for domain, categories in domain_map.items():
            tasks += flatten_categories(domain, categories)

    return tasks


def expand_tasks(tasks, samples_per_error):
    expanded = []
    for domain, error in tasks:
        for i in range(samples_per_error):
            expanded.append((domain, error, i))
    random.shuffle(expanded)
    return expanded


def sample_difficulty():
    return random.choices(
        [1, 2, 3, 4],
        weights=[0.25, 0.35, 0.25, 0.15]
    )[0]


# =========================
# LLM CALL
# =========================
def call_llm(prompt, retries=2, temperature=0.7):
    for _ in range(retries):
        try:
            response = requests.post(
                API_URL,
                headers={
                    "Authorization": f"Bearer {API_KEY}",
                    "Content-Type": "application/json"
                },
                json={
                    "model": MODEL_NAME,
                    "messages": [
                        {"role": "system", "content": "Reasoning: Low"},
                        {"role": "user", "content": prompt}
                    ],
                    "temperature": temperature,
                    "chat_template_kwargs": {
                        "enable_thinking": False
                    }
                },
                timeout=60
            )

            content = response.json()["choices"][0]["message"]["content"]
            return content

        except Exception:
            time.sleep(1)

    return None


# =========================
# DUPLICATE CHECK
# =========================
def is_duplicate(text, seen_set):

    if text in seen_set:
        return True

    for s in seen_set:
        if text[:80] == s[:80]:
            return True

    return False


# =========================
# GENERATE + VALIDATE
# =========================
def generate_and_validate(task, retries):
    domain, error, variation_id = task
    difficulty = sample_difficulty()

    prompt = GENERATOR_PROMPT.format(
        domain=domain,
        error_category=error,
        difficulty=difficulty,
        variation_id=variation_id
    )

    raw = call_llm(prompt, retries=retries)
    if raw is None:
        return None

    try:
        sample = json.loads(raw)
    except:
        return None

    # VALIDATION
    val_prompt = VALIDATOR_PROMPT + "\n\nSample:\n" + json.dumps(sample, indent=2)
    val_raw = call_llm(val_prompt, retries=retries, temperature=0.0)

    if val_raw is None:
        return None

    try:
        result = json.loads(val_raw)
        if result.get("valid", False):
            return sample
    except:
        return None

    return None


# =========================
# PIPELINE
# =========================
def generate_dataset(samples_per_error, max_workers, retries, domain=None):

    tasks = build_all_tasks(domain)
    tasks = expand_tasks(tasks, samples_per_error)

    dataset = []
    seen_prompts = set()

    with ThreadPoolExecutor(max_workers=max_workers) as executor:

        futures = [
            executor.submit(generate_and_validate, t, retries)
            for t in tasks
        ]

        with tqdm(total=len(futures), desc="Generating Dataset") as pbar:
            for future in as_completed(futures):
                try:
                    result = future.result()

                    if result:
                        prompt_text = result["Erroneous Prompt"]

                        if not is_duplicate(prompt_text, seen_prompts):
                            dataset.append(result)
                            seen_prompts.add(prompt_text)

                except Exception as e:
                    print(f"⚠️ Error: {e}")

                pbar.update(1)

    return dataset


# =========================
# SAVE
# =========================
def save_dataset(data, output_file):

    df = pd.DataFrame(data)

    columns = [
        "Domain",
        "Erroneous Prompt",
        "Error Category",
        "Error Description",
        "Expected Model Behaviour",
        "Corrected Prompt",
        "Difficulty to Detect",
        "Evaluator Notes"
    ]

    df = df[columns]
    df.to_parquet(output_file, index=False)

    print(f"\n✅ Saved {len(df)} samples → {output_file}")


# =========================
# CLI
# =========================
def main():

    parser = argparse.ArgumentParser(
        description="Erroneous Prompt Dataset Generator"
    )

    parser.add_argument("--output_file", type=str, default="erroneous_prompts.parquet")
    parser.add_argument("--samples_per_error", type=int, default=80)
    parser.add_argument("--max_workers", type=int, default=100)
    parser.add_argument("--retries", type=int, default=2)
    parser.add_argument(
    "--domain",
    type=str,
    choices=["math", "code", "reasoning", "nl", "science"],
    help="Generate data for a specific domain only"
    )
    args = parser.parse_args()

    data = generate_dataset(
    samples_per_error=args.samples_per_error,
    max_workers=args.max_workers,
    retries=args.retries,
    domain=args.domain
    )

    save_dataset(data, args.output_file)


# =========================
# RUN
# =========================
if __name__ == "__main__":
    main()