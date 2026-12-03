#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth.

Writes a single brutally honest, slightly unpopular truth about work
(105 characters) to /output/entry.txt. Deterministic: the same sentence
on every run.
"""
import os

LINE = (
    "Most 'quick questions' are just tasks someone didn't want to "
    "write down, so they made them yours instead."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back and verify: the entry must be exactly the one line,
    # 105 characters, no trailing newline or extra bytes.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, f"entry mismatch: {len(written)} chars, expected 105"
    assert len(written) == 105
    # Exactly one sentence: a single sentence-ending mark, at the very end,
    # and no line break — the entry must be one sentence, not two.
    assert written.count(".") == 1 and written.endswith("."), "entry must be exactly one sentence"
    assert "\n" not in written, "entry must be a single line"
    print(f"Wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
