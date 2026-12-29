# Practice: Graph algorithms

[All practice sets](../README.md) · [Read the lesson first](../../beginner/unit-07/07-graph-algorithms.md)

8 original questions, about 10 minutes. They are not previous-year questions.

**Q1.** *Dijkstra.* Roads: S–A 4, S–B 1, B–A 2, A–C 5, B–C 8. What is the shortest distance from S to C?

- (A) 8
- (B) 9
- (C) 7
- (D) 10

<details><summary>Show answer</summary>

**(A)** 8

S–B–A–C = 1 + 2 + 5 = 8. S–B–C is 9 and S–A–C is 9.

</details>

**Q2.** *Spanning tree.* Edges: AB 3, AC 1, BC 2, BD 6, CD 5. What is the weight of the minimum spanning tree?

- (A) 9
- (B) 11
- (C) 6
- (D) 8

<details><summary>Show answer</summary>

**(D)** 8

Kruskal: AC 1, BC 2, skip AB (it closes a loop), CD 5. Total 8.

</details>

**Q3.** *Which method.* A graph has some **negative** edges but no negative loop. Which method finds the shortest paths from one start?

- (A) Prim
- (B) Bellman-Ford
- (C) Breadth-first search
- (D) Dijkstra

<details><summary>Show answer</summary>

**(B)** Bellman-Ford

Dijkstra fixes a distance too early when a later edge can be negative.

</details>

**Q4.** *Structures.* Match each method with its helper.

| | List I | | List II |
|---|---|---|---|
| **A** | Breadth-first search | **I** | Stack |
| **B** | Depth-first search | **II** | Priority queue |
| **C** | Kruskal | **III** | Disjoint sets (union-find) |
| **D** | Dijkstra | **IV** | Queue |

Options:

- (A) A-IV, B-II, C-I, D-III
- (B) A-III, B-I, C-IV, D-II
- (C) A-IV, B-I, C-III, D-II
- (D) A-I, B-III, C-IV, D-II

<details><summary>Show answer</summary>

**(C)** A-IV, B-I, C-III, D-II

The helper decides which node or edge comes next.

</details>

**Q5.** *Running times.* Match each method with its time for V nodes and E edges.

| | List I | | List II |
|---|---|---|---|
| **A** | Breadth-first search | **I** | O(V³) |
| **B** | Bellman-Ford | **II** | O(VE) |
| **C** | Floyd-Warshall | **III** | O(E log E) |
| **D** | Kruskal | **IV** | O(V + E) |

Options:

- (A) A-IV, B-II, C-III, D-I
- (B) A-II, B-IV, C-I, D-III
- (C) A-II, B-III, C-I, D-IV
- (D) A-IV, B-II, C-I, D-III

<details><summary>Show answer</summary>

**(D)** A-IV, B-II, C-I, D-III

In Kruskal's method the sorting of the edges takes most of the time.

</details>

**Q6.** *Topological order.* Which statements are true?

- **A.** Only a directed graph without loops has a topological order
- **B.** It can be found with depth-first search
- **C.** It is always unique
- **D.** It takes O(V + E) time

Options:

- (A) A, C and D only
- (B) All of them
- (C) A, B and D only
- (D) B, C and D only

<details><summary>Show answer</summary>

**(C)** A, B and D only

If two nodes do not depend on each other, either may come first.

</details>

**Q7.** *Kruskal.* Put the steps in order.

- **A.** Keep it if it closes no loop
- **B.** Stop when V − 1 edges are kept
- **C.** Sort the edges by weight
- **D.** Take the lightest edge not yet looked at

Options:

- (A) C, D, A, B
- (B) B, C, A, D
- (C) A, C, D, B
- (D) A, D, C, B

<details><summary>Show answer</summary>

**(A)** C, D, A, B

Taking and testing edges repeats until the tree is complete.

</details>

**Q8.** *Unique tree.* Read the assertion and the reason, then choose.

- **Assertion A:** If all edge weights are different, there is only one minimum spanning tree.
- **Reason R:** Kruskal and Prim always choose the edges in the same order.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(C)** A is true, but R is false

A is a known fact. Kruskal takes the lightest edge anywhere and Prim the lightest edge that leaves its tree, so the orders usually differ.

</details>

---

[Next set: Software design](06-software-design.md)
