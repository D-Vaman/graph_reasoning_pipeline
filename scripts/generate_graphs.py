import networkx as nx
import json
import random
import os

os.makedirs("data", exist_ok=True)

def generate_graph():
    n = random.randint(5, 15)
    p = random.uniform(0.2, 0.5)

    G = nx.erdos_renyi_graph(n, p)

    for u, v in G.edges():
        G[u][v]['weight'] = random.randint(1, 10)

    return nx.node_link_data(G)

def main():
    graphs = [generate_graph() for _ in range(50)]

    with open("data/graphs.json", "w") as f:
        json.dump(graphs, f, indent=2)

    print("Graphs generated ✅")

if __name__ == "__main__":
    main()