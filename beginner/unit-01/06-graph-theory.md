# Graph theory

[Back to Unit 1 lessons](../unit-01.md) · [Detailed notes for this unit](../../paper-2/01-discrete-structures-optimization.md)

*Dots joined by lines, like cities and roads: trees, Euler and Hamilton paths, shortest path, colouring, cut sets*

**In this lesson:** the basics; Kinds of graphs; Euler and Hamilton, side by side; Trees, rooted trees and traversals; Prefix codes and Huffman trees; Shortest path and spanning trees; Cut sets, bridges and connectivity; Planar graphs and colouring; Edge counts for forests and connected graphs; Sufficient conditions for a Hamilton circuit; Edges from degrees, and crossing numbers; Leaves from degrees, and ordering famous graphs.

**Exam weight:** 27 questions in 14 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

A **graph** is dots (**vertices**) joined by lines (**edges**), like cities and roads. The **degree** of a dot is how many lines touch it.

- **Handshaking rule:** the sum of all degrees = 2 × edges, because every line has two ends.
- **Complete graph Kₙ:** every dot joins every other, with n(n−1)/2 edges.
- **Bipartite graph:** dots split into two teams, and lines only go between teams.
- **Tree:** connected with no loops. A tree with n dots has n − 1 edges.

**Euler path** uses every **edge** once, like drawing a shape without lifting the pen. An Euler circuit exists if the graph is connected and every degree is even. With exactly two odd dots there is a path but no circuit. **Hamilton path** visits every **vertex** once.

**Planar graph:** can be drawn with no crossing lines. Euler's formula for a connected one: V − E + F = 2, where F counts the regions, including the outside.

**Colouring:** neighbours need different colours. The fewest colours is the **chromatic number**. Kₙ needs n, a tree with an edge needs 2, and any planar graph needs at most 4.

A **cut set** is a smallest group of edges whose removal splits the graph.

**Worked example.** A connected planar graph has 6 vertices and 9 edges. Regions: F = 2 − 6 + 9 = 5.

**Exam tip.** K₅ and K₃,₃ are the two basic non-planar graphs. A simple planar graph has E ≤ 3V − 6.

**Quick check.** Can a graph have exactly three vertices of odd degree?

<details>
<summary>Show the answer</summary>

No. The degrees must add up to an even number, so the count of odd vertices is always even.

</details>

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q28; [November 2021](../../previous-papers/sessions/november-2021.md) Q46; [June 2026](../../previous-papers/sessions/june-2026.md) Q58, Q114.

## Kinds of graphs

- **Simple graph:** no loops and at most one line between two dots.
- **Multigraph:** several lines may join the same two dots.
- **Directed graph:** lines have arrows. **In-degree** counts arrows coming in, **out-degree** arrows going out. The two totals are equal.
- **Weighted graph:** each line has a number, such as distance or cost.
- **Regular graph:** every dot has the same degree.
- **Isomorphic graphs:** the same graph drawn differently. Their dots, lines and degrees must match, but matching these is not always enough.

A simple graph on n labelled dots can be made in 2^(n(n−1)/2) ways, since each possible line is in or out. For n = 3 that is 8.

**Asked in:** [December 2019](../../previous-papers/sessions/december-2019.md) Q36.

## Euler and Hamilton, side by side

| | Euler | Hamilton |
|---|---|---|
| Uses once | Every edge | Every vertex |
| Circuit exists if | Connected, all degrees even | No simple exact test |
| Path only if | Exactly two odd degrees | No simple exact test |

**Dirac's rule:** a simple graph with n ≥ 3 dots, each of degree at least n/2, has a Hamilton circuit. The reverse need not hold: a 6-dot ring has a Hamilton circuit with degree only 2.

**Worked example.** K₅: each degree is 4, which is even, so it has an Euler circuit. K₄: each degree is 3, and there are four odd dots, so it has no Euler path.

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q5.

## Trees, rooted trees and traversals

A **rooted tree** has a starting dot. The **level** of a dot is its distance from the root. In a **full binary tree** every inner dot has exactly two children; with i inner dots there are i + 1 leaves.

```mermaid
flowchart TD
  A --> B
  A --> C
  B --> D
  B --> E
```

- Preorder (root first): A B D E C
- Inorder (root in the middle): D B E A C
- Postorder (root last): D E B C A

**Cayley's formula:** n labelled dots can form nⁿ⁻² different trees. For 4 dots: 4² = 16.

## Prefix codes and Huffman trees

In a **prefix code** no code begins another code, so a message can be read without gaps. {0, 10, 11} is a prefix code. {0, 01} is not, because 0 begins 01.

On a tree, put letters only at the leaves. Left is 0 and right is 1. **Huffman's method** joins the two rarest letters again and again, which gives short codes to common letters.

**Worked example.** Frequencies a 45, b 25, c 20, d 10. Join d + c = 30, then b + 30 = 55, then a + 55 = 100. Lengths: a 1, b 2, c 3, d 3. Average = 0.45 + 0.5 + 0.6 + 0.3 = **1.85 bits**.

**Asked in:** [June 2025](../../previous-papers/sessions/june-2025.md) Q86.

## Shortest path and spanning trees

A **spanning tree** keeps all the dots and just enough lines to stay connected. The complete graph K₄ has 16 of them. The **minimum** spanning tree has the least total weight.

The **shortest path** between two dots is a different question: the best route between two places need not lie on the minimum spanning tree. The step-by-step methods (Dijkstra, Prim, Kruskal) are taught in [graph algorithms](../unit-07/07-graph-algorithms.md).

