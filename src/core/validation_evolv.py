def valid_math(instr):

    if not instr:
        return False

    words = len(instr.split())

    if words < 5 or words > 120:
        return False

    text = instr.lower()

    if not any(k in text for k in [
        "solve", "equation", "integral", "derivative",
        "matrix", "probability", "number", "theorem",
        "function", "limit"
    ]):
        return False

    return True


def valid_reasoning(instr):

    if not instr:
        return False

    words = len(instr.split())

    if words < 6 or words > 150:
        return False

    text = instr.lower()

    if not any(k in text for k in [
        "logic", "reason", "puzzle", "pattern", "sequence",
        "deduce", "infer", "analyze", "conclude", "determine"
    ]):
        return False

    return True


def valid_code(instr):

    if not instr:
        return False

    words = len(instr.split())

    if words < 8 or words > 150:
        return False

    text = instr.lower()

    if not any(k in text for k in ["function", "code", "algorithm", "program"]):
        return False

    return True

def valid_science(instr):

    if not instr:
        return False

    words = len(instr.split())

    if words < 5 or words > 150:
        return False

    text = instr.lower()

    if not any(k in text for k in [
        "force", "energy", "reaction", "cell", "atom",
        "velocity", "mass", "temperature", "pressure",
        "experiment", "theory", "law", "process"
    ]):
        return False

    return True


def valid_nl(instr):

    if not instr:
        return False

    words = len(instr.split())

    if words < 5 or words > 200:
        return False

    text = instr.lower()

    if not any(k in text for k in [
        "write", "summarize", "explain", "describe",
        "essay", "story", "paragraph", "article",
        "rewrite", "analyze"
    ]):
        return False

    return True