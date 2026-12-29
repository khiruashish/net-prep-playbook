# Paper 2, Unit 7 questions: Data Structures and Algorithms

[All question pages](README.md)

54 original practice questions, topic by topic in syllabus order. They are not previous-year questions. Then take the [25-question unit test](../paper-2/07-data-structures-algorithms.md?id=unit-test).

## 1. Arrays, stacks, queues, linked lists

[Read this topic](../paper-2/unit-07/01-arrays-stacks-queues-linked-lists.md) before you try questions 1 to 4.

**Q1.** *Row-major address.* int A[20][30] starts at address 500 and an int has 4 bytes. Where is A[3][5] in row-major order?

- (A) 952
- (B) 760
- (C) 880
- (D) 595

<details><summary>Show answer</summary>

**(C)** 880

500 + 4 × (3 × 30 + 5) = 500 + 380.

</details>

**Q2.** *Stack output.* 1, 2, 3, 4 are pushed in this order, and pops are allowed at any time. Which output is **impossible**?

- (A) 4 1 2 3
- (B) 3 2 4 1
- (C) 1 2 3 4
- (D) 2 1 4 3

<details><summary>Show answer</summary>

**(A)** 4 1 2 3

When 4 comes out first, 3 lies on top, so 3 would have to follow.

</details>

**Q3.** *Uses.* Match each structure with a use.

| | List I | | List II |
|---|---|---|---|
| **A** | Stack | **I** | Calls of functions |
| **B** | Queue | **II** | Jobs of a printer |
| **C** | Priority queue | **III** | Checking a palindrome from both ends |
| **D** | Deque | **IV** | Patients in an emergency room |

Options:

- (A) A-I, B-III, C-II, D-IV
- (B) A-II, B-IV, C-I, D-III
- (C) A-I, B-IV, C-III, D-II
- (D) A-I, B-II, C-IV, D-III

<details><summary>Show answer</summary>

**(D)** A-I, B-II, C-IV, D-III

A priority queue is usually built as a heap.

</details>

**Q4.** *Linked lists.* Which take constant time?

- **A.** Inserting at the head of a list
- **B.** Finding the k-th item
- **C.** Deleting the item after a given node
- **D.** Finding the largest item in an unordered list

Options:

- (A) B and C only
- (B) A and C only
- (C) A and D only
- (D) All of them

<details><summary>Show answer</summary>

**(B)** A and C only

The other two must walk along the list.

</details>

## 2. Trees

[Read this topic](../paper-2/unit-07/02-trees.md) before you try questions 5 to 14.

**Q5.** *Nodes from height.* The height of a tree with only a root is 0. What is the largest number of nodes in a binary tree of height 4?

- (A) 16
- (B) 15
- (C) 32
- (D) 31

<details><summary>Show answer</summary>

**(D)** 31

1 + 2 + 4 + 8 + 16 = 2⁵ − 1 = 31.

</details>

**Q6.** *Smallest AVL tree.* The height of one node is 0. What is the smallest number of nodes in an AVL tree of height 4?

- (A) 31
- (B) 12
- (C) 7
- (D) 20

<details><summary>Show answer</summary>

**(B)** 12

N(h) = N(h − 1) + N(h − 2) + 1: 1, 2, 4, 7, 12.

</details>

**Q7.** *Rebuild from two orders.* Inorder is D B E A C F and preorder is A B D E C F. What is postorder?

- (A) D E B C F A
- (B) E D B F C A
- (C) D E B F C A
- (D) D B E F C A

<details><summary>Show answer</summary>

**(C)** D E B F C A

A is the root. Left part D B E has root B. Right part C F has root C with F on its right. Postorder: D E B, F C, A.

</details>

**Q8.** *Search tree shapes.* How many different binary search trees can store the keys 1, 2, 3, 4?

- (A) 14
- (B) 5
- (C) 16
- (D) 24

<details><summary>Show answer</summary>

**(A)** 14

C(8, 4)/5 = 70/5 = 14.

</details>

**Q9.** *Heap array.* A max-heap is stored as [50, 30, 40, 10, 20, 35]. After the largest item is removed, what is the array?

