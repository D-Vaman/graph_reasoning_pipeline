import json

def main():
    with open("data/reasoning.json") as f:
        data = json.load(f)

    pseudo = open("data/pseudocode.txt").read()

    final_dataset = []

    for item in data:
        final_dataset.append({
            "problem": "Graph traversal",
            "pseudo_code": pseudo,
            "graph": item["graph"],
            "features": item["features"],
            "algorithm": item["algorithm"],
            "reasoning": item["reasoning"],
            "execution_trace": item["trace"],
            "output": item["output"]
        })

    with open("data/dataset.json", "w") as f:
        json.dump(final_dataset, f, indent=2)

    print("Final dataset ready ✅")

if __name__ == "__main__":
    main()