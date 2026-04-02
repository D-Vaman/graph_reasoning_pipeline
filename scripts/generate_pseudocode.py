from utils.qwen_api import query_qwen

def main():
    with open("prompts/pseudocode.txt") as f:
        template = f.read()

    code = open("algorithms/bfs.py").read()
    prompt = template.replace("{code}", code)

    pseudo = query_qwen(prompt)

    with open("data/pseudocode.txt", "w") as f:
        f.write(pseudo)

    print("Pseudocode generated ✅")

if __name__ == "__main__":
    main()