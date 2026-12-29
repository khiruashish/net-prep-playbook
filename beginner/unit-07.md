# Unit 7 from zero: Data Structures and Algorithms

[All beginner lessons](README.md) · [Detailed notes for this unit](../paper-2/07-data-structures-algorithms.md)

## Arrays, stacks, queues, linked lists

*Ways of keeping data in line, like a stack of plates or a ticket queue*

A **data structure** is a way of arranging data so that it is easy to use.

- **Array:** boxes in a row, numbered from 0. Jump to any box at once, but inserting in the middle means shifting others.

**Worked example.** Address of a[i] = base + i × size. Base 1000, size 4: a[5] is at 1020.

- **2-D array, row by row:** address of a[i][j] = base + (i × columns + j) × size, counting from 0.
- **Stack:** last in, first out, like plates. **push** adds, **pop** removes. Used for undo, function calls and checking brackets.
- **Queue:** first in, first out, like a ticket line. **enqueue** at the rear, **dequeue** at the front. A **circular queue** reuses freed space. In a **priority queue** the most important goes first. A **deque** works at both ends.
- **Linked list:** each item holds its data and the address of the next, like a treasure hunt. Inserting is easy, but you cannot jump to the 10th item. **Doubly linked** also points back. **Circular** joins the last to the first.

**Expressions:** **infix** A + B, **prefix** + A B, **postfix** A B +. Computers like postfix, because it needs no brackets.

**Worked example.** Convert A + B × C to postfix. × comes first: B C ×. Then add A: A B C × +.

**Worked example.** Circular queue of size n, one place kept empty: full when (rear + 1) mod n = front; empty when front = rear.

**Exam tip.** Array access is O(1), linked list access is O(n). Inserting at the head of a linked list is O(1).

**Quick check.** Push 1, 2, 3, then pop twice. What is left?

<details>
<summary>Show the answer</summary>

1.

</details>

## Trees

*Family-tree shaped data: binary, search, AVL, B, B+, heaps, tries, forests*

A **tree** looks like a family tree upside down. The top is the **root**. Items below are **children**, and those with none are **leaves**.

**Binary tree:** at most 2 children each. With height h (a root alone has height 0) it has at most 2^(h+1) − 1 nodes. Leaves = nodes with two children + 1.

**Ways to visit:** **inorder** (left, root, right), **preorder** (root, left, right), **postorder** (left, right, root), **level order** (row by row).

**Binary search tree (BST):** smaller values on the left, larger on the right. Inorder gives sorted order.

**Worked example.** Insert 50, 30, 70, 20, 40. Inorder: 20 30 40 50 70. Preorder: 50 30 20 40 70. Postorder: 20 40 30 70 50.

If you insert sorted data, a BST becomes a straight line and slows to O(n). **Balanced trees** fix this:

- **AVL:** left and right heights differ by at most 1. Repaired by **rotations** (LL, RR, LR, RL).
- **B-tree:** many keys per node, made for disks. Order m: at most m children and m − 1 keys.
- **B+ tree:** all data in linked leaves. Used in databases.

**Heap:** a complete binary tree in which each parent is larger (**max-heap**) or smaller (**min-heap**) than its children. In an array starting at 1, the children of i are 2i and 2i + 1.

**Trie:** a tree for words, one letter per step. **Forest:** several trees.

**Exam tip.** Inorder with preorder, or inorder with postorder, fixes one binary tree. Preorder with postorder alone usually does not. Number of BSTs with n keys: (2n)! / ((n+1)! n!). For 3 keys it is 5.

**Quick check.** A binary tree has 10 leaves. How many nodes have two children?

<details>
<summary>Show the answer</summary>

9.

</details>

## Graphs and hashing

*Networks of points, and finding data instantly from a computed address*

**Storing a graph:**

- **Adjacency matrix:** a table of 0s and 1s. Fast check for one edge, but uses V² space. Good for many edges.
- **Adjacency list:** for each dot, a list of neighbours. Uses V + E space. Good for few edges.

**Hashing** finds data almost at once. A **hash function** turns a key into a position, as a coat-check number tells you the hook.

**Worked example.** h(k) = k mod 10. Key 57 goes to place 7. Key 87 also goes to 7. This is a **collision**.

**Fixing collisions:**