- (A) [40, 30, 20, 10, 35]
- (B) [40, 35, 30, 10, 20]
- (C) [40, 30, 35, 10, 20]
- (D) [35, 30, 40, 10, 20]

<details><summary>Show answer</summary>

**(C)** [40, 30, 35, 10, 20]

Put the last item, 35, at the top. Its larger child is 40, so they swap. 35 has no larger child now.

</details>

**Q10.** *B-trees.* Which statements are true for a B-tree of order m (at most m children)?

- **A.** All leaves are on the same level
- **B.** A node has at most m − 1 keys
- **C.** The root must be at least half full
- **D.** A split can raise the height by 1

Options:

- (A) A, B and C only
- (B) B and D only
- (C) B, C and D only
- (D) A, B and D only

<details><summary>Show answer</summary>

**(D)** A, B and D only

The root is the exception: it may have only two children, or even one key.

</details>

**Q11.** *Rotations.* A new key makes an AVL node unbalanced. Match the place of the new key with the repair.

| | List I | | List II |
|---|---|---|---|
| **A** | Left of the left child | **I** | Left, then right rotation |
| **B** | Right of the right child | **II** | One right rotation |
| **C** | Right of the left child | **III** | Right, then left rotation |
| **D** | Left of the right child | **IV** | One left rotation |

Options:

- (A) A-II, B-IV, C-I, D-III
- (B) A-III, B-IV, C-II, D-I
- (C) A-IV, B-II, C-I, D-III
- (D) A-II, B-IV, C-III, D-I

<details><summary>Show answer</summary>

**(A)** A-II, B-IV, C-I, D-III

Straight cases need one rotation. Zig-zag cases need two.

</details>

**Q12.** *Sorted input.* Read the assertion and the reason, then choose.

- **Assertion A:** Searching an ordinary binary search tree can take O(n) time.
- **Reason R:** Keys inserted in rising order give a tree that is a single long chain.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(A)** Both A and R are true, and R explains A

The chain has height n − 1, and that is why the search can be slow.

</details>

**Q13.** *B-star tree.* Apart from the root, the nodes of a B\* tree are kept at least about

- (A) Completely full
- (B) Three quarters full
- (C) Half full
- (D) Two thirds full

<details><summary>Show answer</summary>

**(D)** A full node first shares keys with a sibling. Two full nodes are then split into three.

</details>

**Q14.** *B-tree.* What is the largest number of keys in a B-tree of order 4 (at most 4 children) and height 2, with the root at height 0?

- (A) 255
- (B) 21
- (C) 64
- (D) 63

<details><summary>Show answer</summary>

**(D)** There are 1 + 4 + 16 = 21 nodes with 3 keys each. That is also 4³ − 1.

</details>

## 3. Graphs and hashing

[Read this topic](../paper-2/unit-07/03-graphs-and-hashing.md) before you try questions 15 to 18.

**Q15.** *Adjacency matrix.* An undirected graph has 100 vertices and 200 edges. How many entries has its adjacency matrix, and how many nodes have its adjacency lists?

- (A) 400 and 10,000
- (B) 10,000 and 400
- (C) 10,000 and 200
- (D) 200 and 400

<details><summary>Show answer</summary>

**(B)** 10,000 and 400

100 × 100, and each edge appears in two lists. Lists are better for thin graphs.

</details>

**Q16.** *Quadratic probing.* A table has 10 places, h(k) = k mod 10, and quadratic probing adds 1, 4, 9 … Keys 23, 43, 13 are inserted. Where does 13 go?

- (A) 5
- (B) 7
- (C) 6
- (D) 4

<details><summary>Show answer</summary>

**(B)** 7

3 is taken by 23, 4 by 43. Then 3 + 4 = 7 is free.

</details>

**Q17.** *Load factor.* 30 keys are in a table with chaining and 12 places. What is the load factor?

- (A) 18
- (B) 42
- (C) 2.5
- (D) 0.4

<details><summary>Show answer</summary>

**(C)** 2.5

30/12. With chaining it may be larger than 1; with open addressing it may not.

</details>

