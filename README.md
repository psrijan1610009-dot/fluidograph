# FluidoGraph

**Dinic's Max-Flow & S-T Minimum-Cut Network Engine in Python**

FluidoGraph implements **Dinic's Blocking Flow** algorithm (`O(V^2 · E)`) with BFS level-graph construction, current-arc pointer-advance DFS, residual graph reachability analysis, and automatic verification of the **Max-Flow Min-Cut Theorem**.

## Features

- **Dinic's Blocking Flow (`DinicMaxFlow`)** — Residual forward/backward edge representation (`edge_idx ^ 1`), phase-by-phase BFS layer traces, and microsecond latency timing.
- **Residual S-T Minimum Cut** — Identifies reachable source partition `S`, sink partition `T`, and all saturated bottleneck edges crossing the cut.
- **Theorem Verification** — Confirms `sum(cut edge capacities) == max_flow` directly from the residual network.

## Quick Start

```bash
python fluidograph_demo.py
```

## Sample Output

- **Network:** 6 nodes (`S`, `A`, `B`, `C`, `D`, `T`), 8 directed edges
- **Max Flow:** `14 units/sec`
- **Min-Cut Bottleneck Edges:** `A -> C (4/4)` and `D -> T (10/10)` (`Sum = 14`)

## Requirements

- Python 3.8+ (standard library only)

## License

MIT
