# Lower bounds and complexity theory

[Back to Unit 7](../07-data-structures-algorithms.md)

**Syllabus covered:** comparison trees; lower bounds through reductions; P and NP; NP-completeness and reducibility.

## Lower bound theory

**Start here.** An algorithm shows that a problem is *not harder* than something. A lower bound shows that **no** algorithm can do better. When the two meet, the algorithm is optimal.

### Comparison trees

Each comparison has two results, so an algorithm is a binary tree. Each possible answer needs a leaf.

```mermaid
flowchart TD
  A{"a < b?"} -->|Yes| B{"b < c?"}
  A -->|No| C{"a < c?"}
  B -->|Yes| D["a b c"]
  B -->|No| E{"a < c?"}
  E -->|Yes| F["a c b"]
  E -->|No| G["c a b"]
  C -->|Yes| H["b a c"]
  C -->|No| I{"b < c?"}
  I -->|Yes| J["b c a"]
  I -->|No| K["c b a"]
```

Sorting 3 items has 3! = 6 answers, so the height is at least ⌈log₂ 6⌉ = **3**.

| Problem | Answers | Bound |
|---|---|---|
| Sort n items | n! | ⌈log₂ n!⌉ = Ω(n log n) |
| Search a sorted list | n + 1 | ⌈log₂(n + 1)⌉ |
| Merge two lists of n | C(2n, n) | about 2n; exactly 2n − 1 |
| Find the maximum | – | n − 1, since every other item must lose once |

**Trap.** Counting and radix sort do not break the bound. They do not work by *comparing* items.

### Lower bounds by reduction

If a hard problem A can be solved with the help of B plus little extra work, then B is at least as hard.

**Example.** To sort x₁, …, xₙ, make points (xᵢ, xᵢ²) on a parabola and find their convex hull. Reading round the hull gives the sorted order. So the convex hull needs **Ω(n log n)**. Element uniqueness and closest pair have the same bound.

## P and NP

**Start here.** A sudoku can be hard to solve but is quick to check. **P** = quick to *solve*. **NP** = a "yes" is quick to *check* if someone gives you the solution.

| Class | Meaning |
|---|---|
| P | Solved in polynomial time |
| NP | A yes-answer has a proof that is checked in polynomial time |
| co-NP | A no-answer has such a proof |
| NP-hard | At least as hard as everything in NP |
| NP-complete | In NP **and** NP-hard |

The picture if P ≠ NP, as most people believe:

```mermaid
flowchart LR
  subgraph NP
    P["P: shortest path, MST, 2-SAT"]
    C["NP-complete: SAT, clique, TSP decision"]
  end
  C --- H["NP-hard outside NP: halting problem"]
```

- P ⊆ NP and P ⊆ co-NP are **proved**. P = NP is an **open** question.
- If *one* NP-complete problem is in P, then P = NP.
- NP means *nondeterministic polynomial*, not "non-polynomial".

## Reductions

A ≤ₚ B: turn any case of A into a case of B in polynomial time, with the same yes/no answer. So **B is at least as hard as A**.

| Known | Conclusion |
|---|---|
| A ≤ₚ B and B in P | A in P |
| A ≤ₚ B and A NP-hard | B NP-hard |
| A ≤ₚ B and B NP-hard | **Nothing** about A |

**To prove X NP-complete:** (1) show X is in NP; (2) reduce a *known* NP-complete problem **to X**. The wrong direction is the most common mistake.

```mermaid
flowchart LR
  S["SAT (Cook-Levin)"] --> T[3-SAT]
  T --> C[Clique]
  C --> V[Vertex cover]
  V --> H[Hamiltonian cycle]
  H --> TSP
  T --> SS[Subset sum]
  T --> G[3-colouring]
```

**Worked reduction: independent set and vertex cover.** In a graph, S is *independent* if no edge joins two of its members. Then every edge has an end outside S, so V − S is a *vertex cover*. The reverse also holds. So a graph with 10 vertices has an independent set of size 4 if and only if it has a vertex cover of size **6**.

**Clique.** A clique in G is an independent set in the complement of G.

## Near neighbours

Small changes jump the border:

| In P | NP-complete |
|---|---|
| 2-SAT | 3-SAT |
| 2-colouring | 3-colouring |
| Euler circuit | Hamiltonian cycle |
| Shortest path | Longest simple path |
| Fractional knapsack | 0/1 knapsack |
| Minimum spanning tree | Travelling salesman |
| Linear programming | Integer programming |
| 2-D matching | 3-D matching |

## What to do with a hard problem

Use small inputs, special cases, approximation, heuristics, randomisation or branch and bound.

**Expert note**

- **Weakly** NP-complete problems (knapsack, subset sum) have pseudo-polynomial algorithms. **Strongly** NP-complete ones (TSP, 3-partition, bin packing) do not, unless P = NP.
- If P ≠ NP, there are problems in NP that are neither in P nor NP-complete (Ladner). Factoring and graph isomorphism are candidates.
- P ⊆ NP ⊆ PSPACE = NPSPACE ⊆ EXPTIME.

## Check yourself

1. What is the least worst-case number of comparisons that the tree argument gives for sorting 5 items?
2. A is NP-complete, and A ≤ₚ B. B is in NP. What is B?
3. A graph has 12 vertices and its smallest vertex cover has 7. How large is its largest independent set?
4. Is every problem in P also in co-NP?

<details>
<summary>Show answers</summary>

1. **7**. log₂ 120 = 6.9.
2. **NP-complete**.
3. **5**.
4. **Yes**. P is closed under complement.

</details>