**Q18.** *Union-find.* Which are true?

- **A.** Union by rank keeps the trees low
- **B.** Path compression makes later searches quicker
- **C.** Two items are in the same set if their depths are equal
- **D.** Kruskal's method uses it to find loops

Options:

- (A) A, B and D only
- (B) B, C and D only
- (C) A and D only
- (D) A and B only

<details><summary>Show answer</summary>

**(A)** A, B and D only

Two items are in the same set if they have the same **root**.

</details>

## 4. Performance analysis

[Read this topic](../paper-2/unit-07/04-performance-analysis.md) before you try questions 19 to 22.

**Q19.** *Loops.* for (i = 1; i &lt;= n; i = i \* 2) for (j = 0; j &lt; n; j++) work(); How often does work() run?

- (A) About log n times
- (B) About 2n times
- (C) About n² times
- (D) About n log n times

<details><summary>Show answer</summary>

**(D)** About n log n times

The outer loop doubles i, so it runs log n times. The inner loop always runs n times.

</details>

**Q20.** *Master theorem.* T(n) = 8T(n/2) + n². The solution is

- (A) Θ(n² log n)
- (B) Θ(n⁸)
- (C) Θ(n²)
- (D) Θ(n³)

<details><summary>Show answer</summary>

**(D)** Θ(n³)

n to the power log₂ 8 is n³, which is larger than n².

</details>

**Q21.** *Notation.* Which are true?

- **A.** 3n + 5 is O(n)
- **B.** n is O(n²)
- **C.** n² is O(n)
- **D.** 5n² + n is Θ(n²)

Options:

- (A) A and D only
- (B) A and B only
- (C) A, B and D only
- (D) A only

<details><summary>Show answer</summary>

**(C)** A, B and D only

O gives an upper limit, and the limit need not be close.

</details>

**Q22.** *Subtract and conquer.* T(n) = T(n − 1) + n with T(1) = 1. What is T(10)?

- (A) 55
- (B) 100
- (C) 45
- (D) 20

<details><summary>Show answer</summary>

**(A)** 55

1 + 2 + … + 10 = 55, in general n(n + 1)/2.

</details>

## 5. Searching and sorting

[Read this topic](../paper-2/unit-07/05-searching-and-sorting.md) before you try questions 23 to 26.

**Q23.** *Binary search.* How many comparisons with items does binary search need at most in a sorted list of 1000 items?

- (A) 500
- (B) 10
- (C) 100
- (D) 9

<details><summary>Show answer</summary>

**(B)** 10

2⁹ = 512 is too small, and 2¹⁰ = 1024 is enough.

</details>

**Q24.** *Bubble sort.* How many swaps does bubble sort make for 5, 1, 4, 2?

- (A) 4
- (B) 3
- (C) 5
- (D) 6

<details><summary>Show answer</summary>

**(A)** 4

It equals the number of pairs in the wrong order: (5,1), (5,4), (5,2), (4,2).

</details>

**Q25.** *Costs.* Match each method with its worst case.

| | List I | | List II |
|---|---|---|---|
| **A** | Merge sort | **I** | O(n log n), extra memory |
| **B** | Heap sort | **II** | O(n log n), in place |
| **C** | Quick sort | **III** | O(n + k), only for small whole numbers |
| **D** | Counting sort | **IV** | O(n²), but quick on average |

Options:

- (A) A-I, B-II, C-III, D-IV
- (B) A-I, B-II, C-IV, D-III
- (C) A-IV, B-II, C-I, D-III
- (D) A-III, B-II, C-IV, D-I

<details><summary>Show answer</summary>

**(B)** A-I, B-II, C-IV, D-III

k is the size of the range of numbers.

</details>

**Q26.** *Partition.* Quick sort takes the **last** item as pivot. Which list is a bad case?

- (A) A list whose last item is the middle value
- (B) A list of two items
- (C) An already sorted list
- (D) A list in random order

<details><summary>Show answer</summary>

**(C)** An already sorted list

Each step then splits off only one item.

</details>

## 6. Design techniques

[Read this topic](../paper-2/unit-07/06-design-techniques.md) before you try questions 27 to 30.

