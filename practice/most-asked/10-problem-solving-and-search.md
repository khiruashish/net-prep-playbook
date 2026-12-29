# Practice: Problem solving and search

[All practice sets](../README.md) · [Read the lesson first](../../beginner/unit-10/02-problem-solving-and-search.md)

8 original questions, about 10 minutes. They are not previous-year questions.

**Q1.** *A-star search.* Node P has g = 6, h = 5. Q has g = 9, h = 1. R has g = 4, h = 8. Which node does A\* open next?

- (A) P
- (B) Q
- (C) R
- (D) P and Q together

<details><summary>Show answer</summary>

**(B)** Q

f = g + h: P 11, Q 10, R 12. The smallest is Q.

</details>

**Q2.** *Minimax.* MAX moves first. Three MIN nodes have leaves (4, 9), (6, 7) and (2, 12). What is the value of the root?

- (A) 6
- (B) 9
- (C) 12
- (D) 4

<details><summary>Show answer</summary>

**(A)** 6

MIN gives 4, 6 and 2. MAX takes the largest: 6.

</details>

**Q3.** *Alpha-beta.* In the tree of leaves (4, 9), (6, 7), (2, 12), read from left to right, which leaf is never looked at?

- (A) 9
- (B) 12
- (C) 7
- (D) 2

<details><summary>Show answer</summary>

**(B)** 12

After the second MIN node, MAX already has 6. The third shows 2, so it cannot be better, and 12 is skipped.

</details>

**Q4.** *Space of DFS.* Branching factor 3, largest depth 10. How does the memory of depth-first **tree** search grow?

- (A) With 3 + 10¹⁰
- (B) With 10³
- (C) With 3¹⁰
- (D) With 3 × 10

<details><summary>Show answer</summary>

**(D)** With 3 × 10

DFS stores one path and the brothers along it: O(bm). BFS would need O(bᵈ).

</details>

**Q5.** *Searches.* Match each search with the node it opens next.

| | List I | | List II |
|---|---|---|---|
| **A** | Breadth-first | **I** | The smallest h(n) |
| **B** | Uniform cost | **II** | The shallowest |
| **C** | Greedy best-first | **III** | The smallest g(n) + h(n) |
| **D** | A\* | **IV** | The smallest g(n) |

Options:

- (A) A-I, B-II, C-IV, D-III
- (B) A-I, B-IV, C-II, D-III
- (C) A-II, B-IV, C-I, D-III
- (D) A-II, B-III, C-IV, D-I

<details><summary>Show answer</summary>

**(C)** A-II, B-IV, C-I, D-III

g is the cost so far and h is the guess for the rest.

</details>

**Q6.** *A-star facts.* Which statements are true?

- **A.** An admissible h never guesses too much
- **B.** Every consistent h is admissible
- **C.** A\* never needs much memory
- **D.** With h = 0, A\* works like uniform cost search

Options:

- (A) A, B and D only
- (B) All of them
- (C) D only
- (D) A, C and D only

<details><summary>Show answer</summary>

**(A)** A, B and D only

A\* keeps all opened nodes, so memory is often its weak point. (Consistent h has h(goal) = 0.)

</details>

**Q7.** *Hill climbing trouble.* Match each problem with its picture.

| | List I | | List II |
|---|---|---|---|
| **A** | Local maximum | **I** | Flat ground, no direction looks better |
| **B** | Plateau | **II** | Begin again from another place |
| **C** | Ridge | **III** | A small hill, not the highest one |
| **D** | Random restart | **IV** | A narrow high path that single steps miss |

Options:

- (A) A-I, B-IV, C-III, D-II
- (B) A-II, B-III, C-IV, D-I
- (C) A-II, B-I, C-IV, D-III
- (D) A-III, B-I, C-IV, D-II

<details><summary>Show answer</summary>

**(D)** A-III, B-I, C-IV, D-II

The last one is a cure, not a problem.

</details>

**Q8.** *Iterative deepening.* Read the assertion and the reason, then choose.

- **Assertion A:** Iterative deepening needs as much memory as breadth-first search.
- **Reason R:** It runs depth-first search again and again with a growing depth limit.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(D)** A is false, but R is true

Because it works depth-first, it stores only one path and the brothers along it.

</details>

---

[Next set: Turing machines](08-turing-machines.md)
