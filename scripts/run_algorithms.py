import json
import sys
from pathlib import Path
import networkx as nx

sys.path.insert(0, str(Path(__file__).parent.parent))

from algorithms.bfs import bfs_with_trace

def graph_to_adj(G):
    return {node: list(G.neighbors(node)) for node in G.nodes()}

def main():
    with open("data/graphs.json") as f:
        graphs = json.load(f)

    results = []

    for g in graphs:
        G = nx.node_link_graph(g)
        adj = graph_to_adj(G)

        res = bfs_with_trace(adj, start=0)

        results.append({
            "algorithm": "BFS",
            "graph": g,
            "output": res["output"],
            "trace": res["trace"]
        })

    with open("data/traces.json", "w") as f:
        json.dump(results, f, indent=2)

    print("Traces generated ✅")

if __name__ == "__main__":
    main()