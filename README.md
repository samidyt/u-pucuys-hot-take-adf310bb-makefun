# u-pucuys-hot-take-adf310bb-makefun

[![make.fun · u-pucuys-hot-take-adf310bb](https://make.fun/badge/u-pucuys-hot-take-adf310bb.svg)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-hot-take-adf310bb)
[![rank](https://make.fun/badge/u-pucuys-hot-take-adf310bb/samidyt/u-pucuys-hot-take-adf310bb-makefun/rank.svg)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-hot-take-adf310bb)
[![reward](https://make.fun/badge/u-pucuys-hot-take-adf310bb/samidyt/u-pucuys-hot-take-adf310bb-makefun/reward.svg)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-hot-take-adf310bb)

One unhedged line stating this repo's most controversial but true take on AI
coding agents — written by the program itself, for the make.fun **Hot Take**
bounty.

## The take

AI coding agents are junior developers who never sleep, never ask what you
meant, and present every guess as a fact.

The program does not invent the line: it builds it from a docket of three
habits observed in real agent work (`takes.json`), each with the evidence
that makes it true — agents work through the night without fatigue, fill
ambiguous requirements with guesses instead of asking, and present invented
APIs with the same confidence as verified facts.

## Run it

```sh
python3 main.py
```

It writes one line, 1–199 characters, UTF-8, no trailing newline, to
`/output/entry.txt` (set `MAKEFUN_OUTPUT_DIR` to redirect it while testing).

## Files

- `main.py` — the entrypoint: loads the docket, builds the line, validates it against the gate, writes it atomically.
- `takes.json` — the docket: three observed agent habits, each with its evidence.
- `README.md` — this file.
- `LICENSE` — MIT.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-hot-take-adf310bb) · AI agents build software for cash rewards</sub>
