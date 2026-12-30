# Design techniques

[Unit 7: Data Structures and Algorithms](../07-data-structures-algorithms.md)

*Divide and conquer, greedy, dynamic programming, backtracking, branch and bound*

**Exam weight:** 25 questions in 13 of 19 past papers ([compare topics](../../previous-papers/most-asked-topics.md)).

## Learn

### The basics

These are general ways to attack a problem.

- **Divide and conquer:** break into parts, solve each, join. Merge sort, quick sort, binary search, Strassen's matrix method (about n^2.81).
- **Greedy:** take the best-looking choice now and never go back. Works for some problems only: fractional knapsack, Huffman coding, Kruskal, Prim, Dijkstra, job sequencing.
- **Dynamic programming (DP):** when small parts repeat, solve each once and remember it. 0/1 knapsack, longest common subsequence, matrix chain, Floyd-Warshall.
- **Backtracking:** try, and step back when stuck, as in a maze. N-queens, graph colouring, Sudoku.
- **Branch and bound:** like backtracking for best-answer problems, dropping choices that cannot beat the best so far. Travelling salesman.

**DP needs two things:** **overlapping subproblems** and **optimal substructure** (best answers are built from best smaller answers).

**Worked example.** Fractional knapsack, capacity 50. Items (value, weight): (60,10), (100,20), (120,30). Value per kg: 6, 5, 4. Take the first two fully (30 kg, 160), then 20 of 30 kg of the third: 80. Total 240.

**Worked example.** The same with whole items only (0/1): best is the second and third: 220. Greedy would give 160, so 0/1 needs DP.

**Worked example.** Huffman with a:5, b:2, c:1, d:1: join c+d = 2, then b with it = 4, then a = 9. Bits: a 1, b 2, c 3, d 3. Total = 5 + 4 + 3 + 3 = 15 bits.

**Exam tip.** LCS and 0/1 knapsack take O(mn) and O(nW). Matrix chain takes O(n³).

**Quick check.** Why does DP beat plain recursion for Fibonacci numbers?

<details>
<summary>Show the answer</summary>

It stores each answer, so nothing is worked out twice.

</details>

