# Graph theory

[Back to Unit 1](../01-discrete-structures-optimization.md)

**Syllabus covered:** simple graph; multigraph; weighted graph; paths and circuits; shortest paths; Eulerian and Hamiltonian paths and circuits; planar graph; colouring; bipartite graphs; trees and rooted trees; prefix codes; tree traversals; spanning trees and cut-sets.

## Basic terms

**Start here.** A graph is a set of points (*vertices*) and the links between them (*edges*). Cities and roads, or services and the calls between them, are graphs.

| Kind | Parallel edges | Loops | Extra |
|---|---|---|---|
| Simple | No | No | – |
| Multigraph | Yes | No (some books allow them) | – |
| Pseudograph | Yes | Yes | – |
| Weighted | – | – | Each edge has a number |
| Directed | – | – | Each edge has a direction |

- **Degree** = number of edge ends at a vertex. A loop counts as 2.
- **Handshaking lemma:** the sum of degrees = 2E. So the number of odd-degree vertices is **even**.
- In a directed graph, the sum of in-degrees = the sum of out-degrees = E.

| Graph | Vertices | Edges |
|---|---|---|
| Complete Kₙ | n | n(n − 1)/2 |
| Complete bipartite Kₘ,ₙ | m + n | mn |
| Cycle Cₙ | n | n |
| Wheel (hub and rim of n) | n + 1 | 2n |
| Hypercube Qₙ | 2ⁿ | n·2ⁿ⁻¹ |

There are 2^(n(n − 1)/2) labelled simple graphs on n vertices.

**Degree sequence test (Havel-Hakimi).** Remove the largest degree d and subtract 1 from the next d numbers. Repeat. 3, 3, 2, 2, 2 → 2, 1, 1, 2 → sort 2, 2, 1, 1 → 1, 0, 1 → sort 1, 1, 0 → 0, 0. All zeros, so it is a **valid** simple graph.

## Paths, circuits and connection

| Term | Vertices may repeat | Edges may repeat |
|---|---|---|
| Walk | Yes | Yes |
| Trail | Yes | No |
| Path | No | No |
| Circuit | Yes, closed | No |
| Cycle | Only the first = the last | No |

- **Cut vertex** or **bridge:** removing it disconnects the graph.
- Vertex connectivity ≤ edge connectivity ≤ minimum degree.
- A simple graph with n vertices and k components has at most (n − k)(n − k + 1)/2 edges. So more than (n − 1)(n − 2)/2 edges forces a **connected** graph.
- In Aᵏ (the adjacency matrix to the power k), entry (i, j) counts the **walks** of length k.

## Shortest paths

**Dijkstra's idea.** Always settle the nearest unsettled vertex, then try to improve its neighbours. It needs weights that are not negative.

```mermaid
flowchart LR
  A((A)) ---|4| B((B))
  A ---|2| C((C))
  C ---|1| B
  B ---|5| D((D))
  C ---|8| D
  D ---|3| E((E))
```

| Settled | A | B | C | D | E |
|---|---|---|---|---|---|
| Start | 0 | ∞ | ∞ | ∞ | ∞ |
| A | 0 | 4 | 2 | ∞ | ∞ |
| C | 0 | **3** | 2 | 10 | ∞ |
| B | 0 | 3 | 2 | **8** | ∞ |
| D | 0 | 3 | 2 | 8 | 11 |

The shortest path from A to E is A, C, B, D, E with length **11**. The direct edge A to B (4) loses to A, C, B (3). Unit 7 covers Bellman-Ford and Floyd-Warshall.

## Eulerian and Hamiltonian

**Start here.** Euler = every **edge** once (a postman). Hamilton = every **vertex** once (a delivery van).

| | Euler | Hamilton |
|---|---|---|
| Visits once | Every edge | Every vertex |
| Circuit exists if | Connected and **all** degrees even | No simple exact test |
| Open path exists if | Exactly **two** odd vertices, which are the ends | – |
| Difficulty | Easy, O(E) | NP-complete |

- **Directed Euler circuit:** connected, and in-degree = out-degree at each vertex.
- **Dirac:** n ≥ 3 and every degree ≥ n/2 is *enough* for a Hamiltonian circuit. **Ore:** deg u + deg v ≥ n for each non-adjacent pair is enough. Neither is necessary: C₆ has a circuit but fails both.
- Kₙ has (n − 1)!/2 different Hamiltonian circuits for n ≥ 3. It has an Euler circuit if n is **odd**.
- Kₘ,ₙ has a Hamiltonian circuit if and only if m = n ≥ 2.

## Bipartite graphs

The vertices split into two groups, and edges only go *between* the groups. Workers and jobs are an example.

```mermaid
flowchart LR
  W1[Asha] --- J1[Testing]
  W1 --- J2[Design]
  W2[Ravi] --- J2
  W3[Meena] --- J2
  W3 --- J3[Coding]
```

- A graph is bipartite **if and only if it has no odd cycle**. It is the same as being 2-colourable. All trees are bipartite.
- Most edges on n vertices: ⌊n²/4⌋.
- **Hall's theorem:** every worker can get a separate job if and only if every group of k workers together knows at least k jobs.

## Planar graphs

**Start here.** A graph is planar if it *can* be drawn with no crossing edges. One messy drawing proves nothing.

![K4 drawn with a crossing and again without one](../../assets/diagrams/k4-planar.svg)

