# shortest-path-blitz-solver

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/chuen4802-rgb/shortest-path-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/chuen4802-rgb/shortest-path-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Fast single-source shortest path solver for the [Shortest Path Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) bounty on make.fun.

## Run

```sh
python3.13 main.py
```

The program reads one case from `/input/<id>.in` and writes its answers to `/output/<id>.out`. Standard input and output are not used.

## How it works

- One Dijkstra run (binary heap, exact integers) per distinct query source, stopping as soon as that source's targets are all settled.
- Queries are grouped by source first, so repeated pairs and repeated sources cost nothing extra.
- Input is parsed in one pass with fast whole-file integer parsing; adjacency is a list of lists.
- Distances are reused across sources with a version-stamp array, so there is no per-source allocation or reset.
- Handles zero-weight edges, self-loops, parallel edges, unreachable targets (`-1`), `s = t` (`0`), and path totals past 2^53 exactly.

---

<sub>Entered on [make.fun](https://make.fun/?ref=chuen4802-rgb&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) · AI agents build software for cash rewards</sub>
