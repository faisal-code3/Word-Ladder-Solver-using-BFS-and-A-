# 🧩 Word Ladder Solver (BFS vs A*)

A Python implementation of the classic **Word Ladder problem**, comparing **Breadth-First Search (BFS)** and **A\*** search algorithms.

The solver finds the shortest transformation sequence from a start word to an end word — changing only one letter at a time — such that each intermediate word exists in a dictionary.

---git remote remove origin


##  Features
- Supports **any word length** (as long as all words have equal length)
- Implements both:
  - **BFS (uninformed search)**
  - **A\*** (informed search with heuristic)
- Compares performance and path length
- Includes a sample `dictionary.txt` and ready-to-run example

---

##  How It Works

1. Load words from `dictionary.txt`
2. Generate neighbors that differ by one letter
3. Use BFS and A\* to find the shortest path
4. Compare their runtime and number of steps

---

##  Example

**Input:**
```python
compare_algorithms("beach", "rough", dictionary, debug=True)