**Asked in:** [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q28.

## Cut sets, bridges and connectivity

A **bridge** is a single line whose removal splits the graph. A **cut vertex** is a dot whose removal does so. In a tree every line is a bridge.

A **cut set** is a set of lines that splits the graph, where no smaller part of it would. **Edge connectivity** is the size of the smallest cut set. It is never more than the smallest degree, because you can always cut off one dot by removing its own lines.

## Planar graphs and colouring

Euler's formula V − E + F = 2 works for connected planar graphs. From it come two quick tests for simple graphs with at least 3 dots:

- E ≤ 3V − 6
- If there are no triangles, E ≤ 2V − 4

**Worked example.** K₅ has V = 5 and E = 10. The limit is 9, so it is not planar. K₃,₃ has V = 6, E = 9 and no triangles. The limit is 8, so it is not planar.

**Kuratowski:** a graph is non-planar exactly when it contains a stretched copy of K₅ or K₃,₃.

**Colouring uses:** exam timetables. Subjects sharing a student get different slots. A ring with an even number of dots needs 2 colours, and with an odd number it needs 3.

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q4; [November 2020](../../previous-papers/sessions/november-2020.md) Q53; [November 2021](../../previous-papers/sessions/november-2021.md) Q27; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q66; [December 2024](../../previous-papers/sessions/december-2024.md) Q69; [June 2026](../../previous-papers/sessions/june-2026.md) Q59.

## Edge counts for forests and connected graphs

- A connected graph with n dots has at least **n − 1** edges.
- A forest with n dots and k separate trees has **n − k** edges.
- A simple graph with n dots and k parts has at most (n − k)(n − k + 1)/2 edges.
- If a simple graph has more than (n − 1)(n − 2)/2 edges, it must be connected.
- A tree with at least 2 dots has at least 2 leaves.

**Worked example.** 10 dots and 3 trees: 7 edges.

**Asked in:** [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q41.

## Sufficient conditions for a Hamilton circuit

| Name | Condition for a simple graph with n ≥ 3 dots |
|---|---|
| Dirac | Every degree ≥ n/2 |
| Ore | deg(u) + deg(v) ≥ n for every pair not joined |
| Edge count | At least (n − 1)(n − 2)/2 + 2 edges |

Each one guarantees a circuit, but none is **necessary**: a ring of 5 dots has a Hamilton circuit and fails all three.

**Number of Hamilton circuits in Kₙ:** (n − 1)!/2. For K₅ it is 12. **Perfect matching:** pairs that use every dot. K₂ₙ has (2n)!/(2ⁿ n!). For 4 dots: 3.

**Asked in:** [December 2016](../../previous-papers/december-2016-paper-2.md) Q5; [December 2018](../../previous-papers/sessions/december-2018.md) Q20; [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q34.

## Edges from degrees, and crossing numbers

If n dots each have degree d, the number of lines is **nd/2**. Example: 8 dots of degree 5: 20 lines.

**Crossing number:** the fewest crossings when a graph is drawn on paper. Planar graphs have 0.

| Graph | Crossings |
|---|---|
| K₅ | 1 |
| K₆ | 3 |
| K₇ | 9 |
| K₃,₃ | 1 |
| K₄,₄ | 4 |
| K₅,₅ | 16 |

For Kₘ,ₙ (small cases) it is ⌊m/2⌋⌊(m−1)/2⌋⌊n/2⌋⌊(n−1)/2⌋.

**Ways to describe a tree:** connected with no loop; connected with n − 1 lines; no loop and n − 1 lines; connected, but any removal breaks it. All mean the same.

**Asked in:** [December 2023](../../previous-papers/sessions/december-2023.md) Q58; [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q78; [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q57; [June 2026](../../previous-papers/sessions/june-2026.md) Q58, Q105.

## Leaves from degrees, and ordering famous graphs

In a tree the degrees add up to 2(V − 1).

**Worked example.** 3 dots of degree 3, 2 dots of degree 2, L leaves: 9 + 4 + L = 2(5 + L − 1), so L = **5**.

| Graph | Lines | For n = 4 |
|---|---|---|
| Cycle Cₙ | n | 4 |
| Complete Kₙ | n(n − 1)/2 | 6 |
| Wheel Wₙ | 2n | 8 |
| Complete bipartite Kₙ,ₙ | n² | 16 |
| Cube Qₙ | n × 2ⁿ⁻¹ | 32 |

The order of Kₙ and Wₙ changes with n: they are equal at n = 5. A wheel is regular only when n = 3 (it is K₄).

**With k separate parts,** a simple graph has at least n − k lines and at most (n − k)(n − k + 1)/2.

**The handshake puzzle:** 3 couples meet, nobody greets their own partner, and one man hears 5 different answers from the others. The answers must be 0, 1, 2, 3, 4. The person with 4 is married to the one with 0, 3 goes with 1, so his partner shook **2** hands.

**Asked in:** [December 2019](../../previous-papers/sessions/december-2019.md) Q7; [November 2021](../../previous-papers/sessions/november-2021.md) Q26; [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q76; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q3; [December 2024](../../previous-papers/sessions/december-2024.md) Q58.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[December 2016, Paper 2](../../previous-papers/december-2016-paper-2.md)

- Q5: Conditions on a Hamiltonian graph.

---

[Previous: Group theory](../unit-01/05-group-theory.md) · [Next: Boolean algebra](../unit-01/07-boolean-algebra.md)
