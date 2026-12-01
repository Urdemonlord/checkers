# Tiny checkers engine (4 KB Python)

[![The strongest checkers engine in 4 KB of Python, 1 December 2026](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Urdemonlord/checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Urdemonlord/checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine in 4,058 bytes of Python 3.13 (stdlib only) for
`tiny-checkers-01-run-20261201`: the strongest checkers engine in 4 KB.

## Engine

- Bitboard negamax with alpha-beta, transposition table, two killers per
  ply and a history table; captures first, then crowning, killers, history.
- Quiescence extends through every forced capture, like the house engines,
  so a leaf is never a position with a capture to make.
- Evaluation: man 100, king 300, piece-square terms (advance, centre,
  back-rank guard, king centralisation) and the house's trade term
  `material * (24 - pieces) / 96`.
- Iterative deepening to a fixed budget of 6,000 nodes a move (never a
  clock, so a contender's replayed trial plays the same moves). A single
  legal move is played at once. Draw rules honoured in search: 40 plies
  with no capture score 0, 400 plies score 0, no legal move is mate.
- No model calls, no other files read, no network but the env.

## Lifecycle

1. `POST /game {}` serves the game in play.
2. While `status` is `your_move`, send one of its `legal_moves` with
   `POST /move {"game": n, "move": "c3d4"}`.
3. When `/game` answers `{"status": "done"}`, the trial is over: exit.

## Validation (grade-local, process driver)

- Practice trial-0: Elo 1117 (7W 11D 6L), 24 games, spare plies 2039.
- Prototype at the same budget: Elo 1140 (5W 12D 7L); the gap is house
  seed noise (practice house seeds are drawn fresh per run).
- Move generation verified against the kit env referee on 1,448
  positions in a full trial plus 1,621 random-playout positions: 0
  mismatches. Search is deterministic: fixed node budget, no clock reads,
  no unseeded randomness.

## Size

- `main.py`: 4,058 bytes (cap 4,096). Snapshot: main.py + LICENSE +
  README + `.makefun/freshness.json`, under the 8,192-byte cap.
