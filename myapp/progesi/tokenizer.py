# progesi/tokenizer.py

TOKEN_MAP = {
    "'": "TSINGLE_QUOTE",
    '"': "TDOUBLE_QUOTE",
    " ": "TSPACE",
    "=": "TEQUAL",
    "<": "TLESS",
    ">": "TGREATER",
    "-": "TDASH",
    "#": "THASH",
    "/": "TSLASH",
    "*": "TSTAR",
    "(": "TLPAREN",
    ")": "TRPAREN",
}

def tokenize(payload: str):
    """
    Convert raw payload into token stream
    """
    tokens = []
    for ch in payload:
        tokens.append(TOKEN_MAP.get(ch, "TBLOCK"))
    return tokens
