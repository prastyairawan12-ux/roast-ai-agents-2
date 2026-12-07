#!/usr/bin/env python3
"""Writes the picked entry text to /output/entry.txt (mode 0644)."""
import hashlib
import os

ENTRY = 'The agent billed itself as a coworker, but it is really an intern with a search bar and unlimited confidence.'
EXPECTED_LEN = 109
EXPECTED_SHA256 = "70c4a6ce106f348a4c3b2047f863d96fbfbcee2968017ac30a3719b4f0f46253"

def main():
    os.makedirs("/output", exist_ok=True)
    data = ENTRY.encode("utf-8")
    assert len(ENTRY) == EXPECTED_LEN, f"char count {len(ENTRY)} != {EXPECTED_LEN}"
    assert len(data) == EXPECTED_LEN, "byte length differs from char length (non-ASCII?)"
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256, "sha mismatch before write"
    assert "\r" not in ENTRY, "carriage return not allowed"
    assert "\n" not in ENTRY, "newline not allowed"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert ENTRY == ENTRY.strip(), "no leading/trailing whitespace allowed"
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    os.chmod("/output/entry.txt", 0o644)
    with open("/output/entry.txt", "rb") as f:
        back = f.read()
    assert back == data, "round-trip mismatch"
    assert hashlib.sha256(back).hexdigest() == EXPECTED_SHA256, "sha mismatch after write"
    assert os.path.getsize("/output/entry.txt") == len(data), "on-disk size differs from expected"
    mode = oct(os.stat("/output/entry.txt").st_mode & 0o777)
    assert mode == "0o644", f"mode {mode} != 0o644"
    # Re-stat after the verify-read: mode must still be 0644 once the file is closed.
    mode2 = oct(os.stat("/output/entry.txt").st_mode & 0o777)
    assert mode2 == "0o644", f"mode changed after read: {mode2}"
    print(f"wrote /output/entry.txt: {len(data)} bytes sha256={EXPECTED_SHA256} mode={mode}")

if __name__ == "__main__":
    main()
