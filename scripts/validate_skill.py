#!/usr/bin/env python3
from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "generated-icon-vector-forensics"


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def require(path: Path) -> None:
    if not path.exists():
        fail(f"missing required path: {path.relative_to(ROOT)}")


def parse_frontmatter(text: str) -> dict[str, str]:
    if not text.startswith("---\n"):
        fail("SKILL.md must start with YAML frontmatter")
    end = text.find("\n---\n", 4)
    if end == -1:
        fail("SKILL.md frontmatter is not closed")

    fields: dict[str, str] = {}
    for raw_line in text[4:end].splitlines():
        line = raw_line.strip()
        if not line:
            continue
        match = re.match(r"^([a-zA-Z0-9_-]+):\s*(.*)$", line)
        if not match:
            fail(f"unsupported frontmatter line: {raw_line}")
        key, value = match.groups()
        fields[key] = value.strip().strip('"')
    return fields


def main() -> None:
    require(SKILL / "SKILL.md")
    require(SKILL / "agents" / "openai.yaml")
    require(SKILL / "references" / "orchestration.md")
    require(SKILL / "references" / "svg-repair-patterns.md")
    require(SKILL / "references" / "visual-qa.md")

    text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    fields = parse_frontmatter(text)

    if set(fields) != {"name", "description"}:
        fail("SKILL.md frontmatter must contain only name and description")
    if fields["name"] != "generated-icon-vector-forensics":
        fail("unexpected skill name")
    if len(fields["description"]) < 80:
        fail("description is too short to trigger reliably")

    todo_marker = "TO" + "DO"
    marker_words = (todo_marker, "[" + todo_marker + "]", "place" + "holder")
    unresolved = []
    for path in SKILL.rglob("*"):
        if path.is_file() and path.suffix in {".md", ".yaml", ".yml"}:
            body = path.read_text(encoding="utf-8")
            lower_body = body.lower()
            if any(marker in body or marker in lower_body for marker in marker_words):
                unresolved.append(path.relative_to(ROOT))
    if unresolved:
        fail("unresolved draft marker text in: " + ", ".join(map(str, unresolved)))

    for ref in ("visual-qa.md", "orchestration.md", "svg-repair-patterns.md"):
        if f"references/{ref}" not in text:
            fail(f"SKILL.md does not point to references/{ref}")

    print("Skill package is valid.")


if __name__ == "__main__":
    main()
