# Design techniques

[Back to Unit 7 lessons](../unit-07.md) · [Detailed notes for this unit](../../paper-2/07-data-structures-algorithms.md)

*Divide and conquer, greedy, dynamic programming, backtracking, branch and bound*

**In this lesson:** the basics; Divide and conquer, more examples; Greedy: activity selection and job sequencing; Dynamic programming: LCS, worked; Dynamic programming: 0/1 knapsack, worked; Dynamic programming: matrix chain, worked; Backtracking: N queens; Branch and bound; Which method is which paradigm?; Steps and limits of the methods; Memoisation, and four ways to Fibonacci.

**Exam weight:** 25 questions in 13 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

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

**Asked in:** [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q91, Q92, Q93, Q94.

## Divide and conquer, more examples

- **Maximum and minimum together:** 3n/2 − 2 comparisons instead of 2n − 2. For 8 items 10, not 14.
- **Strassen:** multiplies 2 × 2 blocks with 7 multiplications, not 8.
- **Karatsuba:** multiplies long numbers in about n^1.58.
- **Closest pair of points:** O(n log n).

**Asked in:** [September 2022](../../previous-papers/sessions/september-2022.md) Q56; [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q58; [December 2024](../../previous-papers/sessions/december-2024.md) Q63.

## Greedy: activity selection and job sequencing

**Activity selection:** the most meetings in one room. Always take the one that **ends first**.

**Worked example.** Meetings (1–4), (3–5), (0–6), (5–7), (8–9). Take 1–4, then 5–7, then 8–9: three.

**Job sequencing with deadlines:** sort by profit and put each job in the latest free slot before its deadline.

**Worked example.** Jobs (profit, deadline): A (100, 2), B (19, 1), C (27, 2), D (25, 1), E (15, 3). A in slot 2, C in slot 1, E in slot 3. Total = **142**.

**When is greedy right?** When a best first choice is always part of some best answer (**greedy choice property**).

## Dynamic programming: LCS, worked

Longest common subsequence of ABCB and BDCB. If the letters match: diagonal + 1. Otherwise: the larger of up and left.

| | – | B | D | C | B |
|---|---|---|---|---|---|
| **–** | 0 | 0 | 0 | 0 | 0 |
| **A** | 0 | 0 | 0 | 0 | 0 |
| **B** | 0 | 1 | 1 | 1 | 1 |
| **C** | 0 | 1 | 1 | 2 | 2 |
| **B** | 0 | 1 | 1 | 2 | 3 |

Length **3**: BCB.

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q23; [December 2023](../../previous-papers/sessions/december-2023.md) Q2; [June 2025](../../previous-papers/sessions/june-2025.md) Q41.

## Dynamic programming: 0/1 knapsack, worked

Capacity 5. Items (weight, value): (2, 3), (3, 4), (4, 5).

| Items used | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| None | 0 | 0 | 0 | 0 | 0 | 0 |
| First | 0 | 0 | 3 | 3 | 3 | 3 |
| First two | 0 | 0 | 3 | 4 | 4 | 7 |
| All | 0 | 0 | 3 | 4 | 5 | 7 |

Best value **7**, with the first two items. Rule: the larger of "skip it" and "take it + best for the room left".

**Asked in:** [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q95; [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q83.

## Dynamic programming: matrix chain, worked

A is 10 × 30, B is 30 × 5, C is 5 × 60.

- (AB)C: 10×30×5 + 10×5×60 = 1500 + 3000 = **4500**
- A(BC): 30×5×60 + 10×30×60 = 9000 + 18,000 = 27,000

The same answer with six times less work. The number of ways to bracket n matrices is the Catalan number of n − 1: 5 ways for 4 matrices.

## Backtracking: N queens

Put N queens so that none attacks another. Place one in each row; if a row has no safe place, go back and move the last queen. For 4 queens there are **2** solutions; for 8 queens there are 92. For 2 and 3 there are none.

```text
. Q . .
. . . Q
Q . . .
. . Q .
```

**Other uses:** subset sum, graph colouring, Hamilton circuits, mazes.

## Branch and bound

It works like backtracking for "best" problems. For each branch, work out a **bound**: the best it could possibly give. If this is not better than the best answer found, cut it.

**Order of search:** FIFO (queue), LIFO (stack) or **least cost** (most promising first). **Uses:** 0/1 knapsack, travelling salesman, assignment, 15-puzzle.

| | Backtracking | Branch and bound |
|---|---|---|
| Finds | Any or all valid answers | The best answer |
| Search | Depth first | Often best first |
| Cuts by | Broken rules | Bounds |

## Which method is which paradigm?

| Paradigm | Problems |
|---|---|
| Greedy | Dijkstra, Prim, Kruskal, Huffman, fractional knapsack, job sequencing |
| Dynamic programming | Floyd-Warshall, Bellman-Ford, LCS, matrix chain, 0/1 knapsack, optimal BST |
| Divide and conquer | Merge sort, quick sort, binary search, Strassen |
| Backtracking | N queens, colouring, Hamilton circuit |
| Branch and bound | TSP, integer programming |

**Optimal BST:** put often-searched keys near the top. With n keys it takes O(n³), or O(n²) with Knuth's trick.

**Worked example.** Matrix chain with sizes 5, 10, 3, 12: (A₁A₂)A₃ = 5×10×3 + 5×3×12 = 150 + 180 = **330**. A₁(A₂A₃) = 360 + 600 = 960.

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q34, Q35, Q36; [July 2018](../../previous-papers/july-2018-paper-2.md) Q25, Q27; [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q72; [June 2025](../../previous-papers/sessions/june-2025.md) Q37; [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q97.

## Steps and limits of the methods

**Dynamic programming, in order:** describe the best answer → write it from smaller answers → compute from the bottom up → read off the choices. The first step (structure of the best answer) is shared with greedy.

**Weak points of greedy:** it chooses locally, never goes back, and may miss the best. It does not always fail for hard problems: it often gives a fair approximation.

**Bitonic tour:** a round trip that goes only left to right and then only right to left; dynamic programming solves it in O(n²), although the general travelling salesman problem is hard.

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q68; [June 2025](../../previous-papers/sessions/june-2025.md) Q83; [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q96, Q97.

## Memoisation, and four ways to Fibonacci

**Memoisation:** work from the top, but write each answer in a table and look there first. **Tabulation:** fill the table from the bottom. Both are dynamic programming and need **overlapping** smaller problems.

| Fibonacci number n | Steps |
|---|---|
| Plain recursion | Θ(φⁿ), φ ≈ 1.618 |
| Memoisation or tabulation | Θ(n) |
| Powers of the matrix (1 1; 1 0) by squaring | Θ(log n) |

**Worked example.** Plain recursion for f(5) calls f(2) three times. With a table each value is worked out only once.

Merge sort gains nothing from a table, because its smaller problems are all different.

**Asked in:** [December 2019](../../previous-papers/sessions/december-2019.md) Q76; [June 2023](../../previous-papers/sessions/june-2023.md) Q85.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[December 2016, Paper 3](../../previous-papers/december-2016-paper-3.md)

- Q34: Matrix chain 5, 10, 3, 12, 5.
- Q35: Paradigm of Dijkstra's algorithm.
- Q36: Match algorithms with paradigms.

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q25: Average Huffman length for 0.08, 0.40, 0.25, 0.15, 0.12.
- Q27: Match problems with algorithm design methods.

---

[Previous: Searching and sorting](../unit-07/05-searching-and-sorting.md) · [Next: Graph algorithms](../unit-07/07-graph-algorithms.md)