- **Chaining:** each place keeps a list.
- **Linear probing:** try the next place, and the next. It causes crowds, called **primary clustering**.
- **Quadratic probing:** jump 1, 4, 9 … places. It causes milder **secondary clustering**.
- **Double hashing:** use a second function for the jump.

**Worked example.** Table size 7, linear probing, insert 10, 17, 3. 10 mod 7 = 3. 17 mod 7 = 3, taken, so 4. 3 mod 7 = 3, taken, 4 taken, so 5.

**Load factor α** = items ÷ places. More than about 0.7 with probing makes it slow, so we make a bigger table (**rehash**).

**Hash functions:** division, mid-square, folding and multiplication. A prime table size usually spreads keys better.

**Disjoint sets (union-find):** quickly answers "are these two in the same group?". Used by Kruskal's algorithm.

**Exam tip.** Average search is O(1), worst case O(n), when all keys collide.

**Quick check.** 30 items in a table of 50 places. Load factor?

<details>
<summary>Show the answer</summary>

0.6.

</details>

## Performance analysis

*How time grows with input: big O, omega, theta, recurrences, master theorem*

We compare methods by how the work **grows** as the input grows, not by seconds on one machine.

- **Big O (O):** an upper limit; grows no faster than this.
- **Omega (Ω):** a lower limit; grows at least this fast.
- **Theta (Θ):** both, so the exact growth.

**From fast to slow:** 1 &lt; log n &lt; √n &lt; n &lt; n log n &lt; n² &lt; n³ &lt; 2ⁿ &lt; n! &lt; nⁿ.

**How to count:** one simple step is O(1). A loop to n is O(n). A loop inside a loop is O(n²). Halving each time is O(log n). Keep the biggest part and drop constants: 3n² + 5n + 2 is O(n²).

**Worked example.** for (i = 1; i &lt; n; i = i \* 2) takes values 1, 2, 4, 8 …, so it runs about log₂ n times: O(log n).

**Recurrence:** a formula for methods that call themselves.

**Master theorem** for T(n) = a T(n/b) + f(n). Compare f(n) with n^(log_b a):

- f is smaller: T = Θ(n^(log_b a)).
- They are equal: T = Θ(n^(log_b a) × log n).
- f is larger (and well behaved): T = Θ(f(n)).

**Worked example.** Merge sort: T(n) = 2T(n/2) + n. n^(log₂2) = n, equal, so Θ(n log n).

**Worked example.** Binary search: T(n) = T(n/2) + 1. n⁰ = 1, equal, so Θ(log n).

**Worked example.** T(n) = 4T(n/2) + n. n^(log₂4) = n², which is larger than n, so Θ(n²).

**Best, average and worst case** describe different inputs. **Amortized** cost is the average over many steps.

**Exam tip.** T(n) = T(n − 1) + n gives Θ(n²). T(n) = 2T(n − 1) + 1 gives Θ(2ⁿ).

**Quick check.** Which grows faster, n log n or n²?

<details>
<summary>Show the answer</summary>

n².

</details>

## Searching and sorting

*Linear and binary search; bubble, insertion, merge, quick, heap, radix sort*

**Searching**

- **Linear search:** look one by one. O(n). Works on any list.
- **Binary search:** needs a sorted list. Look at the middle, throw away half, repeat. O(log n). It is how you find a word in a dictionary.

**Worked example.** 1000 sorted items: binary search needs at most 10 looks, because 2¹⁰ = 1024.

**Sorting**

- **Bubble:** swap neighbours that are out of order. O(n²), best O(n) if you stop early.
- **Selection:** find the smallest, put it first. O(n²) always, but few swaps.
- **Insertion:** place each item into its spot, like cards in hand. O(n²), best O(n). Good for nearly sorted lists.
- **Merge:** split in half, sort each, join. O(n log n) always. Needs O(n) extra space.
- **Quick:** choose a **pivot**, smaller to the left, larger to the right, repeat. Average O(n log n), worst O(n²).
- **Heap:** build a heap and take out the top each time. O(n log n), no extra space.
- **Counting** and **radix:** sort by digits without comparing. About O(n) for small ranges.

**Worked example.** Insertion sort on 5, 2, 4: start 5. Insert 2: 2 5. Insert 4: 2 4 5.

