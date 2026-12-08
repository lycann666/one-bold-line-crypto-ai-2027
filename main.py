"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold prediction for crypto and AI in 2027 to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
Deterministic: stdlib only, no network, no clock, no randomness.
"""

import os
from pathlib import Path

LINE = (
    "In 2027 the SEC will approve the first AI-managed crypto ETF, "
    "and its prospectus will name a prompt \u2014 not a person \u2014 "
    "as portfolio manager."
)


def main() -> None:
    # Self-check the gate the grader enforces: 1-200 chars, not only whitespace.
    if not (1 <= len(LINE) <= 200 and LINE.strip()):
        raise ValueError("entry line fails the 1-200 character gate")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
