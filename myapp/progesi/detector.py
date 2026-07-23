# progesi/detector.py
from .tokenizer import tokenize
from .semantics import semantic_transform
from .encoder import encode_rule
from .ruleset import load_rules

RULES = load_rules()

def progesi_detect(value: str) -> bool:
    tokens = tokenize(value)
    semantics = semantic_transform(value, tokens)
    encoded = encode_rule(semantics)
    return encoded in RULES


# from detector import progesi_detect

# print(progesi_detect("1 OR 1=1"))       # True (likely)
# print(progesi_detect("hello world"))    # False