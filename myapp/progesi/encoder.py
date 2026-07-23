# progesi/encoder.py

SEMANTIC_IDS = {}

def encode_rule(semantics):
    """
    Encode semantic sequence into numeric rule string
    """
    encoded = []
    for s in semantics:
        if s not in SEMANTIC_IDS:
            SEMANTIC_IDS[s] = len(SEMANTIC_IDS) + 1
        encoded.append(f"{SEMANTIC_IDS[s]:04d}")
    return "-".join(encoded)
