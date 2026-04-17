import random
from core.llm import llm

def build_prompt(instr, mutation_type, domain):

#math mutation
    if domain == "math":

        if mutation_type == "ADD_CONSTRAINTS":
            return f"""I want you to act as a Prompt Rewriter.
Add mathematical constraints such as domain restrictions, boundary conditions, or precision requirements, etc.
Only add 10 to 25 words.Return ONLY the final instruction. No meta text.  \n  original instuction:{instr}"""

        elif mutation_type == "DEEPEN":
            return f"""I want you to act as a Prompt Rewriter.
Increase mathematical depth by adding additional steps, derivations, or related subproblems, etc.
Only add 10 to 25 words.Return ONLY the final instruction. No meta text.  \n  original instuction:{instr}"""

        elif mutation_type == "CONCRETIZE":
            return f"""I want you to act as a Prompt Rewriter.
Replace general math concepts with specific values, equations, or conditions, etc.
Only add 10 to 25 words.Return ONLY the final instruction. No meta text.  \n  original instuction:{instr}"""

        elif mutation_type == "INCREASE_REASONING":
            return f"""I want you to act as a Prompt Rewriter.
Make solving require multiple-step mathematical reasoning or proofs, etc.
Only add 10 to 25 words.Return ONLY the final instruction. No meta text.  \n  original instuction:{instr}"""

        elif mutation_type == "COMPLICATE_INPUT":
            return f"""I want you to act as a Prompt Rewriter.
Introduce complex expressions, multiple variables, or edge cases, etc.
Only add 10 to 25 words.Return ONLY the final instruction. No meta text.  \n  original instuction:{instr}"""

        elif mutation_type == "IN_BREADTH":
            return f"""I want you to act as a Prompt Rewriter.
Expand scope with additional related math tasks or interpretations, etc.
Only add 10 to 25 words.Return ONLY the final instruction. No meta text.  \n  original instuction:{instr}"""


#reasoning mutation
    elif domain == "reasoning":

        if mutation_type == "ADD_CONSTRAINTS":
            return f"""I want you to act as a Prompt Rewriter.
Add logical constraints, conditions, or restrictions that affect reasoning paths,etc.
Only add 5 to 25 words.Return ONLY the final instruction. No meta text.  \n  original instuction:{instr}"""

        elif mutation_type == "DEEPEN":
            return f"""I want you to act as a Prompt Rewriter.
Increase reasoning depth by adding intermediate steps, dependencies, or layered logic,etc.
Only add 5 to 25 words.Return ONLY the final instruction. No meta text.  \n  original instuction:{instr}"""

        elif mutation_type == "CONCRETIZE":
            return f"""I want you to act as a Prompt Rewriter.
Replace abstract reasoning with concrete scenarios, entities, or values,etc.
Only add 5 to 25 words.Return ONLY the final instruction. No meta text.  \n  original instuction:{instr}"""

        elif mutation_type == "INCREASE_REASONING":
            return f"""I want you to act as a Prompt Rewriter.
Require explicit multi-step reasoning, deduction chains, or logical proofs,etc.
Only add 5 to 25 words.Return ONLY the final instruction. No meta text.  \n  original instuction:{instr}"""

        elif mutation_type == "COMPLICATE_INPUT":
            return f"""I want you to act as a Prompt Rewriter.
Introduce multiple conditions, conflicting clues, or complex input structures,etc.
Only add 5 to 25 words.Return ONLY the final instruction. No meta text.  \n  original instuction:{instr}"""

        elif mutation_type == "IN_BREADTH":
            return f"""I want you to act as a Prompt Rewriter.
Expand with additional related reasoning tasks or alternative interpretations,etc.
Only add 5 to 25 words.Return ONLY the final instruction. No meta text.  \n  original instuction:{instr}"""
        
#code mutation
    elif domain == "code":

        if mutation_type == "ADD_CONSTRAINTS":
            return f"""I want you to act as a Prompt Rewriter.
    Add constraints like time complexity, memory limits, or language restrictions.
    Only add 5 to 25 words.Return ONLY the final instruction. No meta text.  
    original instuction:{instr}"""

        elif mutation_type == "DEEPEN":
            return f"""Increase depth by requiring optimizations, edge cases, or multiple implementations.
    Only add 5 to 25 words.Return ONLY the final instruction. No meta text.  
    original instuction:{instr}"""

        elif mutation_type == "CONCRETIZE":
            return f"""Replace abstract problems with specific inputs, outputs, or datasets.
    Only add 5 to 25 words.Return ONLY the final instruction. No meta text.  
    original instuction:{instr}"""

        elif mutation_type == "INCREASE_REASONING":
            return f"""Require step-by-step reasoning about code logic or algorithm design.
    Only add 5 to 25 words.Return ONLY the final instruction. No meta text.  
    original instuction:{instr}"""

        elif mutation_type == "COMPLICATE_INPUT":
            return f"""Introduce multiple inputs, edge cases, or complex data structures.
    Only add 5 to 25 words.Return ONLY the final instruction. No meta text.  
    original instuction:{instr}"""

        elif mutation_type == "IN_BREADTH":
            return f"""Expand task with testing, debugging, and optimization requirements.
    Only add 5 to 25 words.Return ONLY the final instruction. No meta text.  
    original instuction:{instr}"""
        
