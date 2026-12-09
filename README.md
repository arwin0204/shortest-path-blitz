# Shortest Path Blitz: Fastest Solver Wins

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/arwin0204/shortest-path-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/arwin0204/shortest-path-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Exact shortest paths on a directed weighted graph — one Dijkstra per
distinct query source, stopping as soon as that source's targets are all
settled. Answers are exact integers (paths reach ~10^16, past float
precision), or `-1` when unreachable.

## How it works

- **One Dijkstra per distinct source** (binary heap, `heapq`), with early
  exit once every target of that source is settled — never a search per
  query and never past the last target.
- **Repeated `(s, t)` pairs answered from a cache** (queries grouped by
  source, then deduplicated by target).
- **Parallel edges collapsed to the lightest**, self-loops dropped
  (non-negative weights, so a self-loop can never improve a path).
- **Zero weights and zero cycles handled** by plain Dijkstra (all weights
  are >= 0).
- **No O(N) allocation per source**: one distance array is reused across
  sources with a stamp array marking the current run.
- **Fast parsing**: the whole input is read as bytes and split once.

## Usage

The grader runs it as `python3.13 main.py`: it reads the single case from
`/input/<id>.in` (stdin is not used) and writes one answer per line to
`/output/<id>.out`.

Input format: first line `N M Q`, then `M` lines `u v w` (directed edge,
`0 <= w <= 10^12`), then `Q` lines `s t` (query). Nodes are `0..N-1`.
Output: `Q` lines, each the least total weight as a decimal integer, or
`-1` if unreachable; `s == t` gives `0`.

## License

MIT — see [LICENSE](LICENSE).
