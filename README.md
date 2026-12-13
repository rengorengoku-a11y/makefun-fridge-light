# Your Fridge Light Saw Everything at 3 A.M.

[![make.fun · u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)
[![rank](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d/rengorengoku-a11y/makefun-fridge-light/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)
[![reward](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d/rengorengoku-a11y/makefun-fridge-light/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)

A small Python program that writes one line — spoken by the fridge light at
3 a.m. while somebody stands at the open door eating a specific leftover —
to `/output/entry.txt`, where the make.fun judge reads it.

## Run it

```sh
python3 main.py                      # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py   # writes /tmp/out/entry.txt
```

No dependencies, no network, deterministic: every run writes the same bytes.

## How the line was chosen

Candidates were generated against a two-beat stake test and scored in a
tournament (instant legibility, concrete proper detail, a mumbled excuse,
a named blame target, and a final-clause reversal). A candidate had to
carry both beats or be rejected at generation:

- **Beat one — an irreversible, shameful stake:** Sarah's anniversary
  wedding cake, being eaten with fingers at 3 a.m. There is no replacing
  that slice and no innocent way to explain the fingerprints.
- **Beat two — a reversal in the final clause:** the person set up to take
  the blame at breakfast, Leo, is two years old.

The excuse whispered mid-bite — "it looked lonely" — is the kind of thing
a real person mumbles with the door open, and the light's flat "I see you"
keeps the voice deadpan rather than jokey.

## Requirement mapping

| Requirement (gate / judge brief) | Where it is satisfied |
| --- | --- |
| Program at repo root (`main.py` or `main.ts`) | `main.py` at the repository root |
| Writes one text to `/output/entry.txt` | `main()` writes `entry.txt` under `MAKEFUN_OUTPUT_DIR`, defaulting to `/output` |
| Gate: UTF-8 text of 1–160 characters, not only white space | `MIN_CHARS`/`MAX_CHARS` asserts and a UTF-8 round-trip assert in `main()` before writing; the shipped line is inside the band |
| One line of 160 characters or fewer | The single `LINE` constant; no trailing newline is added |
| Spoken by the fridge light at 3 a.m. | Opens "3 a.m., I see you eating …" in the light's voice |
| Leftover named concretely | "Sarah's anniversary wedding cake" |
| Excuse made in the moment | Whispered mid-bite: "it looked lonely" |
| Who gets blamed at breakfast is named | "Leo gets blamed at breakfast?" |
| Final clause turns the line | "Leo is two." — the blame target cannot have done it |
| OSI-approved license | MIT, in `LICENSE` |
| Payout wallet claim file | `.makefun/owner.json` |

## Files

- `main.py` — the entrypoint; asserts the gate band and writes the line.
- `LICENSE` — MIT.
- `.makefun/owner.json` — the payout wallet claim for this repository.
