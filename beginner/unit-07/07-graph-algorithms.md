# Graph algorithms

[Back to Unit 7 lessons](../unit-07.md) · [Detailed notes for this unit](../../paper-2/07-data-structures-algorithms.md)

*BFS, DFS, Dijkstra, Bellman-Ford, spanning trees, maximum flow*

**In this lesson:** the basics; BFS and DFS, worked; Topological sort; Dijkstra, worked with a table; Bellman-Ford and Floyd-Warshall; Prim and Kruskal, worked; Maximum flow, worked; True or false facts about spanning trees; Graph methods by speed and use; What DFS and BFS trees look like.

**Exam weight:** 31 questions in 13 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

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

**Asked in:** [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q72; [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q74; [December 2024](../../previous-papers/sessions/december-2024.md) Q46.

## BFS and DFS, worked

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

**Asked in:** [November 2020](../../previous-papers/sessions/november-2020.md) Q26; [November 2021](../../previous-papers/sessions/november-2021.md) Q45; [September 2022](../../previous-papers/sessions/september-2022.md) Q73; [December 2024](../../previous-papers/sessions/december-2024.md) Q71.

## Topological sort

Order tasks so that each comes after those it needs. It is possible only without loops (**DAG**).

**Worked example.** Edges: A→C, B→C, C→D. Repeatedly take a task with no arrows coming in (**Kahn**): A, B, C, D or B, A, C, D. There are 2 orders.

**Strongly connected components:** groups in which everyone can reach everyone. Found by **Kosaraju** (two DFS runs) or **Tarjan** (one).

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q27; [June 2019](../../previous-papers/sessions/june-2019.md) Q65; [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q94.

## Dijkstra, worked with a table

Edges: S–A 4, S–B 1, B–A 2, A–C 5, B–C 8.

| Fixed | S | A | B | C |
|---|---|---|---|---|
| S | 0 | 4 | 1 | ∞ |
| B | | 3 | 1 | 9 |
| A | | 3 | | 8 |
| C | | | | 8 |

Shortest: B 1, A 3 (through B), C 8 (S-B-A-C). With a binary heap: O((V + E) log V).

**Why not negative edges?** Once a dot is fixed, Dijkstra never looks again. A later negative edge might have made it shorter.

**Asked in:** [December 2019](../../previous-papers/sessions/december-2019.md) Q40, Q41.

## Bellman-Ford and Floyd-Warshall

**Bellman-Ford:** go through all the edges V − 1 times and improve distances. If a further round still improves something, there is a **negative loop**.

**Floyd-Warshall:** for each middle dot k, check whether going through k is shorter: d[i][j] = min(d[i][j], d[i][k] + d[k][j]). Three nested loops: O(V³).

## Prim and Kruskal, worked

Edges: A–B 1, B–C 4, A–C 3, C–D 2, B–D 5.

- **Kruskal** (cheapest first): A–B 1, C–D 2, A–C 3. Total **6**.
- **Prim** from A: A–B 1, A–C 3, C–D 2. Total **6**.

**Cut property:** the cheapest edge across any division of the dots belongs to some minimum spanning tree.

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q12; [December 2019](../../previous-papers/sessions/december-2019.md) Q6; [November 2020](../../previous-papers/sessions/november-2020.md) Q78; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q82.

## Maximum flow, worked

Edges with limits: S→A 10, S→B 5, A→B 4, A→T 6, B→T 9.

1. S→A→T: 6.
2. S→B→T: 5.
3. S→A→B→T: 4 (A has 4 left, A→B 4, B→T 4 left).

Total **15**. The cut {A→T, B→T} has limit 6 + 9 = 15, equal to the flow, so it is the maximum.

**Edmonds-Karp** finds the path by BFS: O(VE²). **Use:** matching workers to jobs in a bipartite graph.

## True or false facts about spanning trees

With all weights different:

- The minimum spanning tree is **unique**.
- The **smallest** edge is always in it. So is the second smallest (in a simple graph).
- The **largest** edge is usually left out, but it must be in if it is a **bridge**.
- The largest edge of any loop is never in it.

**BFS** also finds connected components and tests whether a graph is bipartite. **DFS** finds loops, bridges and a topological order.

**Flow facts:** if all capacities are whole numbers, Ford-Fulkerson stops and gives a whole-number flow, in at most E × f steps. With irrational capacities it may never stop.

**Asked in:** [December 2016](../../previous-papers/december-2016-paper-2.md) Q25; [November 2017](../../previous-papers/november-2017-paper-2.md) Q5, Q23; [July 2018](../../previous-papers/july-2018-paper-2.md) Q24, Q81.

## Graph methods by speed and use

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

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q61, Q69; [November 2020](../../previous-papers/sessions/november-2020.md) Q70; [November 2021](../../previous-papers/sessions/november-2021.md) Q50; [September 2022](../../previous-papers/sessions/september-2022.md) Q85; [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q92, Q93, Q94, Q95, Q98.

## What DFS and BFS trees look like

In an **undirected** graph:

- A DFS tree leaves only **back** edges. There are no cross edges.
- In a BFS tree, the ends of any edge are on the same level or on neighbouring levels: the difference is 0 or 1.

**Best-first search** always opens the node that looks nearest to the goal. **Prim's order:** always add the cheapest line that leaves the tree so far.

**Asked in:** [November 2020](../../previous-papers/sessions/november-2020.md) Q78, Q86; [November 2021](../../previous-papers/sessions/november-2021.md) Q45; [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q82.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[December 2016, Paper 2](../../previous-papers/december-2016-paper-2.md)

- Q25: Which statement on algorithms is false?

[November 2017, Paper 2](../../previous-papers/november-2017-paper-2.md)

- Q5: Kruskal's algorithm on a seven-vertex graph.
- Q23: Which is false, with distinct weights?

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q24: Which algorithm solves single-source shortest paths?
- Q81: Ford-Fulkerson with integer capacities.

## Practise this lesson

[8 original questions with answers](../../practice/most-asked/07-graph-algorithms.md), in the style of the exam.

---

[Previous: Design techniques](../unit-07/06-design-techniques.md) · [Next: Complexity theory](../unit-07/08-complexity-theory.md)
