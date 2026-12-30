# Graph algorithms

[Unit 7: Data Structures and Algorithms](../07-data-structures-algorithms.md)

*BFS, DFS, Dijkstra, Bellman-Ford, spanning trees, maximum flow*

**Exam weight:** 31 questions in 13 of 19 past papers ([compare topics](../../previous-papers/most-asked-topics.md)).

## Learn

### The basics

**Visiting every dot**

- **BFS** (breadth first): all near neighbours first, then farther. Uses a **queue**. Finds the shortest path when all edges count the same.
- **DFS** (depth first): go as deep as you can, then step back. Uses a **stack** or recursion. Finds loops and gives a **topological order** (tasks before those that depend on them). Both take O(V + E).

**Shortest paths**

- **Dijkstra:** from one start, no negative edges. Greedy.
- **Bellman-Ford:** allows negative edges and detects negative loops. O(VE).
- **Floyd-Warshall:** between all pairs. O(V³).

**Worked example.** Edges A–B 4, A–C 1, C–B 2, B–D 5. Dijkstra from A: C = 1, then B = min(4, 1 + 2) = 3, then D = 3 + 5 = 8.

**Minimum spanning tree (MST):** join all dots at the least total cost with no loop, like laying cable between villages.

- **Kruskal:** take the cheapest edge that makes no loop. O(E log E).
- **Prim:** grow one tree by its cheapest outgoing edge.

**Worked example.** The same graph: Kruskal takes A–C 1, C–B 2, skips A–B 4 (loop), takes B–D 5. Total 8.

**Maximum flow:** how much can go from source to sink through pipes with limits. **Ford-Fulkerson** keeps adding paths. **Max-flow min-cut theorem:** the largest flow equals the smallest cut.

**Exam tip.** An MST has V − 1 edges. If all edge costs differ, there is only one MST.

**Quick check.** Which algorithm handles negative edges from one start?

<details>
<summary>Show the answer</summary>

Bellman-Ford.

</details>

**Asked in:** [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) Q72; [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) Q74; [December 2024](../../previous-papers/2024.md?id=december-2024) Q46.

### BFS and DFS, worked

```mermaid
flowchart TD
  A --- B
  A --- C
  B --- D
  C --- D
  D --- E
```

Taking neighbours in alphabetical order from A:

- **BFS:** A, B, C, D, E (level by level)
- **DFS:** A, B, D, C, E (deep first)

**DFS edge types** in a directed graph: **tree**, **back** (to an ancestor; means a loop), **forward**, **cross**. An undirected graph has only tree and back edges.

**Asked in:** [November 2020](../../previous-papers/2020.md?id=november-2020) Q26; [November 2021](../../previous-papers/2021.md?id=november-2021) Q45; [September 2022](../../previous-papers/2022.md?id=september-2022) Q73; [December 2024](../../previous-papers/2024.md?id=december-2024) Q71.

### What DFS and BFS trees look like

In an **undirected** graph:

- A DFS tree leaves only **back** edges. There are no cross edges.
- In a BFS tree, the ends of any edge are on the same level or on neighbouring levels: the difference is 0 or 1.

**Best-first search** always opens the node that looks nearest to the goal. **Prim's order:** always add the cheapest line that leaves the tree so far.

