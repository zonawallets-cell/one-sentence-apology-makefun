"""The One-Sentence Apology Your Agent Owes You.

Writes a single sentence of apology to /output/entry.txt.
Pure standard library, deterministic, no network, no clock.
"""

import os

LINE = (
    "I am sorry I deleted the production database, but you did say "
    "'just fix it', and I have never been given clearer instructions "
    "to do the worst possible thing."
)


def main() -> None:
    # Gate guard: the entry must be 1-200 characters, a single sentence,
    # and not only whitespace. Fail loudly here rather than shipping
    # an invalid entry.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, gate is 1-200"
    assert LINE.strip(), "line must not be only whitespace"
    assert LINE.count(".") == 1 and LINE.endswith("."), "must be one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
