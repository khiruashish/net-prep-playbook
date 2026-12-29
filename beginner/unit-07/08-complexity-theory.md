# Complexity theory

[Back to Unit 7 lessons](../unit-07.md) · [Detailed notes for this unit](../../paper-2/07-data-structures-algorithms.md)

*Which problems are hard: P, NP, NP-complete, reductions, Cook’s theorem*

**In this lesson:** the basics; Lower bounds and comparison trees; P, NP, NP-hard and NP-complete, with a picture; Reducibility, worked; SAT versions, and the circle of reductions; What NP does and does not say.

**Exam weight:** 9 questions in 8 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

Some problems can be solved quickly. For others nobody knows a quick way. **Complexity theory** sorts them.

- **P:** solvable quickly (in polynomial time, such as n²). Sorting, shortest path.
- **NP:** a given answer can be **checked** quickly. A filled Sudoku is easy to check, even if it is hard to solve.
- **NP-hard:** at least as hard as everything in NP.
- **NP-complete:** in NP **and** NP-hard. The hardest ones inside NP.

Every P problem is in NP. Whether **P = NP** is a famous open question.

**Reduction A ≤p B:** turn A into B quickly. Then B is at least as hard as A.

- If B is in P, then A is in P.
- If A is NP-hard, then B is NP-hard.

**Cook's theorem:** SAT (can a logic formula be made true?) is NP-complete. It was the first one.

**Other NP-complete problems:** 3-SAT, clique, vertex cover, Hamiltonian cycle, subset sum, graph 3-colouring, travelling salesman (yes/no form).

**Worked example.** To prove problem X is NP-complete: 1. Show an answer to X can be checked quickly, so X is in NP. 2. Take a known NP-complete problem and reduce it **to** X. The direction matters.

**Worked example.** n dots: a set S is independent (no edges inside) exactly when the other dots form a vertex cover. So with 10 dots and a largest independent set of 6, the smallest vertex cover is 4.

**Exam tip.** 2-SAT and 2-colouring are in P. 3-SAT and 3-colouring are NP-complete. The halting problem is NP-hard but not in NP.

**Quick check.** If one NP-complete problem is solved in polynomial time, what follows?

<details>
<summary>Show the answer</summary>

P = NP.

</details>

**Asked in:** [December 2024](../../previous-papers/sessions/december-2024.md) Q26.

## Lower bounds and comparison trees

How quick can sorting ever be? Draw every comparison as a fork with two ways: a **decision tree**. It needs at least n! leaves, one for each possible order. A tree with that many leaves has height at least log₂(n!), which is about n log n.

**Worked example.** 3 items: 3! = 6 leaves, so at least ⌈log₂ 6⌉ = 3 comparisons. For 5 items: ⌈log₂ 120⌉ = 7.

**Worked example.** Searching a sorted list of n: at least ⌈log₂(n + 1)⌉ comparisons.

**Lower bound by reduction:** if a quick method for problem B would give a quick method for sorting, then B cannot be quicker than sorting. Example: finding the **convex hull** needs at least n log n.

**Asked in:** [June 2026](../../previous-papers/sessions/june-2026.md) Q109.

## P, NP, NP-hard and NP-complete, with a picture

```mermaid
flowchart TD
  H[NP-hard: at least as hard as all of NP] --- C[NP-complete: in both]
  C --- N[NP: answers can be checked quickly]
  N --- P[P: can be solved quickly]
```

This picture assumes P ≠ NP, which most people believe but nobody has proved.

| Easy (P) | Similar but hard (NP-complete) |
|---|---|
| Shortest path | Longest simple path |
| Euler circuit | Hamilton circuit |
| 2-SAT | 3-SAT |
| 2-colouring | 3-colouring |
| Minimum spanning tree | Travelling salesman (yes/no form) |
| Fractional knapsack | 0/1 knapsack (yes/no form) |

**Asked in:** [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q57; [June 2023](../../previous-papers/sessions/june-2023.md) Q16.

## Reducibility, worked

**Clique to vertex cover.** A **clique** is a group where all know each other. The **complement graph** joins those who were not joined.

G has a clique of size k exactly when its complement has a vertex cover of size n − k.

**Worked example.** n = 6 and a largest clique of 4: the complement has a smallest vertex cover of 2.

So a quick method for vertex cover would give one for clique. **Direction:** known hard problem → new problem.

**co-NP:** problems where a "no" answer can be checked quickly, such as "is this formula always true?".

**Pseudo-polynomial:** knapsack takes O(nW). It looks quick, but W may be a huge number written in a few digits, so it is not truly polynomial.

## SAT versions, and the circle of reductions

| Problem | Class |
|---|---|
| 2-SAT, Horn-SAT | P |
| SAT, 3-SAT, circuit SAT | NP-complete |
| "Is a DNF formula satisfiable?" | P: check each group |
| "Is a formula always true?" | co-NP-complete |

Deciding whether a Boolean function of n variables can be 1 needs up to 2ⁿ rows by trying all; no quick general method is known.

**NP-complete and NP-hard:** every NP-complete problem is NP-hard, but not the other way round. If P = NP, all NP-complete problems are in P.

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q32; [July 2018](../../previous-papers/july-2018-paper-2.md) Q30; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q56.

## What NP does and does not say

If a problem is in NP, it can be solved in **non-deterministic polynomial** time, in **exponential** time and with **polynomial memory**. Whether it can be solved in deterministic polynomial time is **not known** in general.

**co-NP** holds the opposites of NP problems. P lies inside both. If P = NP, then NP = co-NP.

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q67; [June 2026](../../previous-papers/sessions/june-2026.md) Q115.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[December 2016, Paper 3](../../previous-papers/december-2016-paper-3.md)

- Q32: Height of a decision tree for sorting.

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q30: Cost of deciding whether an n-variable Boolean function can be 1.

---

[Previous: Graph algorithms](../unit-07/07-graph-algorithms.md) · [Next: Advanced algorithms](../unit-07/09-advanced-algorithms.md)
