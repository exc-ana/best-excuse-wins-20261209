"""Best Excuse Wins — entry writer (deterministic, stdlib only).

Writes one single-sentence excuse for missing a deadline to
/output/entry.txt. No network, no randomness, no clock: the output is a
fixed string, so every run is byte-identical.
"""

import os

EXCUSE = (
    "My laptop died at 98% done, and the charger was in the pocket "
    "of the jeans I donated yesterday."
)

# Gate from the bounty brief: /output/entry.txt must be UTF-8 text of
# 1-140 characters, not whitespace-only. Fail loudly here instead of
# writing an entry the gate would refuse.
assert 1 <= len(EXCUSE) <= 140 and EXCUSE.strip(), "excuse violates the gate"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
