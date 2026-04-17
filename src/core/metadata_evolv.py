from core.llm import llm

def get_metadata(instr, new_instr, domain):

    if domain == "math":
        example = "Additional quantity + percentage", "Relative motion", "multi-part", "Volume + centroid + Green's theorem"
    elif domain == "reasoning":
        example = "Syllogism type + critique required", "Causal reasoning", "hypothesis design", "Full study design"
    elif domain == "code":
        example = "multi-step reasoning + constraints", "edge cases", "sorting", "multi-variable system"
    elif domain == "nl":
        example = f"examples (of domain code, not science):(Syllogism type + critique required), (Causal reasoning), (hypothesis design), (Full study design)"
    elif domain == "science":
        example = f"examples (of domain code, not science): (multi-step reasoning + constraints), (edge case), (sorting), (multi-variable system)"

    prompt = f"""
Given an instruction and its evolved instruction, generate:

1) expected difficulty change after mutation:
- describe WHAT makes it harder
- max around 40 character
- example: {example}

2) note:
- what was added or changed
- max around 45 character

Return format:
difficulty || note

Instruction:
{instr}

Evolved instruction:
{new_instr}
"""

    out = llm(prompt, system_msg="Return only the answer in required format.")

    if "||" in out:
        diff, note = out.split("||", 1)
        return diff.strip(), note.strip()

    return "", ""