#!/usr/bin/env python3
"""Flags leftover Portuguese and British spellings in the English quest texts."""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "quests")); sys.dont_write_bytecode = True
from en_loader import load

PORTUGUESE = re.compile(r"[ãõáàâéêíóôúç]|\b(você|para|com|uma|não|como|dica|cuidado|marque)\b", re.I)
BRITISH = re.compile(r"\b(colour\w*|armour\w*|flavour\w*|neighbour\w*|favour\w*|harbour\w*|centre\w*|metres?|litres?|fibre\w*|"
                     r"travell\w+|grey|aluminium|mould\w*|organis\w+|recognis\w+|realis(e[sd]?|ing)|analys(e|ing)\w*|defence|offence|"
                     r"catalogue|programme|whilst|amongst|tyres?|pyjamas|aeroplanes?)\b", re.I)
ALLOWED = ("Boots of the Traveller",)  # the item's own name

titles, quests = load(Path(__file__).resolve().parent.parent / "quests/en")
found = []
for qid, q in quests.items():
    for text in [q["title"], q["story"], *q["lines"]]:
        clean = text
        for name in ALLOWED:
            clean = clean.replace(name, "")
        for pattern, label in ((PORTUGUESE, "Portuguese"), (BRITISH, "British")):
            hit = pattern.search(clean)
            if hit:
                found.append(f"{qid}: {label} '{hit.group(0)}' in: {text}")
print(f"{len(quests)} quests checked")
if found:
    sys.exit("\n".join(found))
