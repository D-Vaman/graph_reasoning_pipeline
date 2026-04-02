import json
import networkx as nx
from utils.qwen_api import query_qwen
from scripts.features import extract_features

def main():
    with open("data/traces.json") as f:
        data = json.load(f)

    enriched = []

    for item in data:
        G = nx.node_link_graph(item["graph"])
        features = extract_features(G)

        prompt = f"""
Graph Features: {features}
Problem: Graph traversal

Explain which algorithm should be used and why.
"""

        reasoning = query_qwen(prompt)

        item["features"] = features
        item["reasoning"] = reasoning

        enriched.append(item)

    with open("data/reasoning.json", "w") as f:
        json.dump(enriched, f, indent=2)

    print("Reasoning generated ✅")

if __name__ == "__main__":
    main()