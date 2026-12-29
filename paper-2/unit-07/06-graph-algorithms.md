# Graph algorithms

[Back to Unit 7](../07-data-structures-algorithms.md)

**Syllabus covered:** graphs as data structures; breadth-first search; depth-first search; shortest paths; maximum flow; minimum spanning trees.

## Storing a graph

| | Matrix | Adjacency list |
|---|---|---|
| Space | V² | V + E |
| Is there an edge u–v? | O(1) | O(degree) |
| Visit all neighbours | O(V) | O(degree) |
| Best for | Dense graphs | Sparse graphs |

## BFS and DFS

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

## Shortest paths

```mermaid
flowchart TD
  Q{Weights?} -->|All equal| B["BFS: V + E"]
  Q -->|No negative| D["Dijkstra: (V + E) log V"]
  Q -->|Some negative| F["Bellman-Ford: VE"]
  Q -->|No cycles| T["Topological order: V + E"]
  Q -->|All pairs| W["Floyd-Warshall: V³"]
```

**Relaxation** is the shared step: if d[u] + w(u, v) < d[v], replace d[v].

**Dijkstra** is worked out in [graph theory](../unit-01/05-graph-theory.md). **Why it fails with negative edges:** take S → A = 2, S → B = 5, B → A = −4. It settles A at 2, but the true distance is **1**.

**Bellman-Ford.** Relax every edge V − 1 times. A shortest path has at most V − 1 edges, so this is enough. If anything still improves in one more round, there is a **negative cycle**.

**Floyd-Warshall.** Allow vertices 1, 2, …, k as stops, one more each time:

> d[i, j] = min(d[i, j], d[i, k] + d[k, j])

k must be the **outer** loop. A negative number on the diagonal at the end shows a negative cycle.

**Johnson** makes the weights non-negative with one Bellman-Ford, then runs Dijkstra from every vertex. It is good for sparse graphs.

## Minimum spanning trees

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

## Maximum flow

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

## Expert note

- Dijkstra with a Fibonacci heap is O(E + V log V).
- **A\*** adds an estimate of the remaining distance to Dijkstra. See Unit 10.
- The second-best spanning tree differs from the best one by exactly one swap of edges.

## Check yourself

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
