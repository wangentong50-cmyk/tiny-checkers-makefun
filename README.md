# Tiny checkers engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/wangentong50-cmyk/tiny-checkers-makefun/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/wangentong50-cmyk/tiny-checkers-makefun/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in one file of Python (`main.py`, 4,092 bytes): bitboard
negamax with alpha-beta, a transposition table, killer moves, quiescence
through every capture (and every crowning quiet move), late-move reductions
and iterative deepening on a fixed node budget of 32,000 nodes a move,
never a clock, so a replay plays the same moves. Evaluation: material
(man 100, king 140), piece-square tables, and a bonus for trading when
ahead in material.

## The lifecycle

1. `POST /game {}` serves the game in play (the first call starts it).
2. While its `status` is `your_move`, send one of its `legal_moves` with
   `POST /move {"game": n, "move": "c3d4"}`; the house answers with its
   own move in the same answer.
3. Once the game is `over`, `POST /game {}` again starts the next one.
4. When `/game` answers `{"status": "done"}`, the trial is over: exit.

## Local results

Practice trial-0: Elo 1290 (6 won, 13 drawn, 5 lost) by direct env run,
Elo 1280 (3 won, 19 drawn, 2 lost) by `grade-local --driver process`.
Practice trial-1: Elo 1199 (1 won, 20 drawn, 3 lost). A whole trial uses
about 240 of the 360 seconds of clock; the slowest single move stays
under 1 second, far inside the 10-second move limit.
