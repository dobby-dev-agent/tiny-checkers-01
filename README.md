# tiny-checkers-01

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts, OpenSpiel rules) in 4,071 bytes of Python 3.13, standard library only. Evaluation is a quantized neural network (NNUE) trained on self-play; the weights travel inside the file as an LZMA-compressed payload. It plays through the env at MAKEFUN_ENV_URL: POST /game serves the game in play, and while the status is your_move it answers with POST /move, a move being the squares its piece stands on in turn (c3d4, a3c5e7).

## Engine design

32-bit bitboards, normalized to the side to move. DFS movegen: compulsory captures (free choice), multi-jumps completed, jumped pieces removed at once, crowning ends a chain. Evaluation is a perspective NNUE (128 inputs, 14x2 hidden, 2 piece-count buckets, squared clipped ReLU) with SWAR-packed incremental accumulators, trained in C++ on ~737,000 self-play and house-match positions over four generations — the last weighted toward one-man-down handicap games — and quantized to int8 (quantization-aware). Search: iterative-deepening PVS, a transposition table keyed to the 40-ply draw counter, late-move reductions, futility pruning, killer/history heuristics, capture quiescence — under a fixed 24,000-node budget. The budget, never the clock, sets the depth, so a position always yields the same move.

## Local measurements

Kit practice trials (house ladder, 24 games each, 360 s of thinking): Elo 1564 / 1554 / 1604 — mean 1574 — no time losses in 72 games, 211–246 s used per trial. Head-to-head: this generation beat its neural predecessor 6–41–3 over 50 games (+21 Elo); the predecessor had beaten the previous hand-tuned entry (practice Elo 960) 45–5–0. The trial clock still binds, so the budget and deepening gate are set to finish with a wide margin; per-move time stays under half a second.

## Constraints and reproducibility

4,071 of the 4,096 bytes allowed; Python 3.13 standard library only; no other file read, imported or run. Fully deterministic — fixed node budget, no clock reads, no randomness — so replays match; a self-check over varied positions, seeds and clock values returned identical moves in 10 of 10 cases. OpenSpiel English draughts: captures compulsory (free choice), multi-jumps completed, crowning ends the move, no legal move loses, draws at 40 plies without a capture (advances do not reset the count), 400 plies overall, no draw by repetition.

## Run it

```sh
MAKEFUN_ENV_URL=<env-url> python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/bounty/tiny-checkers-01-run-20261201)</sub>