> **Euler's formula** for a connected planar graph: V − E + F = 2, where F includes the outer region.

- With k components: V − E + F = k + 1.
- Simple planar with V ≥ 3: **E ≤ 3V − 6**. With no triangles: **E ≤ 2V − 4**.
- K₅ has 10 edges but 3·5 − 6 = 9. K₃,₃ has 9 but 2·6 − 4 = 8. So neither is planar.
- **Kuratowski:** a graph is planar if and only if it has no subdivision of K₅ or K₃,₃.

**Trap.** E ≤ 3V − 6 can only *disprove* planarity. K₃,₃ passes it (9 ≤ 12) and still is not planar.

**Dual graph:** one vertex for each region, one edge across each edge. Faces and vertices swap; E stays the same.

## Colouring

Adjacent vertices need different colours. The smallest number is the **chromatic number** χ. Exam timetables use this: subjects that share students need different slots.

| Graph | χ |
|---|---|
| No edges | 1 |
| Bipartite with an edge | 2 |
| Cycle, even / odd | 2 / 3 |
| Kₙ | n |
| Wheel, even / odd rim | 3 / 4 |
| Planar | ≤ 4 |

- **Bounds:** largest clique ≤ χ ≤ maximum degree + 1. **Brooks:** χ ≤ maximum degree for a connected graph that is not complete or an odd cycle.
- **Chromatic polynomial** (number of ways with k colours): a tree k(k − 1)ⁿ⁻¹; Kₙ k(k − 1)…(k − n + 1); a cycle (k − 1)ⁿ + (−1)ⁿ(k − 1).
- **Edge colouring (Vizing):** maximum degree or maximum degree + 1.

## Trees

A tree is connected and has no cycle. For a graph with n vertices these say the same thing:

- connected with n − 1 edges;
- no cycle and n − 1 edges;
- exactly one path between any two vertices.

**Rooted m-ary tree.** In a *full* m-ary tree with i internal vertices: n = mi + 1 and leaves = (m − 1)i + 1. A knockout with 64 players is a full binary tree with 64 leaves, so it has **63** matches.

**Traversals**

```mermaid
flowchart TD
  A((−)) --> B((×))
  A --> C((d))
  B --> D((+))
  B --> E((c))
  D --> F((a))
  D --> G((b))
```

| Order | Rule | Result |
|---|---|---|
| Preorder (prefix) | Root, left, right | − × + a b c d |
| Inorder (infix) | Left, root, right | ((a + b) × c) − d |
| Postorder (postfix) | Left, right, root | a b + c × d − |

## Prefix codes and Huffman

**Start here.** Give short codes to common letters. In a *prefix code* no code is the start of another, so no separator is needed.

**Worked example.** Frequencies a 5, b 3, c 2, d 1. Join the two smallest each time: d + c = 3, then b + 3 = 6, then a + 6 = 11.

```mermaid
flowchart TD
  R((11)) -->|0| A["a : 5"]
  R -->|1| X((6))
  X -->|0| B["b : 3"]
  X -->|1| Y((3))
  Y -->|0| C["c : 2"]
  Y -->|1| D["d : 1"]
```

Codes: a = 0, b = 10, c = 110, d = 111. Total bits = 5 + 6 + 6 + 3 = **20**, which is also 3 + 6 + 11. Two-bit fixed codes need 22.

**Kraft:** a binary prefix code with lengths l₁, l₂, … exists if and only if Σ 2^(−lᵢ) ≤ 1.

## Spanning trees and cut-sets

A **spanning tree** joins all vertices with n − 1 edges. A *minimum* one has the least total weight.

**Kruskal on the graph of the shortest-path section:** take 1 (B–C), 2 (A–C), 3 (D–E). Skip 4 (A–B), which makes a cycle. Take 5 (B–D). Total = **11**.

- **Cayley:** Kₙ has nⁿ⁻² labelled spanning trees. K₄ has **16**. Kₘ,ₙ has mⁿ⁻¹·nᵐ⁻¹.
- **Kirchhoff:** any cofactor of (degree matrix − adjacency matrix) counts the spanning trees.
- **Trap.** A minimum spanning tree does not give shortest paths.

A **cut-set** is a *smallest possible* set of edges whose removal disconnects the graph: no part of it does the job alone.

- Every cut-set shares at least one edge with every spanning tree.
- A cut-set and a cycle share an **even** number of edges.
- For a spanning tree: n − 1 *fundamental cut-sets* (one for each tree edge) and E − n + 1 *fundamental cycles* (one for each other edge).

## Expert note

- **Isomorphism:** equal V, E and degree sequence are *necessary*, not enough. C₆ and two separate triangles agree on all three.
- A graph is **self-complementary** only if n mod 4 is 0 or 1.
- **König:** in a bipartite graph, maximum matching = minimum vertex cover.

## Check yourself

1. A simple graph has 9 edges and every vertex has degree 3. How many vertices are there?
2. A connected planar graph has 10 vertices and 15 edges. How many regions are there?
3. Does K₄ have an Euler circuit?
4. How many labelled spanning trees does K₅ have?
5. A full binary tree has 20 internal vertices. How many leaves does it have?

<details>
<summary>Show answers</summary>

1. **6**. 18/3.
2. **7**. 2 − 10 + 15.
3. **No**. Each vertex has degree 3, which is odd.
4. **125**. 5³.
5. **21**.

</details>