**Stable** sorts keep the order of equal items: bubble, insertion, merge, counting, radix. **Not stable:** selection, quick, heap. **In-place** means little extra space.

**Exam tip.** No comparison sort can beat O(n log n) in the worst case. Quick sort's worst case with a first-item pivot is an already sorted list. Building a heap takes O(n).

**Quick check.** Which sort is stable and always O(n log n)?

<details>
<summary>Show the answer</summary>

Merge sort.

</details>

## Design techniques

*Divide and conquer, greedy, dynamic programming, backtracking, branch and bound*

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

## Graph algorithms

*BFS, DFS, Dijkstra, Bellman-Ford, spanning trees, maximum flow*

**Visiting every dot**

- **BFS** (breadth first): all near neighbours first, then farther. Uses a **queue**. Finds the shortest path when all edges count the same.
- **DFS** (depth first): go as deep as you can, then step back. Uses a **stack** or recursion. Finds loops and gives a **topological order** (tasks before those that depend on them). Both take O(V + E).

**Shortest paths**

- **Dijkstra:** from one start, no negative edges. Greedy.
- **Bellman-Ford:** allows negative edges and detects negative loops. O(VE).
- **Floyd-Warshall:** between all pairs. O(V³).

**Worked example.** Edges A–B 4, A–C 1, C–B 2, B–D 5. Dijkstra from A: C = 1, then B = min(4, 1 + 2) = 3, then D = 3 + 5 = 8.

**Minimum spanning tree (MST):** join all dots at the least total cost with no loop, like laying cable between villages.

- **Kruskal:** take the cheapest edge that makes no loop. O(E log E).
- **Prim:** grow one tree by its cheapest outgoing edge.

**Worked example.** The same graph: Kruskal takes A–C 1, C–B 2, skips A–B 4 (loop), takes B–D 5. Total 8.

**Maximum flow:** how much can go from source to sink through pipes with limits. **Ford-Fulkerson** keeps adding paths. **Max-flow min-cut theorem:** the largest flow equals the smallest cut.

**Exam tip.** An MST has V − 1 edges. If all edge costs differ, there is only one MST.

**Quick check.** Which algorithm handles negative edges from one start?

<details>
<summary>Show the answer</summary>

Bellman-Ford.

</details>

## Complexity theory

*Which problems are hard: P, NP, NP-complete, reductions, Cook’s theorem*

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

## Advanced algorithms

*Number theory, polynomials and FFT, string matching, parallel, approximation and randomized methods*

**Number theory.** **Euclid's algorithm** finds the greatest common divisor (GCD) by repeated remainders.

**Worked example.** GCD(48, 18): 48 mod 18 = 12, 18 mod 12 = 6, 12 mod 6 = 0. Answer 6.

**Modular power:** to find 3⁵ mod 7, square step by step: 3² = 2, 3⁴ = 4, so 3⁵ = 4 × 3 = 12 = 5 (mod 7).

**Polynomials and FFT:** multiplying two polynomials directly takes O(n²). The **fast Fourier transform** does it in O(n log n).

**String matching:** find a word inside a text of length n; the word has length m.

- **Naive:** try every place. O(nm).
- **Rabin-Karp:** compare hash values first. Average O(n + m).
- **KMP:** when a mismatch happens, use what is already known, and never go back in the text. O(n + m).
- **Boyer-Moore:** compares from the right end and can skip far.

**Worked example.** KMP prefix table for ABAB: 0, 0, 1, 2. After matching ABAB, the last AB is also the beginning AB.

**Parallel algorithms:** many processors together. **PRAM** is the model: EREW (one reader, one writer), CREW, CRCW. **Speed-up** = time alone ÷ time together. **Efficiency** = speed-up ÷ processors.

**Approximation:** for hard problems, accept a nearly best answer with a promise. Vertex cover has a method at most 2 times the best.

**Randomized:** uses chance. **Las Vegas** is always right, but its time varies (random quick sort). **Monte Carlo** has a fixed time, but may be wrong rarely (primality test).

**Exam tip.** Sorting networks compare fixed pairs. **0–1 principle:** if a network sorts every list of 0s and 1s, it sorts everything.

**Quick check.** 4 processors give a speed-up of 3. Efficiency?

<details>
<summary>Show the answer</summary>

75%.

</details>

[Previous unit](unit-06.md) · [Next unit](unit-08.md)
