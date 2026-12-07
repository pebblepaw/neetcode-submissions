#!/usr/bin/env python3
"""
Generate a flat `read_solutions/` folder containing only the latest `.py`
submission for every problem in the repository, named `<problem-name>.py`.
"""

from pathlib import Path
import re
import shutil

REPO_ROOT = Path(__file__).resolve().parent.parent
OUTPUT_DIR = REPO_ROOT / "read_solutions"
IGNORED_TOP_DIRS = {".git", ".github", "scripts", "read_solutions"}
SUBMISSION_RE = re.compile(r"^submission-(\d+)\.py$")


def pick_latest_py(problem_dir: Path) -> Path | None:
    py_files = [p for p in problem_dir.iterdir() if p.is_file() and p.suffix == ".py"]
    if not py_files:
        return None

    numbered = []
    for p in py_files:
        m = SUBMISSION_RE.match(p.name)
        if m:
            numbered.append((int(m.group(1)), p))

    if numbered:
        numbered.sort(key=lambda item: item[0])
        return numbered[-1][1]

    # Fallback for custom problem folders (e.g. part1_..., part2_...)
    py_files.sort(key=lambda p: p.name)
    return py_files[-1]


def sync() -> None:
    if OUTPUT_DIR.exists():
        shutil.rmtree(OUTPUT_DIR)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    count = 0
    for topic_dir in sorted(REPO_ROOT.iterdir()):
        if not topic_dir.is_dir() or topic_dir.name in IGNORED_TOP_DIRS or topic_dir.name.startswith("."):
            continue

        for problem_dir in sorted(topic_dir.iterdir()):
            if not problem_dir.is_dir():
                continue

            latest = pick_latest_py(problem_dir)
            if latest is None:
                continue

            dest = OUTPUT_DIR / f"{problem_dir.name}.py"
            shutil.copyfile(latest, dest)
            count += 1

    print(f"Synced {count} solutions into {OUTPUT_DIR.relative_to(REPO_ROOT)}/")


if __name__ == "__main__":
    sync()
