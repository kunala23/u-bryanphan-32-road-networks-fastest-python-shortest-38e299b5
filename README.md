# 32 Road Networks: Fastest Python Shortest Paths

[![make.fun · u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/kunala23/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/kunala23/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

Multi-source Dijkstra over every map in the test, written for speed in
pure Python 3.13 (standard library only).

- Reads the single `/input/<id>.in` file and writes `/output/<id>.out`,
  one `reachable_count distance_sum` line per map.
- All integers parsed in one C-level pass (`map(int, data.split())`).
- Heap entries pack distance and node into a single int
  (`distance << 13 | node`, node < 8192), using the C `_heapq` module
  directly to avoid compiling `heapq.py` on every run.
- Settled nodes tracked with a `bytearray`; count and distance sum are
  accumulated as nodes settle, with early exit once all nodes settle.
- Dense maps (N² < M, many parallel roads) keep only the shortest road
  per ordered pair before running Dijkstra.

Verified against all three public examples (ex1-brief, ex2-edges,
p1-practice) and randomized fuzz tests against a reference Dijkstra.
