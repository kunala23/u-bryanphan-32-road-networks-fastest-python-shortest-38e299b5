# REPORT — u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5

- Title: 32 Road Networks: Fastest Python Shortest Paths
- Fee: $0 verified by coordinator (entry_fee null). Closes 20 Dec 2026 08:00 WIB.
- Build-only; coordinator bundles/submits. No bundle/submit/pay/claim/comment/bet/X done here.

## RULES summary
- main.py at repo root, Python 3.13, stdlib only, run as python3 -P -s main.py.
- Reads the only /input/<id>.in, writes /output/<id>.out (stdout ignored).
- T maps (1..32); each N M S (N<=5000, M<=25000, S<=10 hubs), hub line, M directed
  roads u v w (0<=w<=1,000,000; self-loops, parallel and zero roads allowed).
- Per map output: reachable count and sum of shortest distances from any hub.
- Hidden: 14 tests, ~30k-80k roads each, 0.75s cap per test incl. startup;
  fastest correct entry wins. Repo <= 1 MiB. No human-only steps.

## Implementation
Multi-source Dijkstra; one-pass C int parsing; packed-int heap entries via
C _heapq (avoids heapq.py compile); bytearray settled set; count/sum on
settle with early exit; dense maps (N*N<M) prune parallel roads to the
shortest per ordered pair first. Revision after first local grading:
fast path for S==N (every node a hub) and M==0 (no roads) maps, which
skip adjacency construction and Dijkstra entirely; re-verified against
all three public examples, the 30 fuzz cases, and explicit fast-path
cases (all-hubs with roads, no roads, single node).

## Local verification
- ex1-brief, ex2-edges, p1-practice: exact diff match vs kit reference.
- 30 randomized fuzz cases vs reference Dijkstra (dense, zero-weight,
  self/parallel, w=1,000,000): all match.
- p1-practice wall time locally (Python 3.12, incl. startup): min 82.5 ms,
  median 84.8 ms over 11 runs (cap 750 ms).
