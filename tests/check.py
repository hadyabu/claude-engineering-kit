"""Offline structure checks for this repository. No project code is executed."""
from pathlib import Path
import re
import sys

root = Path(__file__).resolve().parents[1]
lessons = root / "lessons"
skill = root / ".claude/skills/engineering-review/SKILL.md"


def require(condition, message):
    if not condition:
        sys.exit(message)


def read(path):
    require(path.resolve().is_relative_to(root), f"Outside repository: {path}")
    return path.read_text(encoding="utf-8")


workflow = read(root / "CLAUDE.md")
require("lessons/" in workflow and "recurs" in workflow, "Missing recursive discovery")
require("Use when:" in workflow and "Read each trusted lesson in full" not in workflow,
        "Expected selective lesson discovery")
files = sorted(lessons.rglob("*.md"))
require(files, "No lessons found")
for path in files:
    require(path.resolve().is_relative_to(lessons), f"Outside lessons: {path}")
    header = read(path).splitlines()[:3]
    require(len(header) == 3 and header[0].startswith("# ")
            and re.fullmatch(r"Use when: \S.*", header[2]), f"Missing title or trigger: {path}")
    require(path.name not in workflow, f"Hardcoded lesson: {path.name}")

parts = read(skill).split("---\n", 2)
require(len(parts) == 3 and not parts[0], "Missing skill frontmatter")
for field in ("name: engineering-review", "disable-model-invocation: true"):
    require(field in parts[1].splitlines(), f"Missing {field}")
require(re.search(r"^description: \S", parts[1], re.M), "Missing description")
require("$ARGUMENTS" in parts[2], "Missing review input")

for path in [root / "README.md", root / "CONTRIBUTING.md", root / "CLAUDE.md",
             skill, *files, *(root / "docs").rglob("*.md")]:
    for target in re.findall(r"\]\(([^)]+)\)", read(path)):
        if target.startswith(("https://", "#")):
            continue
        dest = (path.parent / target.split("#")[0]).resolve()
        require(dest.is_relative_to(root) and dest.exists(), f"Bad link in {path}: {target}")

print(f"PASS: {len(files)} lessons, workflow, review skill and local Markdown links")
