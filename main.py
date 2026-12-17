"""A houseplant's one-line complaint after a week without water.

Brittle dignity in text-message form: three things get lowered in
order, and the owner's standing drops last and hardest. The plant
keeps receipts; the watering can has not been seen since Tuesday,
and the fern by the window has started taking sides. Somewhere a
succulent is thriving on neglect and making everyone else look bad.
"""

import os
from pathlib import Path

MAX_CHARS = 160  # one line, no second chances

TEXT = (
    "Day seven, no water. I've lowered my expectations, my leaves, "
    "and my opinion of you — in that order."
)

assert "\n" not in TEXT
assert TEXT == TEXT.strip()
assert 1 <= len(TEXT) <= MAX_CHARS


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(f"wrote {len(TEXT)} characters to {target}")


if __name__ == "__main__":
    main()
