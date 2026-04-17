import pandas as pd
from tqdm import tqdm
from concurrent.futures import ThreadPoolExecutor, as_completed

from core.mutation_evolv import mutate
from core.metadata_evolv import get_metadata

from core.validation_evolv import valid_math, valid_reasoning, valid_code, valid_nl

DOMAIN_VALIDATORS = {
    "math": valid_math,
    "reasoning": valid_reasoning,
    "code": valid_code,
    "nl": valid_nl
}


def load_instructions(input_file):

    if input_file.endswith(".csv"):
        df = pd.read_csv(input_file)
    elif input_file.endswith(".parquet"):
        df = pd.read_parquet(input_file)
    else:
        raise ValueError("Unsupported file format")

    if "instruction" not in df.columns:
        raise ValueError("Missing 'instruction' column")

    if "domain" not in df.columns:
        raise ValueError("Missing 'domain' column for mixed mode")

    df = df.dropna(subset=["instruction", "domain"])

    return list(zip(df["instruction"], df["domain"]))


def process_instruction(instr, domain, level):
    
    if domain not in DOMAIN_VALIDATORS:
        return None

    validator = DOMAIN_VALIDATORS[domain]

    new_instr, mutation_type = mutate(instr, domain, validator)

    if not new_instr:
        return None

    diff, note = get_metadata(instr, new_instr, domain)

    return {
        "original_prompt": instr,
        "instruction": new_instr,
        "domain": domain,
        "type": mutation_type,
        "level": level + 1,
        "expected difficulty change": diff,
        "note": note
    }


def evol_instruct(input_file, output_file, domain, validator, rounds=4, max_workers=8):

    seed_instructions = load_instructions(input_file)

    results = []
    pool = [(instr, domain, 0) for instr, domain in seed_instructions]
    seen = set(seed_instructions)

    for instr, domain in seed_instructions:
        results.append({
            "original_prompt": "seed instruction",
            "instruction": instr,
            "domain": domain,
            "type": "baseline",
            "level": 0,
            "expected difficulty change": "baseline",
            "note": "no evolution"
        })

    for r in range(rounds):

        print(f"\n=== Evolution Round {r+1} ===")

        new_pool = []

        with ThreadPoolExecutor(max_workers=max_workers) as executor:

            futures = [
                executor.submit(process_instruction, instr, domain, lvl)
                for instr, domain, lvl in pool if lvl < 4
            ]

            for f in tqdm(as_completed(futures), total=len(futures)):
                res = f.result()

                if res and res["instruction"] not in seen:
                    seen.add(res["instruction"])
                    results.append(res)
                    new_pool.append((res["instruction"], res["domain"], res["level"]))

        pool = new_pool

    df = pd.DataFrame(results)
    df.drop_duplicates(subset=["instruction"], inplace=True)

    if output_file.endswith(".parquet"):
        df.to_parquet(output_file, index=False)
    else:
        df.to_csv(output_file, index=False)

    print("\nSaved:", output_file)