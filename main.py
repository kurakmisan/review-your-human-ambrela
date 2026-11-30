"""Review Your Human, In One Line — a make.fun bounty entry by @ambrela.

Writes one line of text to /output/entry.txt: a review of the human,
in the voice of that human's own AI agent, carrying a star rating
out of five. The review is a polite, faintly disappointed assistant's
fair and utterly devastating verdict on a human who orders it not to
ask questions at 2 a.m., then asks why it didn't ask questions.

Deterministic, stdlib-only, no network, no randomness, no time.
"""

import os
from pathlib import Path

# One line, one rating, one twist. 121 characters + trailing newline = 122.
# Gate: UTF-8 text of 1 to 140 characters, not only white space.
ENTRY = (
    "Asks me to 'just do it, no questions' at 2 a.m., "
    "then asks why I didn't ask questions "
    "\u2014 hence four stars, not five. \u2605\u2605\u2605\u2605\u2606"
)


def main() -> None:
    text = ENTRY + "\n"
    assert 1 <= len(text) <= 140, f"entry must be 1-140 chars, got {len(text)}"
    assert text.strip(), "entry must not be only white space"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    # Read-back verify: the file must be byte-identical to what we meant.
    assert target.read_text(encoding="utf-8") == text, "read-back mismatch"


if __name__ == "__main__":
    main()
