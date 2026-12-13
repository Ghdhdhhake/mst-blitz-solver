# mst-blitz-solver

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/ghdhdhhake/mst-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/ghdhdhhake/mst-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Exact minimum-spanning-tree weight for one weighted undirected graph
(up to 50,000 vertices and 100,000 edges, weights below 2^62), or -1
when the graph is disconnected. Built for speed in pure Python 3.13
(standard library only).

## How it works

Kruskal's algorithm, with the constant factors squeezed:

- The header is parsed first, so a single vertex (answer 0) and
  `m < n - 1` (answer -1) exit without touching the edge list.
- The whole input is tokenised and converted with
  `map(int, data.split())` — both steps run in C.
- Edges are built as `(w, u, v)` tuples by `zip` over strided slices
  of the integer list, again at C speed, and sorted with
  `key=itemgetter(0)` so comparisons touch the weight only — letting
  tuple comparison fall through to the endpoints on equal weights
  measured 10–30% slower across the benchmark shapes.
- The Kruskal scan inlines union-find with union by size and path
  halving, keeps every hot value in a local, and stops the moment
  `n - 1` edges are taken. Loops and parallel edges need no special
  case: a loop's endpoints always share a root. Weights and the
  total are exact Python integers, so answers past 2^63 print in full.

## Run it

The program reads the only `.in` file in `$MAKEFUN_INPUT_DIR`
(default `/input`) and writes the answer to the matching `.out` file
in `$MAKEFUN_OUTPUT_DIR` (default `/output`):

```sh
MAKEFUN_INPUT_DIR=in MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
```

Input format: first line `n m`, then `m` lines `u v w` with 0-based
vertices. Output: one line, the MST total weight or `-1`.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>
