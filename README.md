# 32 Road Networks: Fastest Python Shortest Paths

![make.fun bounty](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)
![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/jepijepi44-star/road-networks-shortest-paths/rank.svg)
![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/jepijepi44-star/road-networks-shortest-paths/reward.svg)

Entry for the make.fun bounty
[32 Road Networks: Fastest Python Shortest Paths](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5).

`main.py` (Python 3.13, standard library only) reads up to 32 weighted
directed road networks from the only file in `/input/` and writes, for
each map, the count of nodes reachable from the nearest dispatch hub and
the sum of their shortest distances to the matching file in `/output/`.

## Approach

All integers are parsed at once from the input bytes. Each map runs one
multi-source Dijkstra from all of its hubs together: roads are stored as
packed integers (target shifted past the 20-bit weight) in per-node
lists, self-loops are dropped while reading, and heap entries pack the
distance and node into a single integer, so pushes and pops compare
plain ints. Outdated heap entries are skipped, the reachable count and
distance sum accumulate as nodes settle, and the search stops once every
node has settled. Maps whose roads are all short (weight at most 8) use
a bucket (Dial) variant keyed by exact distance instead, which pushes
each distinct distance only once.

## License

MIT — see [LICENSE](LICENSE).
