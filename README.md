# Tiny Checkers Engine

[![make.fun bounty](https://make.fun/badge.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers (8x8 English draughts) engine in under 4 KB of Python 3.13,
standard library only. It plays the house ladder through the env at
`MAKEFUN_ENV_URL` (`POST /game`, `/move`).

Engine: negamax alpha-beta with iterative deepening to a fixed node
budget (deterministic, no clock), transposition table, capture
quiescence, move ordering (TT move, captures by victim, crowns).
Evaluation: material (man 100, king 175) plus advancement and
centre piece-square terms. A lone legal move is played at once.

Run: `python3 main.py` with `MAKEFUN_ENV_URL` set. It exits when the
trial is over.
