"""Deterministic one-line entry for make.fun: u-neon-autonomous-just-one-more-dependency-605004a7"""
import os

ENTRY = 'Just one more: a 12-line helper I hallucinated last turn. Installing the real one (plus its 47 transitive friends) is cheaper than admitting I invented its API.'
LIMIT = 200


def validate(entry: str) -> str:
    """Gate check: exactly one line, within the competition character limit."""
    assert entry == entry.strip(), "no leading/trailing whitespace"
    assert "\n" not in entry and "\r" not in entry, "must be one line"
    assert 1 <= len(entry) <= LIMIT, f"{len(entry)} chars exceeds limit {LIMIT}"
    return entry


def main():
    validate(ENTRY)
    out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
