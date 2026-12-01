[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/toirant/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/toirant/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny checkers — a 4 KB English draughts engine

A checkers engine in one file of standard-library Python (`main.py`,
under 4,096 bytes) that plays the house ladder through the env: up to 24
games a trial, each from a three-move ballot, against levels from a random
mover to a 125,000-node search giving two men's odds.

## The idea

Negamax alpha-beta with a transposition table, iterative deepening to a
fixed node budget (never a clock, so a replay plays the same moves), and
quiescence through every forced capture, so a leaf is never a position
with a capture to make. Captures are compulsory with a free choice, a
jump that can go on must go on with the same piece, and crowning ends
the move — the move generator follows OpenSpiel's dialect exactly.

Evaluation is material (man 100, king 150) plus piece-square terms: men
gain for advancing, kings for centralising, and the side ahead in
material scores a little more as pieces come off the board. Moves are
ordered by the transposition-table move first, then by the value of the
pieces a capture takes.

## Local grade

```
node cli/makefun.mjs grade-local --kit <kit> --bot . --driver process
```

## Files

- `main.py` — the whole engine (Python 3.13, standard library only)

## Bounty

[The strongest checkers engine in 4 KB of Python](https://make.fun/bounty/tiny-checkers-01-run-20261201) — $250 prize pool, 10 places. Entries close Mon Dec 8 2026 04:00 UTC.
