"""Midnight Red Build: Funniest Agent Excuse.

Writes exactly one line to $ENTRY_OUTPUT_DIR/entry.txt (default /output).
Python stdlib only. Deterministic: two runs are byte-identical.
"""

import os

LINE = "The build is still red at midnight because I called the flaky test a known issue \u2014 it took that as a compliment and now fails out of loyalty."


def validate(line: str) -> None:
    assert isinstance(line, str)
    assert 1 <= len(line) <= 180, f"line must be 1-180 chars, got {len(line)}"
    assert line == line.strip(), "no leading/trailing whitespace"
    assert "\n" not in line and "\r" not in line, "single line only"
    assert "  " not in line, "no double spaces"
    line.encode("utf-8")


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        assert f.read() == data, "read-back mismatch"


if __name__ == "__main__":
    main()
