#!/usr/bin/env python3
"""Proves that a world that played the earlier book keeps its progress with the new one.

    python3 check_progress.py [OLD_QUESTS_DIR]     (default: the book of the last release, in base/, read only)"""
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from snbt import parse
import pack

OLD = Path(sys.argv[1]) if len(sys.argv) > 1 else pack.SOURCE / "config/ftbquests/quests"
NEW = pack.ROOT / "pack/overrides/config/ftbquests/quests"


def book(root):
    quests, chapters = {}, {}
    for f in sorted((root / "chapters").glob("*.snbt")):
        c = parse(f.read_text(encoding="utf-8"))
        chapters[f.stem] = c["id"]
        for q in c["quests"]:
            quests[q["id"]] = q
    tables = {}
    for f in sorted((root / "reward_tables").glob("*.snbt")):
        t = parse(f.read_text(encoding="utf-8"))
        tables[t["id"]] = t
    return quests, chapters, tables


# items Almost Unified hides in favour of another mod's (1.0.12): a task that asked for the hidden one now asks for the one
# players get. Progress is stored per task id, so a finished task stays finished and a partial count carries over.
UNIFIED = {"createnuclear:steel_ingot": "tfmg:steel_ingot", "oritech:steel_ingot": "tfmg:steel_ingot",
           "oritech:nickel_ingot": "tfmg:nickel_ingot"}


def target(t):
    """What a task asks for; item components added by FTB Quests when it re-saves are ignored."""
    if t["type"] == "item":
        i = t["item"]
        i = i["id"] if isinstance(i, dict) else i
        return ("item", UNIFIED.get(i, i), t.get("count", 1))
    return (t["type"], t.get("dimension") or t.get("structure") or t.get("advancement"))


old_q, old_c, old_t = book(OLD)
new_q, new_c, new_t = book(NEW)
problems = []
for name, cid in old_c.items():
    if new_c.get(name) != cid:
        problems.append(f"chapter {name} changed id")
for qid, q in old_q.items():
    n = new_q.get(qid)
    if not n:
        problems.append(f"quest {qid} is gone")
        continue
    if [(t["id"], target(t)) for t in q.get("tasks", [])] != [(t["id"], target(t)) for t in n.get("tasks", [])]:
        problems.append(f"quest {qid}: tasks changed")
    if sorted((r["id"], r["type"]) for r in q.get("rewards", [])) != sorted((r["id"], r["type"]) for r in n.get("rewards", [])):
        problems.append(f"quest {qid}: rewards changed")
    for key in ("dependencies", "dependency_requirement", "min_required_dependencies", "optional"):
        a, b = q.get(key), n.get(key)
        if isinstance(a, list):
            a, b = sorted(a), sorted(b or [])
        if a != b:
            problems.append(f"quest {qid}: {key} changed {a} -> {b}")
if set(old_t) - set(new_t):
    problems.append(f"reward tables gone: {set(old_t) - set(new_t)}")

added = set(new_q) - set(old_q)
waiting_on_old = sum(1 for i in added if set(new_q[i].get("dependencies", [])) & set(old_q))
print(f"old book: {len(old_q)} quests | new book: {len(new_q)} quests | new quests: {len(added)}, "
      f"{waiting_on_old} of them fed by old quests")
print("tasks checked:", sum(len(q.get('tasks', [])) for q in old_q.values()),
      "| rewards checked:", sum(len(q.get('rewards', [])) for q in old_q.values()))
if problems:
    print("\n".join(problems))
    sys.exit(1)
print("OK: every old quest keeps its id, tasks, rewards and requirements")
