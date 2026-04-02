# Graph Reasoning Dataset Pipeline

## 📌 Overview

This project builds a **multi-level dataset for graph algorithm reasoning**, inspired by the CLRS benchmark.

The pipeline automatically generates:

* Graph data (NetworkX)
* Algorithm execution traces (BFS with step-by-step states)
* Pseudocode (generated using Qwen via Ollama)
* Reasoning explanations (LLM-generated)
* Final structured dataset (JSON format)

---

## 🧠 What This Project Does

Pipeline flow:

```
Graph → Algorithm Execution → Execution Trace → Pseudocode → Reasoning → Final Dataset
```

Final dataset includes:

* Graph structure
* Features (density, connectivity)
* Algorithm used
* Step-by-step execution trace
* LLM reasoning
* Output

---

## ⚙️ System Requirements

Make sure your system has:

* Python **3.8 or higher**
* Internet (only for initial setup)
* Minimum **8GB RAM** (for Qwen model recommended)

---

## 📦 Installation (Step-by-Step)

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/graph_reasoning_pipeline.git
cd graph_reasoning_pipeline
```

---

### 2. Create Virtual Environment (Recommended)

```bash
python -m venv venv
```

Activate:

**Windows:**

```bash
venv\Scripts\activate
```

**Linux/Mac:**

```bash
source venv/bin/activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🤖 Setup Ollama + Qwen (VERY IMPORTANT)

This project uses a local LLM.

### Step 1: Install Ollama

Download from:
👉 https://ollama.com

Install and verify:

```bash
ollama --version
```

---

### Step 2: Pull Qwen Model

```bash
ollama run qwen:7b
```

⚠️ First time download may take time (few GB).

---

### Step 3: Keep Ollama Running

Make sure this runs in background:

```bash
ollama serve
```

---

## 🚀 Running the Pipeline (Correct Order)

⚠️ Order matters. Do NOT skip steps.

---

### Step 1: Generate Graphs

```bash
python scripts/generate_graphs.py
```

✔ Output:

```
data/graphs.json
```

---

### Step 2: Run Algorithms + Generate Execution Traces

```bash
python scripts/run_algorithms.py
```

✔ Output:

```
data/traces.json
```

Contains:

* BFS traversal output
* Step-by-step execution trace

---

### Step 3: Generate Pseudocode (Using Qwen)

```bash
python scripts/generate_pseudocode.py
```

✔ Output:

```
data/pseudocode.txt
```

---

### Step 4: Generate Reasoning (Using Qwen)

```bash
python scripts/generate_reasoning.py
```

✔ Output:

```
data/reasoning.json
```

---

### Step 5: Build Final Dataset

```bash
python scripts/build_dataset.py
```

✔ Output:

```
data/dataset.json
```

---

## 📊 Final Output Structure

Example entry from dataset:

```json
{
  "problem": "Graph traversal",
  "pseudo_code": "...",
  "graph": {...},
  "features": {
    "num_nodes": 10,
    "density": 0.3,
    "is_connected": true
  },
  "algorithm": "BFS",
  "reasoning": "...",
  "execution_trace": [...],
  "output": [...]
}
```

---

## 🧪 Verification Checklist

After running everything, ensure:

✔ graphs.json exists
✔ traces.json contains BFS steps
✔ reasoning.json contains LLM outputs
✔ dataset.json is fully populated

---

## ⚠️ Common Errors & Fixes

### ❌ Error: Connection refused (Qwen)

✔ Fix:

```bash
ollama serve
```

---

### ❌ Error: Model not found

✔ Fix:

```bash
ollama run qwen:7b
```

---

### ❌ Empty reasoning output

✔ Cause:
Ollama not running

---

### ❌ Module not found (networkx)

✔ Fix:

```bash
pip install networkx
```

---

## 📈 Current Limitations

* Only BFS algorithm implemented
* Reasoning is LLM-generated (not verified)
* No multi-algorithm comparison yet

---

## 🔥 Future Improvements

* Add DFS, Dijkstra, Bellman-Ford
* Add algorithm selection task
* Add weighted graph reasoning
* Improve execution trace (invariants, decisions)
* Create training-ready dataset for LLM fine-tuning

---

## 🧠 Research Contribution

This project combines:

* CLRS-style execution traces
* Graph structured data
* LLM reasoning
* Pseudocode abstraction

👉 Enables research in:

* Algorithm reasoning
* Program synthesis
* Graph-based AI systems

---

## 👨‍💻 Author

Aditya Kulkarni

---

## ⭐ Final Note

If the pipeline runs successfully, you now have:

✔ A working dataset generator
✔ A research-ready baseline
✔ A GitHub project suitable for submission

---