**Q27.** *Fractional knapsack.* The capacity is 10 kg. Items (value, weight): (60, 5), (40, 4), (30, 6). What is the best value if parts are allowed?

- (A) 130
- (B) 100
- (C) 90
- (D) 105

<details><summary>Show answer</summary>

**(D)** 105

Values for 1 kg: 12, 10, 5. Take 5 kg + 4 kg + 1 kg: 60 + 40 + 5.

</details>

**Q28.** *0/1 knapsack.* The capacity is 7 kg. Items (value, weight): (10, 3), (13, 4), (18, 6). What is the best value if items cannot be cut?

- (A) 28
- (B) 23
- (C) 18
- (D) 31

<details><summary>Show answer</summary>

**(B)** 23

3 kg + 4 kg fit exactly: 10 + 13 = 23.

</details>

**Q29.** *Longest common subsequence.* How long is the longest common subsequence of STONE and LONGEST?

- (A) 4
- (B) 5
- (C) 3
- (D) 2

<details><summary>Show answer</summary>

**(C)** 3

ONE occurs in both, with gaps in LONGEST.

</details>

**Q30.** *Dynamic programming.* When does dynamic programming fit?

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

## 7. Graph algorithms

[Read this topic](../paper-2/unit-07/07-graph-algorithms.md) before you try questions 31 to 38.

**Q31.** *Dijkstra.* Roads: S–A 4, S–B 1, B–A 2, A–C 5, B–C 8. What is the shortest distance from S to C?

- (A) 8
- (B) 9
- (C) 7
- (D) 10

<details><summary>Show answer</summary>

**(A)** 8

S–B–A–C = 1 + 2 + 5 = 8. S–B–C is 9 and S–A–C is 9.

</details>

**Q32.** *Spanning tree.* Edges: AB 3, AC 1, BC 2, BD 6, CD 5. What is the weight of the minimum spanning tree?

- (A) 8
- (B) 11
- (C) 9
- (D) 6

<details><summary>Show answer</summary>

**(A)** 8

Kruskal: AC 1, BC 2, skip AB (it closes a loop), CD 5. Total 8.

</details>

**Q33.** *Which method.* A graph has some **negative** edges but no negative loop. Which method finds the shortest paths from one start?

- (A) Breadth-first search
- (B) Dijkstra
- (C) Bellman-Ford
- (D) Prim

<details><summary>Show answer</summary>

**(C)** Bellman-Ford

Dijkstra fixes a distance too early when a later edge can be negative.

</details>

**Q34.** *Structures.* Match each method with its helper.

| | List I | | List II |
|---|---|---|---|
| **A** | Breadth-first search | **I** | Queue |
| **B** | Depth-first search | **II** | Disjoint sets (union-find) |
| **C** | Kruskal | **III** | Priority queue |
| **D** | Dijkstra | **IV** | Stack |

Options:

- (A) A-I, B-II, C-III, D-IV
- (B) A-III, B-IV, C-II, D-I
- (C) A-IV, B-I, C-II, D-III
- (D) A-I, B-IV, C-II, D-III

<details><summary>Show answer</summary>

**(D)** A-I, B-IV, C-II, D-III

The helper decides which node or edge comes next.

</details>

**Q35.** *Running times.* Match each method with its time for V nodes and E edges.

| | List I | | List II |
|---|---|---|---|
| **A** | Breadth-first search | **I** | O(E log E) |
| **B** | Bellman-Ford | **II** | O(VE) |
| **C** | Floyd-Warshall | **III** | O(V + E) |
| **D** | Kruskal | **IV** | O(V³) |

Options:

- (A) A-III, B-I, C-IV, D-II
- (B) A-III, B-II, C-IV, D-I
- (C) A-II, B-IV, C-III, D-I
- (D) A-IV, B-II, C-III, D-I

<details><summary>Show answer</summary>

**(B)** A-III, B-II, C-IV, D-I

In Kruskal's method the sorting of the edges takes most of the time.

</details>

**Q36.** *Topological order.* Which statements are true?

