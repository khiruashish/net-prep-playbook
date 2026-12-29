# Algorithm design techniques

[Back to Unit 7](../07-data-structures-algorithms.md)

**Syllabus covered:** divide and conquer; dynamic programming; greedy algorithms; backtracking; branch and bound.

## Choosing a technique

```mermaid
flowchart TD
  A[Problem splits into smaller copies] --> B{Do the parts repeat?}
  B -->|No| C[Divide and conquer]
  B -->|Yes| D{Is the best local choice always safe?}
  D -->|Yes, proved| E[Greedy]
  D -->|No| F[Dynamic programming]
  G[Search among many combinations] --> H{Any solution, or the best?}
  H -->|Any or all| I[Backtracking]
  H -->|Best| J[Branch and bound]
```

## Divide and conquer

**Start here.** To sort 1,000 papers, give 500 each to two people, then merge the piles. Split, solve, combine.

| Algorithm | Recurrence | Time |
|---|---|---|
| Binary search | T(n/2) + 1 | log n |
| Merge sort | 2T(n/2) + n | n log n |
| Closest pair of points | 2T(n/2) + n | n log n |
| Karatsuba | 3T(n/2) + n | n^1.585 |
| Strassen | 7T(n/2) + n² | n^2.807 |

**Karatsuba's trick.** (10a + b)(10c + d) needs ac, bd and ad + bc. But ad + bc = (a + b)(c + d) − ac − bd, so **three** products are enough. For 23 × 14: ac = 2, bd = 12, (5)(5) − 2 − 12 = 11. Answer 200 + 110 + 12 = **322**.

## Greedy

**Start here.** Take the best-looking option now and never look back. It is fast, but right only for some problems.

Two properties are needed: the **greedy choice** is safe, and there is **optimal substructure**.

**Activity selection.** Choose the most meetings for one room. Sort by **finish time**; take each meeting that starts after the last one ends.

| Meeting | Start–finish | Take? |
|---|---|---|
| A | 1–3 | Yes |
| B | 2–5 | No, overlaps A |
| C | 4–7 | Yes |
| D | 6–8 | No, overlaps C |
| E | 8–10 | Yes |

Answer: **3**. Sorting by start time or by shortest length can fail.

**Fractional knapsack:** sort by value ÷ weight; take whole items, then a part of the next.

**Job sequencing with deadlines:** sort by profit; put each job in the *latest* free slot before its deadline.

**Greedy fails** for coins 1, 3, 4 and amount 6. Greedy gives 4 + 1 + 1 (3 coins). The best is 3 + 3 (**2 coins**).

## Dynamic programming

**Start here.** If you must answer the same small question many times, write the answer down. Naive Fibonacci takes about 1.6ⁿ calls; with a table it takes n.

**Steps:** define the state in words, write the recurrence, set the base cases, choose the order, then trace back the choices.

| Style | How |
|---|---|
| Memoisation (top-down) | Recursion with a cache |
| Tabulation (bottom-up) | Fill a table in order |

### 0/1 knapsack

Capacity 5; items (weight, value): (2, 3), (3, 4), (4, 5).

> V[i, w] = max(V[i − 1, w], vᵢ + V[i − 1, w − wᵢ])

| Items used \ w | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| None | 0 | 0 | 0 | 0 | 0 | 0 |
| First | 0 | 0 | 3 | 3 | 3 | 3 |
| First two | 0 | 0 | 3 | 4 | 4 | 7 |
| All three | 0 | 0 | 3 | 4 | 5 | **7** |

The best is 7, with the first two items. Time O(nW) is *pseudo-polynomial*: W needs only log W bits, so the time is exponential in the input length.

### Longest common subsequence

If the last letters match, 1 + the diagonal. If not, the larger of up and left. For ABCB and BDCB:

| | – | B | D | C | B |
|---|---|---|---|---|---|
| – | 0 | 0 | 0 | 0 | 0 |
| A | 0 | 0 | 0 | 0 | 0 |
| B | 0 | 1 | 1 | 1 | 1 |
| C | 0 | 1 | 1 | 2 | 2 |
| B | 0 | 1 | 1 | 2 | **3** |

The answer is BCB, length **3**. A *subsequence* may skip letters; a *substring* may not.

### Matrix chain multiplication

A p × q matrix times a q × r matrix costs pqr. Brackets change the cost, not the result.

> m[i, j] = min over k of m[i, k] + m[k + 1, j] + pᵢ₋₁·pₖ·pⱼ

Sizes 5 × 4, 4 × 6, 6 × 2: (A₁A₂)A₃ = 120 + 60 = 180. A₁(A₂A₃) = 48 + 40 = **88**.

### Others to know

| Problem | Time |
|---|---|
| Edit distance | O(mn) |
| Optimal binary search tree | O(n³), O(n²) with Knuth's idea |
| Coin change | O(n × amount) |
| Travelling salesman (Held-Karp) | O(n²·2ⁿ) |
| Floyd-Warshall | O(V³) |

**Trap.** *Longest simple path* has no optimal substructure in general, so this approach fails. Shortest path has it.

## Backtracking

**Start here.** In a maze, walk until you are blocked, go back to the last junction and try another way. It is a depth-first search of choices that gives up early.

**4 queens.** Place one queen in each row with none attacking another.

```mermaid
flowchart TD
  S[Start] --> A["Row 1: col 1"]
  S --> B["Row 1: col 2"]
  A --> A1["Row 2: col 3, dead end"]
  A --> A2["Row 2: col 4, dead end later"]
  B --> B1["Row 2: col 4"]
  B1 --> B2["Row 3: col 1"]
  B2 --> B3["Row 4: col 3, solved"]
```

The solutions are (2, 4, 1, 3) and (3, 1, 4, 2): **2** in all. For 8 queens there are **92**.

Others: sum of subsets, graph colouring, Hamiltonian cycle, sudoku.

## Branch and bound

**Start here.** It is backtracking for the *best* answer. For each partial choice, calculate an optimistic bound. If even that is worse than the best answer found, drop the whole branch.

| | Backtracking | Branch and bound |
|---|---|---|
| Problem | Find feasible solutions | Optimise |
| Order | Depth first | FIFO, LIFO or **least cost** |
| Cuts a branch when | It breaks a rule | The bound is no better |

For a **maximum** (0/1 knapsack) the bound is an *upper* bound, from the fractional knapsack. For a **minimum** (travelling salesman) it is a *lower* bound, from the reduced cost matrix.

## Expert note

- Greedy is always right on a **matroid**. Kruskal's algorithm is the example.
- Dynamic programming needs a state that forgets the past safely. If the answer depends on *how* you arrived, add that to the state.

## Check yourself

1. Which technique: Huffman coding, Floyd-Warshall, quicksort, sudoku?
2. Find the best 0/1 knapsack value: capacity 6; (1, 1), (2, 6), (3, 10), (5, 16).
3. In how many ways can a product of 5 matrices be bracketed?
4. Find the length of the LCS of AGGTAB and GXTXAYB.

<details>
<summary>Show answers</summary>

1. Greedy; dynamic programming; divide and conquer; backtracking.
2. **17**. Weights 1 + 2 + 3 and 1 + 5 both give 17.
3. **14**, the fourth Catalan number.
4. **4**: GTAB.

</details>
