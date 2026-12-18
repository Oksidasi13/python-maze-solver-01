# maze-solver-01 — Bidirectional BFS Maze Solver

[![make.fun](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/Oksidasi13/python-maze-solver-01/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/Oksidasi13/python-maze-solver-01/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

Fastest Python 3.13 maze shortest-path solver for the make.fun bounty.

## Approach

- Reads the single `.in` file from `MAKEFUN_INPUT_DIR` (default `/input`)
  and writes one answer line per maze to the matching `.out` file in
  `MAKEFUN_OUTPUT_DIR` (default `/output`).
- Each maze is parsed with C-level `bytes` operations into a flat padded
  `bytearray` grid (wall border, so neighbour checks need no bounds tests).
- A bidirectional breadth-first search expands the smaller frontier one
  level at a time from `S` and `E`; the first touch between the two
  visited regions gives the shortest path length, and an exhausted
  frontier means the exit is unreachable (`-1`).
- Python 3.13 standard library only; run as `python3 -P -s main.py`.