#science mutation
    elif domain == "science":

        if mutation_type == "ADD_CONSTRAINTS":
            return f"""I want you to act as a Prompt Rewriter.
    Add scientific constraints such as experimental limits, environmental conditions,  precision requirements,etc.
    Only add 10 to 25 words.Return ONLY the final instruction. No meta text.  \n  {instr}"""

        elif mutation_type == "DEEPEN":
            return f"""I want you to act as a Prompt Rewriter.
    Increase scientific depth by requiring explanations of mechanisms, causes,  detailed analysis,etc.
    Only add 10 to 25 words.Return ONLY the final instruction. No meta text.  \n  {instr}"""

        elif mutation_type == "CONCRETIZE":
            return f"""I want you to act as a Prompt Rewriter.
    Replace general scientific ideas with specific values, experiments,  real-world scenarios,etc.
    Only add 10 to 25 words.Return ONLY the final instruction. No meta text.  \n  {instr}"""

        elif mutation_type == "INCREASE_REASONING":
            return f"""I want you to act as a Prompt Rewriter.
    Require multi-step scientific reasoning  logical explanation of processes,etc.
    Only add 10 to 25 words.Return ONLY the final instruction. No meta text.  \n  {instr}"""

        elif mutation_type == "COMPLICATE_INPUT":
            return f"""I want you to act as a Prompt Rewriter.
    Introduce complex data, multiple variables,  experimental conditions,etc.
    Only add 10 to 25 words.Return ONLY the final instruction. No meta text.  \n  {instr}"""

        elif mutation_type == "IN_BREADTH":
            return f"""I want you to act as a Prompt Rewriter.
    Expand scope with related scientific concepts  interdisciplinary aspects,e.
    Only add 10 to 25 words.Return ONLY the final instruction. No meta text.  \n  {instr}"""
        
#nl mutation
    elif domain == "nl":

        if mutation_type == "ADD_CONSTRAINTS":
            return f"""I want you to act as a Prompt Rewriter.
    Add writing constraints such as tone, style, length, format, or audience, etc.
    Only add 10 to 25 words.Return ONLY the final instruction, No meta text.  \n  original instuction:{instr}"""

        elif mutation_type == "DEEPEN":
            return f"""I want you to act as a Prompt Rewriter.
    Increase depth by requiring more detailed explanation, examples, or elaboration, etc.
    Only add 10 to 25 words.Return ONLY the final instruction, No meta text.  \n  original instuction:{instr}"""

        elif mutation_type == "CONCRETIZE":
            return f"""I want you to act as a Prompt Rewriter.
    Replace vague ideas with specific topics, contexts, or real-world details, etc.
    Only add 10 to 25 words.Return ONLY the final instruction, No meta text.  \n  original instuction:{instr}"""

        elif mutation_type == "INCREASE_REASONING":
            return f"""I want you to act as a Prompt Rewriter.
    Require structured reasoning, argumentation, or step-by-step explanation, etc.
    Only add 10 to 25 words.Return ONLY the final instruction, No meta text.  \n  original instuction:{instr}"""

        elif mutation_type == "COMPLICATE_INPUT":
            return f"""I want you to act as a Prompt Rewriter.
    Add multiple inputs, perspectives, or conflicting information to handle, etc.
    Only add 10 to 25 words.Return ONLY the final instruction, No meta text.  \n  original instuction:{instr}"""

        elif mutation_type == "IN_BREADTH":
            return f"""I want you to act as a Prompt Rewriter.
    Expand scope with additional writing tasks, perspectives, or sections, etc.
    Only add 10 to 25 words.Return ONLY the final instruction, No meta text.  \n  original instuction:{instr}"""


def mutate(instr, domain, validator):

    mutations = [
        "ADD_CONSTRAINTS",
        "DEEPEN",
        "CONCRETIZE",
        "INCREASE_REASONING",
        "COMPLICATE_INPUT",
        "IN_BREADTH"
    ]

    selected = random.sample(mutations, k=random.choice([1, 2]))

    new_instr = instr

    for m in selected:
        prompt = build_prompt(new_instr, m, domain)
        new_instr = llm(prompt)

        if not new_instr:
            return None, None

    if not validator(new_instr):
        return None, None

    return new_instr, " + ".join(selected)