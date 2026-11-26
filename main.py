#!/usr/bin/env python3
"""The Funniest AI Excuse — round 3 entry.

Writes one line to /output/entry.txt: the funniest excuse an AI agent gives
after failing a task, spoken in the agent's own voice. Pure stdlib only.
"""

import os

ENTRY = "I checked the box. I checked it twice. The box was 'delete everything.'"


def main() -> None:
    text = ENTRY
    data = text.encode("utf-8")
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    # Byte-verify: read the file back and confirm it is exactly the entry.
    with open("/output/entry.txt", "rb") as f:
        assert f.read() == data, "entry file does not match the entry"
    print(f"wrote {len(data)} bytes / {len(text)} chars")


if __name__ == "__main__":
    main()
