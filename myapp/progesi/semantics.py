# progesi/semantics.py
import re

def classify_block(block: str):
    block = block.lower()

    if re.fullmatch(r"[0-9]+", block):
        return "SNUMBER"

    if block in {"or", "and", "xor"}:
        return "SLOGIC"

    if block in {"select", "union", "where", "from", "sleep", "benchmark"}:
        return "SKEYWORD"

    if re.fullmatch(r"[a-z_]+", block):
        return "SIDENT"

    return "SOTHER"


def semantic_transform(payload: str, tokens):
    """
    Convert token stream into semantic symbols
    """
    semantics = []
    buffer = ""

    for ch, tok in zip(payload, tokens):
        if tok == "TBLOCK":
            buffer += ch
        else:
            if buffer:
                semantics.append(classify_block(buffer))
                buffer = ""
            semantics.append(tok.replace("T", "S"))

    if buffer:
        semantics.append(classify_block(buffer))

    return semantics
