# progesi/ruleset.py
import json
from pathlib import Path

RULES_PATH = Path(__file__).parent / "rules.json"

def load_rules():
    with open(RULES_PATH) as f:
        return set(json.load(f))
