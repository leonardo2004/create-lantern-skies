"""Reads the English quest texts: '## Chapter | Title', '@qid | Title', 'S story', '- line'."""
from pathlib import Path


def load(folder):
    chapters, quests, chapter, quest = {}, {}, None, None
    for path in sorted(Path(folder).glob("*.txt")):
        for number, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if not raw.strip():
                continue
            where = f"{path.name}:{number}"
            if raw.startswith("## "):
                chapter, title = (x.strip() for x in raw[3:].split("|", 1))
                chapters[chapter] = title
                quest = None
            elif raw.startswith("@"):
                qid, title = (x.strip() for x in raw[1:].split("|", 1))
                if qid in quests:
                    raise ValueError(f"{where}: duplicate quest {qid}")
                quest = quests[qid] = {"chapter": chapter, "title": title, "story": "", "lines": []}
            elif raw.startswith("S ") and quest is not None:
                quest["story"] = raw[2:].strip()
            elif raw.startswith("- ") and quest is not None:
                quest["lines"].append(raw[2:].strip())
            else:
                raise ValueError(f"{where}: unexpected line {raw!r}")
    return chapters, quests