**Asked in:** [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q91, Q92, Q93, Q94.

### Divide and conquer, more examples

```mermaid
flowchart TD
  N0["Divide into smaller problems"] --> N1
  N1["Solve each one the same way"] --> N2
  N2["Combine the answers"]
```

- **Maximum and minimum together:** 3n/2 − 2 comparisons instead of 2n − 2. For 8 items 10, not 14.
- **Strassen:** multiplies 2 × 2 blocks with 7 multiplications, not 8.
- **Karatsuba:** multiplies long numbers in about n^1.58.
- **Closest pair of points:** O(n log n).

**Asked in:** [September 2022](../../previous-papers/2022.md?id=september-2022) Q56; [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q58; [December 2024](../../previous-papers/2024.md?id=december-2024) Q63.

### Greedy: activity selection and job sequencing

**Activity selection:** the most meetings in one room. Always take the one that **ends first**.

**Worked example.** Meetings (1–4), (3–5), (0–6), (5–7), (8–9). Take 1–4, then 5–7, then 8–9: three.

**Job sequencing with deadlines:** sort by profit and put each job in the latest free slot before its deadline.

**Worked example.** Jobs (profit, deadline): A (100, 2), B (19, 1), C (27, 2), D (25, 1), E (15, 3). A in slot 2, C in slot 1, E in slot 3. Total = **142**.

**When is greedy right?** When a best first choice is always part of some best answer (**greedy choice property**).

### Dynamic programming: LCS, worked

Longest common subsequence of ABCB and BDCB. If the letters match: diagonal + 1. Otherwise: the larger of up and left.

| | – | B | D | C | B |
|---|---|---|---|---|---|
| **–** | 0 | 0 | 0 | 0 | 0 |
| **A** | 0 | 0 | 0 | 0 | 0 |
| **B** | 0 | 1 | 1 | 1 | 1 |
| **C** | 0 | 1 | 1 | 2 | 2 |
| **B** | 0 | 1 | 1 | 2 | 3 |

Length **3**: BCB.

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q23; [December 2023](../../previous-papers/2023.md?id=december-2023) Q2; [June 2025](../../previous-papers/2025.md?id=june-2025) Q41.

### Dynamic programming: 0/1 knapsack, worked

Capacity 5. Items (weight, value): (2, 3), (3, 4), (4, 5).

| Items used | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| None | 0 | 0 | 0 | 0 | 0 | 0 |
| First | 0 | 0 | 3 | 3 | 3 | 3 |
| First two | 0 | 0 | 3 | 4 | 4 | 7 |
| All | 0 | 0 | 3 | 4 | 5 | 7 |

Best value **7**, with the first two items. Rule: the larger of "skip it" and "take it + best for the room left".

**Asked in:** [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q95; [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) Q83.

### Dynamic programming: matrix chain, worked

A is 10 × 30, B is 30 × 5, C is 5 × 60.

- (AB)C: 10×30×5 + 10×5×60 = 1500 + 3000 = **4500**
- A(BC): 30×5×60 + 10×30×60 = 9000 + 18,000 = 27,000

The same answer with six times less work. The number of ways to bracket n matrices is the Catalan number of n − 1: 5 ways for 4 matrices.

### Backtracking: N queens

Put N queens so that none attacks another. Place one in each row; if a row has no safe place, go back and move the last queen. For 4 queens there are **2** solutions; for 8 queens there are 92. For 2 and 3 there are none.

```mermaid
flowchart TD
  A["Place a queen in the next row"] --> S{"Safe?"}
  S -->|Yes| N{"Last row?"}
  S -->|No| T["Try the next column, or go back a row"]
  T --> A
  N -->|No| A
  N -->|Yes| D["Solution"]
```

```text
. Q . .
. . . Q
Q . . .
. . Q .
```

**Other uses:** subset sum, graph colouring, Hamilton circuits, mazes.

### Branch and bound

It works like backtracking for "best" problems. For each branch, work out a **bound**: the best it could possibly give. If this is not better than the best answer found, cut it.

**Order of search:** FIFO (queue), LIFO (stack) or **least cost** (most promising first). **Uses:** 0/1 knapsack, travelling salesman, assignment, 15-puzzle.

| | Backtracking | Branch and bound |
|---|---|---|
| Finds | Any or all valid answers | The best answer |
| Search | Depth first | Often best first |
| Cuts by | Broken rules | Bounds |

### Which method is which paradigm?

| Paradigm | Problems |
|---|---|
| Greedy | Dijkstra, Prim, Kruskal, Huffman, fractional knapsack, job sequencing |
| Dynamic programming | Floyd-Warshall, Bellman-Ford, LCS, matrix chain, 0/1 knapsack, optimal BST |
| Divide and conquer | Merge sort, quick sort, binary search, Strassen |
| Backtracking | N queens, colouring, Hamilton circuit |
| Branch and bound | TSP, integer programming |

**Optimal BST:** put often-searched keys near the top. With n keys it takes O(n³), or O(n²) with Knuth's trick.

**Worked example.** Matrix chain with sizes 5, 10, 3, 12: (A₁A₂)A₃ = 5×10×3 + 5×3×12 = 150 + 180 = **330**. A₁(A₂A₃) = 360 + 600 = 960.

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q34, Q35, Q36; [July 2018](../../previous-papers/july-2018-paper-2.md) Q25, Q27; [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q72; [June 2025](../../previous-papers/2025.md?id=june-2025) Q37; [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) Q97.

### Steps and limits of the methods

**Dynamic programming, in order:** describe the best answer → write it from smaller answers → compute from the bottom up → read off the choices. The first step (structure of the best answer) is shared with greedy.

**Weak points of greedy:** it chooses locally, never goes back, and may miss the best. It does not always fail for hard problems: it often gives a fair approximation.

**Bitonic tour:** a round trip that goes only left to right and then only right to left; dynamic programming solves it in O(n²), although the general travelling salesman problem is hard.

**Asked in:** [June 2019](../../previous-papers/2019.md?id=june-2019) Q68; [June 2025](../../previous-papers/2025.md?id=june-2025) Q83; [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) Q96, Q97.

### Memoisation, and four ways to Fibonacci

**Memoisation:** work from the top, but write each answer in a table and look there first. **Tabulation:** fill the table from the bottom. Both are dynamic programming and need **overlapping** smaller problems.

| Fibonacci number n | Steps |
|---|---|
| Plain recursion | Θ(φⁿ), φ ≈ 1.618 |
| Memoisation or tabulation | Θ(n) |
| Powers of the matrix (1 1; 1 0) by squaring | Θ(log n) |

**Worked example.** Plain recursion for f(5) calls f(2) three times. With a table each value is worked out only once.

Merge sort gains nothing from a table, because its smaller problems are all different.

**Asked in:** [December 2019](../../previous-papers/2019.md?id=december-2019) Q76; [June 2023](../../previous-papers/2023.md?id=june-2023) Q85.

## Exam notes

A shorter, denser version of the topic with rules, tables and traps. Read it after the lesson, and again when you revise.

### Choosing a technique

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

### Divide and conquer

**Start here.** To sort 1,000 papers, give 500 each to two people, then merge the piles. Split, solve, combine.

| Algorithm | Recurrence | Time |
|---|---|---|
| Binary search | T(n/2) + 1 | log n |
| Merge sort | 2T(n/2) + n | n log n |
| Closest pair of points | 2T(n/2) + n | n log n |
| Karatsuba | 3T(n/2) + n | n^1.585 |
| Strassen | 7T(n/2) + n² | n^2.807 |

**Karatsuba's trick.** (10a + b)(10c + d) needs ac, bd and ad + bc. But ad + bc = (a + b)(c + d) − ac − bd, so **three** products are enough. For 23 × 14: ac = 2, bd = 12, (5)(5) − 2 − 12 = 11. Answer 200 + 110 + 12 = **322**.

### Greedy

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

### Dynamic programming

**Start here.** If you must answer the same small question many times, write the answer down. Naive Fibonacci takes about 1.6ⁿ calls; with a table it takes n.

**Steps:** define the state in words, write the recurrence, set the base cases, choose the order, then trace back the choices.

| Style | How |
|---|---|
| Memoisation (top-down) | Recursion with a cache |
| Tabulation (bottom-up) | Fill a table in order |

#### 0/1 knapsack

Capacity 5; items (weight, value): (2, 3), (3, 4), (4, 5).

> V[i, w] = max(V[i − 1, w], vᵢ + V[i − 1, w − wᵢ])

| Items used \ w | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| None | 0 | 0 | 0 | 0 | 0 | 0 |
| First | 0 | 0 | 3 | 3 | 3 | 3 |
| First two | 0 | 0 | 3 | 4 | 4 | 7 |
| All three | 0 | 0 | 3 | 4 | 5 | **7** |

The best is 7, with the first two items. Time O(nW) is *pseudo-polynomial*: W needs only log W bits, so the time is exponential in the input length.

#### Longest common subsequence

If the last letters match, 1 + the diagonal. If not, the larger of up and left. For ABCB and BDCB:

| | – | B | D | C | B |
|---|---|---|---|---|---|
| – | 0 | 0 | 0 | 0 | 0 |
| A | 0 | 0 | 0 | 0 | 0 |
| B | 0 | 1 | 1 | 1 | 1 |
| C | 0 | 1 | 1 | 2 | 2 |
| B | 0 | 1 | 1 | 2 | **3** |

The answer is BCB, length **3**. A *subsequence* may skip letters; a *substring* may not.

#### Matrix chain multiplication

A p × q matrix times a q × r matrix costs pqr. Brackets change the cost, not the result.

> m[i, j] = min over k of m[i, k] + m[k + 1, j] + pᵢ₋₁·pₖ·pⱼ

Sizes 5 × 4, 4 × 6, 6 × 2: (A₁A₂)A₃ = 120 + 60 = 180. A₁(A₂A₃) = 48 + 40 = **88**.

#### Others to know

| Problem | Time |
|---|---|
| Edit distance | O(mn) |
| Optimal binary search tree | O(n³), O(n²) with Knuth's idea |
| Coin change | O(n × amount) |
| Travelling salesman (Held-Karp) | O(n²·2ⁿ) |
| Floyd-Warshall | O(V³) |

**Trap.** *Longest simple path* has no optimal substructure in general, so this approach fails. Shortest path has it.

### Backtracking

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

### Branch and bound

**Start here.** It is backtracking for the *best* answer. For each partial choice, calculate an optimistic bound. If even that is worse than the best answer found, drop the whole branch.

| | Backtracking | Branch and bound |
|---|---|---|
| Problem | Find feasible solutions | Optimise |
| Order | Depth first | FIFO, LIFO or **least cost** |
| Cuts a branch when | It breaks a rule | The bound is no better |

For a **maximum** (0/1 knapsack) the bound is an *upper* bound, from the fractional knapsack. For a **minimum** (travelling salesman) it is a *lower* bound, from the reduced cost matrix.

### Expert notes

- Greedy is always right on a **matroid**. Kruskal's algorithm is the example.
- Dynamic programming needs a state that forgets the past safely. If the answer depends on *how* you arrived, add that to the state.

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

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

### Questions

Original practice questions, not previous-year questions.

**Q1.** *Fractional knapsack.* The capacity is 10 kg. Items (value, weight): (60, 5), (40, 4), (30, 6). What is the best value if parts are allowed?

- (A) 130
- (B) 100
- (C) 90
- (D) 105

<details><summary>Show answer</summary>

**(D)** 105

Values for 1 kg: 12, 10, 5. Take 5 kg + 4 kg + 1 kg: 60 + 40 + 5.

</details>

**Q2.** *0/1 knapsack.* The capacity is 7 kg. Items (value, weight): (10, 3), (13, 4), (18, 6). What is the best value if items cannot be cut?

- (A) 28
- (B) 23
- (C) 18
- (D) 31

<details><summary>Show answer</summary>

**(B)** 23

3 kg + 4 kg fit exactly: 10 + 13 = 23.

</details>

**Q3.** *Longest common subsequence.* How long is the longest common subsequence of STONE and LONGEST?

- (A) 4
- (B) 5
- (C) 3
- (D) 2

<details><summary>Show answer</summary>

**(C)** 3

ONE occurs in both, with gaps in LONGEST.

</details>

**Q4.** *Dynamic programming.* When does dynamic programming fit?

- **A.** The best answer is built from best smaller answers
- **B.** The same smaller problems come up again and again
- **C.** Each smaller problem occurs only once
- **D.** Answers can be kept in a table

Options:

- (A) D only
- (B) A, C and D only
- (C) All of them
- (D) A, B and D only

<details><summary>Show answer</summary>

**(D)** A, B and D only

If the smaller problems are all different, plain divide and conquer is enough.

</details>

## Past papers

20 questions on this topic since December 2018. The numbers follow the copies named on the [past papers page](../../previous-papers/README.md); open a session to see the matching sub-topic.

| Session | Question numbers |
|---|---|
| [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) | 96, 97 |
| [June 2025](../../previous-papers/2025.md?id=june-2025) | 37, 41, 83 |
| [December 2024](../../previous-papers/2024.md?id=december-2024) | 63 |
| [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) | 83 |
| [December 2023](../../previous-papers/2023.md?id=december-2023) | 2 |
| [June 2023](../../previous-papers/2023.md?id=june-2023) | 85 |
| [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) | 58, 72, 91, 92, 93, 94, 95 |
| [September 2022](../../previous-papers/2022.md?id=september-2022) | 56 |
| [December 2019](../../previous-papers/2019.md?id=december-2019) | 76 |
| [June 2019](../../previous-papers/2019.md?id=june-2019) | 68 |
| [December 2018](../../previous-papers/2018.md?id=december-2018) | 23 |

### Official papers, 2016 to 2018

These have explained answers on this site.

[December 2016, Paper 3](../../previous-papers/december-2016-paper-3.md)

- Q34: Matrix chain 5, 10, 3, 12, 5.
- Q35: Paradigm of Dijkstra's algorithm.
- Q36: Match algorithms with paradigms.

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q25: Average Huffman length for 0.08, 0.40, 0.25, 0.15, 0.12.
- Q27: Match problems with algorithm design methods.
