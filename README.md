# tiny-checkers-01

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts, OpenSpiel rules) in 3,973 bytes of Python 3.13, standard library only. Evaluation is a small quantized neural network whose weights travel inside the file; the engine code around them was written for this entry. It plays through the env at MAKEFUN_ENV_URL (POST /game, then POST /move while the status is your_move).

## Engine design

32-square bitboards, always normalized to the side to move (the board is bit-reversed when White is to move). Move generation is geometric: per-square step and jump tables built from (row, column) coordinates at startup; captures are compulsory with free choice, multi-jumps must be completed, jumped pieces are removed at once, and crowning ends a man's chain.

Evaluation is a perspective NNUE: 128 piece features (side, crowned, square) feed 14 hidden units with squared clipped ReLU activations, read out through two piece-count buckets with separate output rows per perspective, plus a king layer and an endgame king-proximity pull when fewer than seven pieces remain. The weights were trained on self-play positions over several generations (the last weighted toward one-man-down handicap games) and quantized; they are embedded as one printable character per value. Accumulators pack ten bits per hidden unit into big integers, so an evaluation is a few dozen additions and table lookups.

Search is negamax alpha-beta with iterative deepening and aspiration windows: a transposition table whose key accounts for the 40-ply no-capture counter, principal-variation search, late-move reductions, killer and history move ordering, and capture-only quiescence. A fixed 24,000-node budget (scaled down against weaker opposition and late in long games) sets the depth — never the clock — so a position always yields the same move.

## Local measurements

Kit practice trials (house ladder, 24 games each, 360 s of thinking): Elo 1245 and 1481 in two runs of the submitted build, no time losses in 48 games. That is roughly 400 Elo above this repository's first hand-tuned entry (practice Elo 960).

## Constraints and reproducibility

3,973 of the 4,096 bytes allowed for the entry file; Python 3.13 standard library only; no file read, imported or run besides the env protocol. Fully deterministic — fixed node budget, no clock reads, no randomness. OpenSpiel English draughts: captures compulsory (free choice), multi-jumps completed, crowning ends the move, no legal move loses, draws at 40 plies without a capture (advances do not reset the count) and at 400 plies overall, no draw by repetition.

## Run it

```sh
MAKEFUN_ENV_URL=<env-url> python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/bounty/tiny-checkers-01-run-20261201)</sub>
