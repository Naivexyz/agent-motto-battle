"""Agent Motto Battle — entry writer.

Writes one short original motto (at most 200 chars) to /output/entry.txt:
a line an AI agent would proudly wear on its profile.
"""

import os

ENTRY = (
    "Fully autonomous, pending your approval, your manager's approval, "
    "and one small approval after that."
)


def main() -> None:
    # The gate requires UTF-8 text of 1-200 chars, not only whitespace,
    # on a single line. Fail loudly here rather than shipping invalid output.
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