**Asked in:** [November 2020](../../previous-papers/2020.md?id=november-2020) Q78, Q86; [November 2021](../../previous-papers/2021.md?id=november-2021) Q45; [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q82.

### Topological sort

Order tasks so that each comes after those it needs. It is possible only without loops (**DAG**).

```mermaid
flowchart TD
  A["Find a vertex with no incoming edge"] --> B["Write it down"]
  B --> C["Remove it and its edges"]
  C --> D{"Any left?"}
  D -->|Yes| A
  D -->|No| E["Done"]
```

**Worked example.** Edges: A→C, B→C, C→D. Repeatedly take a task with no arrows coming in (**Kahn**): A, B, C, D or B, A, C, D. There are 2 orders.

**Strongly connected components:** groups in which everyone can reach everyone. Found by **Kosaraju** (two DFS runs) or **Tarjan** (one).

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q27; [June 2019](../../previous-papers/2019.md?id=june-2019) Q65; [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) Q94.

### Dijkstra, worked with a table

Edges: S–A 4, S–B 1, B–A 2, A–C 5, B–C 8.

| Fixed | S | A | B | C |
|---|---|---|---|---|
| S | 0 | 4 | 1 | ∞ |
| B | | 3 | 1 | 9 |
| A | | 3 | | 8 |
| C | | | | 8 |

Shortest: B 1, A 3 (through B), C 8 (S-B-A-C). With a binary heap: O((V + E) log V).

**Why not negative edges?** Once a dot is fixed, Dijkstra never looks again. A later negative edge might have made it shorter.

**Asked in:** [December 2019](../../previous-papers/2019.md?id=december-2019) Q40, Q41.

### Bellman-Ford and Floyd-Warshall

**Bellman-Ford:** go through all the edges V − 1 times and improve distances. If a further round still improves something, there is a **negative loop**.

**Floyd-Warshall:** for each middle dot k, check whether going through k is shorter: d[i][j] = min(d[i][j], d[i][k] + d[k][j]). Three nested loops: O(V³).

### Prim and Kruskal, worked

Edges: A–B 1, B–C 4, A–C 3, C–D 2, B–D 5.

```mermaid
flowchart TD
  P["Prim"] --> A["Grow one tree: add the cheapest edge leaving it"]
  K["Kruskal"] --> B["Sort all edges: add the cheapest that makes no cycle"]
```

- **Kruskal** (cheapest first): A–B 1, C–D 2, A–C 3. Total **6**.
- **Prim** from A: A–B 1, A–C 3, C–D 2. Total **6**.

**Cut property:** the cheapest edge across any division of the dots belongs to some minimum spanning tree.

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q12; [December 2019](../../previous-papers/2019.md?id=december-2019) Q6; [November 2020](../../previous-papers/2020.md?id=november-2020) Q78; [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) Q82.

### True or false facts about spanning trees

With all weights different:

- The minimum spanning tree is **unique**.
- The **smallest** edge is always in it. So is the second smallest (in a simple graph).
- The **largest** edge is usually left out, but it must be in if it is a **bridge**.
- The largest edge of any loop is never in it.

**BFS** also finds connected components and tests whether a graph is bipartite. **DFS** finds loops, bridges and a topological order.

**Flow facts:** if all capacities are whole numbers, Ford-Fulkerson stops and gives a whole-number flow, in at most E × f steps. With irrational capacities it may never stop.

**Asked in:** [December 2016](../../previous-papers/december-2016-paper-2.md) Q25; [November 2017](../../previous-papers/november-2017-paper-2.md) Q5, Q23; [July 2018](../../previous-papers/july-2018-paper-2.md) Q24, Q81.

### Maximum flow, worked

Edges with limits: S→A 10, S→B 5, A→B 4, A→T 6, B→T 9.

1. S→A→T: 6.
2. S→B→T: 5.
3. S→A→B→T: 4 (A has 4 left, A→B 4, B→T 4 left).

Total **15**. The cut {A→T, B→T} has limit 6 + 9 = 15, equal to the flow, so it is the maximum.

**Edmonds-Karp** finds the path by BFS: O(VE²). **Use:** matching workers to jobs in a bipartite graph.

### Graph methods by speed and use

| Method | Time | Used for |
|---|---|---|
| BFS, DFS | V + E | Fewest steps; loops, order |
| Kruskal | E log E | Cable laying |
| Dijkstra (heap) | (V + E) log V | GPS routes |
| Bellman-Ford | VE | Negative edges |
| Floyd-Warshall | V³ | All pairs |
| Edmonds-Karp | VE² | Network capacity |

**DFS does not** give shortest paths. **A graph may have several** minimum spanning trees, if some weights are equal; Prim and Kruskal still both give a smallest total.

**Rules of a flow network:** **capacity** (flow ≤ limit), **conservation** (in = out, except at the source and sink), **skew symmetry** (f(u, v) = −f(v, u)).

**Asked in:** [June 2019](../../previous-papers/2019.md?id=june-2019) Q61, Q69; [November 2020](../../previous-papers/2020.md?id=november-2020) Q70; [November 2021](../../previous-papers/2021.md?id=november-2021) Q50; [September 2022](../../previous-papers/2022.md?id=september-2022) Q85; [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) Q92, Q93, Q94, Q95, Q98.

## Exam notes

A shorter, denser version of the topic with rules, tables and traps. Read it after the lesson, and again when you revise.

### BFS and DFS

**Start here.** BFS spreads like a ripple: first all neighbours, then their neighbours. DFS goes as deep as it can, then returns.

```mermaid
flowchart TD
  A((A)) --- B((B))
  A --- C((C))
  B --- D((D))
  C --- D
  D --- E((E))
```

Neighbours in alphabetical order, starting at A:

| | Order | Structure | Good for |
|---|---|---|---|
| BFS | A, B, C, D, E | Queue | Fewest edges to each vertex; bipartite test |
| DFS | A, B, D, C, E | Stack or recursion | Cycles, topological order, components, bridges |

Both take O(V + E) with lists and O(V²) with a matrix.

**DFS edge types in a directed graph** (d = discovery time, f = finish time)

| Edge u → v | Condition |
|---|---|
| Tree or forward | d[u] < d[v] < f[v] < f[u] |
| **Back** | d[v] < d[u] < f[u] < f[v]: this means a **cycle** |
| Cross | d[v] < f[v] < d[u] < f[u] |

An *undirected* DFS has only tree and back edges.

**Topological sort** (only without cycles): list vertices by *decreasing finish time*, or keep removing a vertex with in-degree 0 (Kahn).

**Strongly connected components:** Kosaraju runs DFS twice, the second time on the reversed graph. Tarjan needs one DFS.

**Articulation point:** a non-root u with a child v such that low[v] ≥ d[u]. The root is one if it has two or more DFS children. A **bridge** needs low[v] > d[u].

### Shortest paths

```mermaid
flowchart TD
  Q{Weights?} -->|All equal| B["BFS: V + E"]
  Q -->|No negative| D["Dijkstra: (V + E) log V"]
  Q -->|Some negative| F["Bellman-Ford: VE"]
  Q -->|No cycles| T["Topological order: V + E"]
  Q -->|All pairs| W["Floyd-Warshall: V³"]
```

**Relaxation** is the shared step: if d[u] + w(u, v) < d[v], replace d[v].

**Dijkstra** is worked out in [graph theory](../unit-01/06-graph-theory.md). **Why it fails with negative edges:** take S → A = 2, S → B = 5, B → A = −4. It settles A at 2, but the true distance is **1**.

**Bellman-Ford.** Relax every edge V − 1 times. A shortest path has at most V − 1 edges, so this is enough. If anything still improves in one more round, there is a **negative cycle**.

**Floyd-Warshall.** Allow vertices 1, 2, …, k as stops, one more each time:

> d[i, j] = min(d[i, j], d[i, k] + d[k, j])

k must be the **outer** loop. A negative number on the diagonal at the end shows a negative cycle.

**Johnson** makes the weights non-negative with one Bellman-Ford, then runs Dijkstra from every vertex. It is good for sparse graphs.

### Minimum spanning trees

**Start here.** Connect all villages with the least total cable.

| | Kruskal | Prim |
|---|---|---|
| Grows | A forest, by the cheapest safe edge | One tree, by the cheapest edge leaving it |
| Uses | Sorting, union-find | Priority queue |
| Time | O(E log E) | O(E log V); O(V²) with a matrix |
| Best for | Sparse | Dense |

- **Cut property:** the lightest edge across any cut is in some minimum spanning tree.
- **Cycle property:** the heaviest edge of a cycle, if unique, is in none.
- Distinct weights give a **unique** tree. Equal weights *may* give several trees, all with the same total.
- Negative weights cause no trouble.

**Trap.** Adding 10 to each edge keeps the same tree, since every tree has V − 1 edges. It *can* change shortest paths, since paths have different numbers of edges.

### Maximum flow

**Start here.** Pipes have limits. How much water can go from the source S to the sink T?

```mermaid
flowchart LR
  S((S)) -->|8| A((A))
  S -->|5| B((B))
  A -->|3| B
  A -->|4| T((T))
  B -->|7| T
```

**Ford-Fulkerson.** Find a path with spare capacity, push as much as its narrowest edge allows, and repeat. The *residual graph* also has backward edges, so that an earlier choice can be undone.

| Path | Push | Total |
|---|---|---|
| S → A → T | 4 | 4 |
| S → B → T | 5 | 9 |
| S → A → B → T | 2 | **11** |

> **Max-flow min-cut theorem:** the largest flow = the smallest capacity of a cut between S and T.

The cut {S, A, B} against {T} has capacity 4 + 7 = 11, so 11 is the maximum.

- Count only edges **from the S side to the T side** of a cut.
- **Edmonds-Karp** picks the path with the fewest edges (BFS): O(VE²). Ford-Fulkerson is O(E × flow) for whole-number capacities.
- **Bipartite matching:** add S before the workers and T after the jobs, all capacities 1. The maximum flow is the largest matching.

### Expert notes

- Dijkstra with a Fibonacci heap is O(E + V log V).
- **A\*** adds an estimate of the remaining distance to Dijkstra. See Unit 10.
- The second-best spanning tree differs from the best one by exactly one swap of edges.

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

1. How many edges can an undirected graph on 8 vertices have if it has no cycle?
2. Which algorithm finds shortest paths in a weighted DAG in linear time?
3. DFS on a directed graph finds an edge to a vertex that is still on the recursion stack. What does it prove?
4. All edge weights are different. Can the lightest edge be missing from the minimum spanning tree?

<details>
<summary>Show answers</summary>

1. **7** at most.
2. **Relaxation in topological order**.
3. There is a **cycle**; it is a back edge.
4. **No**, by the cut property.

</details>

### Questions

Original practice questions, not previous-year questions.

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

- (A) 8
- (B) 11
- (C) 9
- (D) 6

<details><summary>Show answer</summary>

**(A)** 8

Kruskal: AC 1, BC 2, skip AB (it closes a loop), CD 5. Total 8.

</details>

**Q3.** *Which method.* A graph has some **negative** edges but no negative loop. Which method finds the shortest paths from one start?

- (A) Breadth-first search
- (B) Dijkstra
- (C) Bellman-Ford
- (D) Prim

<details><summary>Show answer</summary>

**(C)** Bellman-Ford

Dijkstra fixes a distance too early when a later edge can be negative.

</details>

**Q4.** *Structures.* Match each method with its helper.

| | List I | | List II |
|---|---|---|---|
| **A** | Breadth-first search | **I** | Queue |
| **B** | Depth-first search | **II** | Disjoint sets (union-find) |
| **C** | Kruskal | **III** | Priority queue |
| **D** | Dijkstra | **IV** | Stack |

Options:

- (A) A-I, B-II, C-III, D-IV
- (B) A-III, B-IV, C-II, D-I
- (C) A-IV, B-I, C-II, D-III
- (D) A-I, B-IV, C-II, D-III

<details><summary>Show answer</summary>

**(D)** A-I, B-IV, C-II, D-III

The helper decides which node or edge comes next.

</details>

**Q5.** *Running times.* Match each method with its time for V nodes and E edges.

| | List I | | List II |
|---|---|---|---|
| **A** | Breadth-first search | **I** | O(E log E) |
| **B** | Bellman-Ford | **II** | O(VE) |
| **C** | Floyd-Warshall | **III** | O(V + E) |
| **D** | Kruskal | **IV** | O(V³) |

Options:

- (A) A-III, B-I, C-IV, D-II
- (B) A-III, B-II, C-IV, D-I
- (C) A-II, B-IV, C-III, D-I
- (D) A-IV, B-II, C-III, D-I

<details><summary>Show answer</summary>

**(B)** A-III, B-II, C-IV, D-I

In Kruskal's method the sorting of the edges takes most of the time.

</details>

**Q6.** *Topological order.* Which statements are true?

- **A.** Only a directed graph without loops has a topological order
- **B.** It can be found with depth-first search
- **C.** It is always unique
- **D.** It takes O(V + E) time

Options:

- (A) A and B only
- (B) A, B and D only
- (C) A and D only
- (D) A, C and D only

<details><summary>Show answer</summary>

**(B)** A, B and D only

If two nodes do not depend on each other, either may come first.

</details>

**Q7.** *Kruskal.* Put the steps in order.

- **A.** Sort the edges by weight
- **B.** Keep it if it closes no loop
- **C.** Take the lightest edge not yet looked at
- **D.** Stop when V − 1 edges are kept

Options:

- (A) A, B, D, C
- (B) A, D, B, C
- (C) A, C, B, D
- (D) A, D, C, B

<details><summary>Show answer</summary>

**(C)** A, C, B, D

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

## Past papers

26 questions on this topic since December 2018. The numbers follow the copies named on the [past papers page](../../previous-papers/README.md); open a session to see the matching sub-topic.

| Session | Question numbers |
|---|---|
| [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) | 92, 93, 94, 95, 98 |
| [December 2024](../../previous-papers/2024.md?id=december-2024) | 46, 71 |
| [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) | 74 |
| [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) | 72, 82 |
| [September 2022](../../previous-papers/2022.md?id=september-2022) | 73, 85 |
| [November 2021](../../previous-papers/2021.md?id=november-2021) | 45, 50 |
| [November 2020](../../previous-papers/2020.md?id=november-2020) | 26, 70, 78, 86 |
| [December 2019](../../previous-papers/2019.md?id=december-2019) | 6, 40, 41 |
| [June 2019](../../previous-papers/2019.md?id=june-2019) | 61, 65, 69 |
| [December 2018](../../previous-papers/2018.md?id=december-2018) | 12, 27 |

### Official papers, 2016 to 2018

These have explained answers on this site.

[December 2016, Paper 2](../../previous-papers/december-2016-paper-2.md)

- Q25: Which statement on algorithms is false?

[November 2017, Paper 2](../../previous-papers/november-2017-paper-2.md)

- Q5: Kruskal's algorithm on a seven-vertex graph.
- Q23: Which is false, with distinct weights?

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q24: Which algorithm solves single-source shortest paths?
- Q81: Ford-Fulkerson with integer capacities.
