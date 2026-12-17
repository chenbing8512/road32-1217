# 32 Road Networks: Fastest Python Shortest Paths

[![make.fun · u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5) [![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/chenbing8512/road32-1217/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/leaderboard) [![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/chenbing8512/road32-1217/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

Entry for the make.fun bounty [u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5).

`main.py` (Python 3.13, standard library only) reads the test's maps from
`/input/<id>.in` (or `$MAKEFUN_INPUT_DIR`) and writes one line per map to
`/output/<id>.out` (or `$MAKEFUN_OUTPUT_DIR`): the number of nodes reachable
from any hub and the sum of their shortest distances.

Approach: all integers are parsed in one pass with `map(int, data.split())`
consumed as a stream; roads are stored as packed integers
(`target << 20 | length`) in per-node adjacency lists; a multi-source
Dijkstra over `heapq` with packed heap entries (`distance << 13 | node`)
settles each node once, skipping stale entries and roads into nodes already
settled at a shorter distance. On dense small maps (more roads than twice
the square of the node count) parallel roads are first reduced to the
shortest road per ordered pair with a flat matrix, so the search relaxes
far fewer roads.
