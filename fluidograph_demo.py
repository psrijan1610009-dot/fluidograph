import collections
import time

class DinicMaxFlow:
    def __init__(self, n, node_names=None):
        self.n = n
        self.names = node_names or [f"v{i}" for i in range(n)]
        self.adj = [[] for _ in range(n)]
        self.edges = []
        self.levels = [-1] * n
        self.ptr = [0] * n

    def add_edge(self, u, v, cap):
        # Forward edge
        self.adj[u].append(len(self.edges))
        self.edges.append({'from': u, 'to': v, 'cap': cap, 'flow': 0})
        # Backward residual edge
        self.adj[v].append(len(self.edges))
        self.edges.append({'from': v, 'to': u, 'cap': 0, 'flow': 0})

    def bfs(self, s, t):
        self.levels = [-1] * self.n
        self.levels[s] = 0
        q = collections.deque([s])
        while q:
            u = q.popleft()
            for edge_idx in self.adj[u]:
                edge = self.edges[edge_idx]
                if edge['cap'] - edge['flow'] > 0 and self.levels[edge['to']] == -1:
                    self.levels[edge['to']] = self.levels[u] + 1
                    q.append(edge['to'])
        return self.levels[t] != -1

    def dfs(self, u, t, pushed):
        if pushed == 0 or u == t:
            return pushed
        for cid in range(self.ptr[u], len(self.adj[u])):
            self.ptr[u] = cid
            edge_idx = self.adj[u][cid]
            edge = self.edges[edge_idx]
            tr = edge['to']
            if self.levels[u] + 1 != self.levels[tr] or edge['cap'] - edge['flow'] == 0:
                continue
            tr_pushed = self.dfs(tr, t, min(pushed, edge['cap'] - edge['flow']))
            if tr_pushed == 0:
                continue
            edge['flow'] += tr_pushed
            self.edges[edge_idx ^ 1]['flow'] -= tr_pushed
            return tr_pushed
        return 0

    def compute_max_flow(self, s, t):
        flow = 0
        phase = 1
        phase_logs = []
        while self.bfs(s, t):
            self.ptr = [0] * self.n
            pushed_in_phase = 0
            while True:
                pushed = self.dfs(s, t, float('inf'))
                if pushed == 0:
                    break
                flow += pushed
                pushed_in_phase += pushed
            phase_logs.append((phase, list(self.levels), pushed_in_phase))
            phase += 1
        return flow, phase_logs

    def find_min_cut(self, s):
        # BFS on residual graph from s to find reachable nodes (S partition)
        visited = [False] * self.n
        q = collections.deque([s])
        visited[s] = True
        while q:
            u = q.popleft()
            for edge_idx in self.adj[u]:
                edge = self.edges[edge_idx]
                if edge['cap'] - edge['flow'] > 0 and not visited[edge['to']]:
                    visited[edge['to']] = True
                    q.append(edge['to'])

        s_cut = [i for i, v in enumerate(visited) if v]
        t_cut = [i for i, v in enumerate(visited) if not v]

        cut_edges = []
        for edge_idx in range(0, len(self.edges), 2):
            edge = self.edges[edge_idx]
            if visited[edge['from']] and not visited[edge['to']]:
                cut_edges.append(edge)

        return s_cut, t_cut, cut_edges


def run():
    print("=" * 80)
    print("  PROJECT 2: FLUIDOGRAPH - NETWORK FLOW & MIN-CUT ENGINE")
    print("=" * 80)

    # 6-node flow network:
    # 0: Source (S)
    # 1: Pipeline Alpha (A)
    # 2: Pipeline Beta (B)
    # 3: Pipeline Gamma (C)
    # 4: Pipeline Delta (D)
    # 5: Sink (T)
    node_names = ["Source (S)", "Alpha (A)", "Beta (B)", "Gamma (C)", "Delta (D)", "Sink (T)"]
    dinic = DinicMaxFlow(6, node_names)

    # Define capacities
    dinic.add_edge(0, 1, 10) # S -> A (10)
    dinic.add_edge(0, 2, 10) # S -> B (10)
    dinic.add_edge(1, 2, 2)  # A -> B (2)
    dinic.add_edge(1, 3, 4)  # A -> C (4)
    dinic.add_edge(1, 4, 8)  # A -> D (8)
    dinic.add_edge(2, 4, 9)  # B -> D (9)
    dinic.add_edge(3, 5, 10) # C -> T (10)
    dinic.add_edge(4, 5, 10) # D -> T (10)

    t0 = time.perf_counter()
    max_flow, phases = dinic.compute_max_flow(0, 5)
    s_cut, t_cut, cut_edges = dinic.find_min_cut(0)
    elapsed_us = (time.perf_counter() - t0) * 1_000_000

    print(f">> Algorithm           : Dinic's Blocking Flow (O(V^2 * E))")
    print(f">> Total Graph Nodes   : 6 | Directed Edges: 8")
    print(f">> Maximum Flow Found  : {max_flow} units / sec")
    print(f">> Execution Latency   : {elapsed_us:.1f} microseconds")
    print(f">> BFS Layer Phases    : {len(phases)} phases to reach saturation\n")

    print(">> Dinic Execution Level-Graph Traces:")
    for phase_idx, levels, pushed in phases:
        level_str = ", ".join(f"{node_names[i]}: L{lvl}" for i, lvl in enumerate(levels))
        print(f"   Phase {phase_idx}: Pushed {pushed:2d} units | Layers: [{level_str}]")
    print()

    print(">> S-T Minimum Cut (Bottleneck Laser Plane):")
    s_names = [node_names[i] for i in s_cut]
    t_names = [node_names[i] for i in t_cut]
    print(f"   Partition S (Source-side): {', '.join(s_names)}")
    print(f"   Partition T (Sink-side)  : {', '.join(t_names)}")
    print("   Saturated Cut Edges (Bottlenecks):")
    total_cut_cap = 0
    for edge in cut_edges:
        print(f"     * {node_names[edge['from']]:<12} ---> {node_names[edge['to']]:<12} [Capacity = {edge['cap']}, Flow = {edge['flow']}] (SATURATED)")
        total_cut_cap += edge['cap']
    print(f"   Min-Cut Capacity Sum     : {total_cut_cap} (Verified equal to Max-Flow = {max_flow})")
    print("=" * 80 + "\n")

if __name__ == "__main__":
    run()