- **A.** Only a directed graph without loops has a topological order
- **B.** It can be found with depth-first search
- **C.** It is always unique
- **D.** It takes O(V + E) time

Options:

- (A) A and B only
- (B) A, B and D only
- (C) A and D only
- (D) A, C and D only

<details><summary>Show answer</summary>

**(B)** A, B and D only

If two nodes do not depend on each other, either may come first.

</details>

**Q37.** *Kruskal.* Put the steps in order.

- **A.** Sort the edges by weight
- **B.** Keep it if it closes no loop
- **C.** Take the lightest edge not yet looked at
- **D.** Stop when V − 1 edges are kept

Options:

- (A) A, B, D, C
- (B) A, D, B, C
- (C) A, C, B, D
- (D) A, D, C, B

<details><summary>Show answer</summary>

**(C)** A, C, B, D

Taking and testing edges repeats until the tree is complete.

</details>

**Q38.** *Unique tree.* Read the assertion and the reason, then choose.

- **Assertion A:** If all edge weights are different, there is only one minimum spanning tree.
- **Reason R:** Kruskal and Prim always choose the edges in the same order.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(C)** A is true, but R is false

A is a known fact. Kruskal takes the lightest edge anywhere and Prim the lightest edge that leaves its tree, so the orders usually differ.

</details>

## 8. Complexity theory

[Read this topic](../paper-2/unit-07/08-complexity-theory.md) before you try questions 39 to 43.

**Q39.** *Classes.* Match each class with its meaning.

| | List I | | List II |
|---|---|---|---|
| **A** | P | **I** | A given answer is checked in polynomial time |
| **B** | NP | **II** | Solved in polynomial time |
| **C** | NP-hard | **III** | In NP and NP-hard |
| **D** | NP-complete | **IV** | At least as hard as every problem in NP |

Options:

- (A) A-II, B-I, C-IV, D-III
- (B) A-III, B-I, C-IV, D-II
- (C) A-III, B-II, C-IV, D-I
- (D) A-I, B-III, C-IV, D-II

<details><summary>Show answer</summary>

**(A)** A-II, B-I, C-IV, D-III

The halting problem is NP-hard but not in NP.

</details>

**Q40.** *Which is easy?.* Which problem has a known polynomial method?

- (A) Longest simple path
- (B) Travelling salesman (decision)
- (C) 3-colouring of a graph
- (D) Shortest path between two towns

<details><summary>Show answer</summary>

**(D)** Shortest path between two towns

The other three are NP-complete.

</details>

**Q41.** *Reductions.* A can be reduced to B in polynomial time. Which follow?

- **A.** If B is in P, then A is in P
- **B.** If A is in P, then B is in P
- **C.** If A is NP-hard, then B is NP-hard
- **D.** B can always be reduced to A

Options:

- (A) C only
- (B) A and B only
- (C) A and C only
- (D) A, B and C only

<details><summary>Show answer</summary>

**(C)** A and C only

The reduction shows that B is **at least as hard** as A.

</details>

**Q42.** *Vertex cover.* A graph has 12 vertices and its largest independent set has 7. How large is its smallest vertex cover?

- (A) 6
- (B) 5
- (C) 7
- (D) 12

<details><summary>Show answer</summary>

**(B)** 5

The rest of an independent set is a vertex cover: 12 − 7.

</details>

**Q43.** *Lower bound by reduction.* Comparison-based convex hull (points listed in order) needs Ω(n log n) time because

- (A) Every point must be compared with every other
- (B) It can be reduced to sorting in linear time
- (C) It is NP-hard
- (D) Sorting can be reduced to it in linear time

<details><summary>Show answer</summary>

**(D)** Placing each number x at (x, x²) gives a hull whose order sorts the numbers. A reduction in the other direction would give only an upper bound.

</details>

## 9. Advanced algorithms

[Read this topic](../paper-2/unit-07/09-advanced-algorithms.md) before you try questions 44 to 54.

**Q44.** *Euclid.* What is the greatest common divisor of 252 and 198?

- (A) 36
- (B) 6
- (C) 9
- (D) 18

<details><summary>Show answer</summary>

**(D)** 18

