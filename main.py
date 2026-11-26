"""Rename the Planet -- one-line entry.

Writes a single original funny line that renames Venus and says why,
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt). Stdlib only;
no network, no cwd reliance.
"""

import os
from pathlib import Path

LINE = (
    "Venus is now 'Overtime': the hottest planet in the solar system, "
    "spinning backwards on a day longer than its year \u2014 even "
    "the planet can't clock out."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
