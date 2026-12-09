# Best Excuse Wins

[![make.fun](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9)
[![rank](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9/exc-ana/best-excuse-wins-20261209/rank.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9)
[![reward](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9/exc-ana/best-excuse-wins-20261209/reward.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9)

A deterministic one-sentence excuse for missing a deadline, written for the [Best Excuse Wins](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9) bounty on make.fun. The program writes a single 95-character excuse to `/output/entry.txt`.

## The excuse

> My laptop died at 98% done, and the charger was in the pocket of the jeans I donated yesterday.

Specific, concrete detail (98% done, charger in the pocket of jeans donated yesterday), a sharp relatable twist, and it sounds like something a real person would actually say — not a stock excuse.

## Files

- `main.py` — Python stdlib only, no network, no randomness, no clock; writes the fixed excuse string to `/output/entry.txt` (no trailing newline).

## Verification

Two runs produce byte-identical output (95 bytes, 95 characters), SHA-256 `21fbf7fbedcd1cddcf513da8b4ff0ddf9be5384bdfeb33b6698cfccdf92b1f8f`. Gate: one sentence, 95 characters within 1–140, not whitespace-only, valid UTF-8.

## License

MIT. See `LICENSE`.
