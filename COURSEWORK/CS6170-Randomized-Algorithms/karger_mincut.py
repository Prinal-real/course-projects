import argparse, random, copy

def read_graph(path):
    g = {}
    with open(path) as f:
        for line in f:
            parts = line.strip().split()
            if not parts: continue
            v = parts[0]; g.setdefault(v, [])
            for u in parts[1:]:
                g.setdefault(u, [])
                g[v].append(u)
                g[u].append(v)
    return g

def contract(g, v, u):
    g[v].extend(g[u])
    for w in g[u]:
        g[w] = [v if x==u else x for x in g[w]]
    g[v] = [x for x in g[v] if x != v]
    del g[u]

def karger_min_cut(graph):
    g = copy.deepcopy(graph)
    while len(g) > 2:
        v = random.choice(list(g.keys()))
        u = random.choice(g[v])
        contract(g, v, u)
    return len(next(iter(g.values())))

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument('--graph', required=True)
    ap.add_argument('--trials', type=int, default=100)
    args = ap.parse_args()
    g = read_graph(args.graph)
    best = min(karger_min_cut(g) for _ in range(args.trials))
    print("Estimated min cut:", best)