252 = 198 + 54, 198 = 3 × 54 + 36, 54 = 36 + 18, 36 = 2 × 18.

</details>

**Q45.** *String matching.* Match each method with its idea.

| | List I | | List II |
|---|---|---|---|
| **A** | Naive | **I** | Uses a table of the pattern's own beginnings |
| **B** | Rabin-Karp | **II** | Compares hash values first |
| **C** | KMP | **III** | Compares from the right and jumps |
| **D** | Boyer-Moore | **IV** | Tries every place |

Options:

- (A) A-IV, B-II, C-I, D-III
- (B) A-II, B-I, C-IV, D-III
- (C) A-IV, B-III, C-II, D-I
- (D) A-III, B-II, C-I, D-IV

<details><summary>Show answer</summary>

**(A)** A-IV, B-II, C-I, D-III

KMP needs O(n + m) even in the worst case.

</details>

**Q46.** *Random methods.* A method always gives the right answer, but its running time depends on chance. It is a

- (A) Monte Carlo method
- (B) greedy method
- (C) Las Vegas method
- (D) parallel method

<details><summary>Show answer</summary>

**(C)** Las Vegas method

A Monte Carlo method has a fixed time but may be wrong with a small chance.

</details>

**Q47.** *Speed-up.* A parallel method on 8 processors is 6 times as quick as the best serial one. What is its efficiency?

- (A) 48%
- (B) 75%
- (C) 60%
- (D) 133%

<details><summary>Show answer</summary>

**(B)** 75%

6/8 = 0.75.

</details>

**Q48.** *Number theory.* The multiplicative inverse of 11 modulo 26 is

- (A) 21
- (B) 19
- (C) 15
- (D) 7

<details><summary>Show answer</summary>

**(B)** 11 × 19 = 209 = 8 × 26 + 1.

</details>

**Q49.** *Fermat's theorem.* The value of 3¹⁰⁰ mod 7 is

- (A) 4
- (B) 3
- (C) 2
- (D) 1

<details><summary>Show answer</summary>

**(A)** 3⁶ ≡ 1 (mod 7) and 100 = 6 × 16 + 4. So the value is 3⁴ = 81 ≡ 4.

</details>

**Q50.** *Chinese remainder theorem.* The smallest positive x with x ≡ 2 (mod 3), x ≡ 1 (mod 4) and x ≡ 2 (mod 5) is

- (A) 5
- (B) 29
- (C) 17
- (D) 57

<details><summary>Show answer</summary>

**(C)** 17 leaves remainders 2, 1 and 2. The solution is unique modulo 60.

</details>

**Q51.** *Fast Fourier transform.* Two polynomials of degree n in coefficient form can be multiplied through the FFT in

- (A) Θ(n²)
- (B) Θ(n)
- (C) Θ(n log n)
- (D) Θ(n² log n)

<details><summary>Show answer</summary>

**(C)** Two transforms, a pointwise product in Θ(n) and one inverse transform. The simple method takes Θ(n²).

</details>

**Q52.** *Horner's rule.* How many multiplications does Horner's rule use for a general polynomial of degree 8?

- (A) 8
- (B) 7
- (C) 15
- (D) 36

<details><summary>Show answer</summary>

**(A)** Each step multiplies by x once and adds the next coefficient, so degree n needs n multiplications.

</details>

**Q53.** *Approximation algorithm.* The usual algorithm for vertex cover picks an uncovered edge and adds both ends. If the smallest cover has 12 vertices, the guaranteed limit on the size of its result is

- (A) 144 vertices
- (B) 24 vertices
- (C) 12 vertices
- (D) 18 vertices

<details><summary>Show answer</summary>

**(B)** The picked edges share no vertex, and any cover needs one end of each. So the result is at most twice the optimum.

</details>

**Q54.** *Parallel algorithms.* An algorithm has work W = 1000 and depth D = 20. The bound that Brent's theorem gives for its time on 50 processors is

- (A) 1000
- (B) 50
- (C) 20
- (D) 40

<details><summary>Show answer</summary>

**(D)** T ≤ W/p + D = 1000/50 + 20 = 40.

</details>
