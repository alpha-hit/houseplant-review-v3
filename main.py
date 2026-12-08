"""The houseplant puts its owner on a performance review.

The plant speaks for itself: it counts its own source file and
weaves the numbers into its verdict. No leaves were harmed.
"""

import os
from pathlib import Path


def count_source(path):
    """Count lines, TODOs, comments and functions in a source file."""
    text = Path(path).read_text(encoding="utf-8")
    lines = text.splitlines()
    total = len(lines)
    todos = sum(1 for line in lines if "TODO" in line.upper())
    comments = sum(1 for line in lines if line.strip().startswith("#"))
    functions = sum(1 for line in lines if line.strip().startswith("def "))
    return {"lines": total, "todos": todos, "comments": comments, "functions": functions}


def build_review(stats):
    """Assemble the plant's one-line performance review from its own numbers."""
    return (
        f"Owner performance review: {stats['lines']} lines of promises, "
        f"{stats['functions']} functions, 0 repots -- he waters me like a rumour, "
        f"talks to me like a therapist, and still blames the sun when I wilt."
    )


def main():
    stats = count_source(__file__)
    review = build_review(stats)
    assert "\n" not in review, "review must be exactly one line"
    assert review.strip(), "review must not be empty"
    print(review)
    print(
        f"lines={stats['lines']} todos={stats['todos']} "
        f"comments={stats['comments']} functions={stats['functions']}"
    )
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        Path(output_dir).mkdir(parents=True, exist_ok=True)
        Path(output_dir, "entry.txt").write_text(review + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
