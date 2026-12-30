# Trees

[Unit 7: Data Structures and Algorithms](../07-data-structures-algorithms.md)

*Family-tree shaped data: binary, search, AVL, B, B+, heaps, tries, forests*

**Exam weight:** 43 questions in 18 of 19 past papers ([compare topics](../../previous-papers/most-asked-topics.md)).

## Learn

### The basics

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

**Asked in:** [December 2024](../../previous-papers/2024.md?id=december-2024) Q30, Q67.

### Tree words and counts

**Depth** is the distance from the root. **Height** is the longest way down. **Full:** every node has 0 or 2 children. **Complete:** filled row by row from the left. **Perfect:** all rows full.

**Worked example.** A complete binary tree with 100 nodes: height = ⌊log₂ 100⌋ = 6. It has 50 leaves.

**Worked example.** Shapes of binary trees with n nodes: Catalan number. For n = 4 it is 14. With labels, multiply by n!.

### Counting nodes and leaves

- **Strictly (full) binary tree** with L leaves: 2L − 1 nodes. = 12 leaves: 23 nodes.
- **Full m-ary tree** with i inner nodes: mi + 1 nodes and (m − 1)i + 1 leaves. = m = 3, i = 5: 16 nodes, 11 leaves.
- **Heap stored from place 1:** parent of i is ⌊i/2⌋. **From place 0:** ⌊(i − 1)/2⌋.

**Worked example.** Height of a BST from 8, 3, 10, 1, 6, 14, 4: 8 → 3 → 6 → 4 gives height **3** (counting edges).

**A BST from its postorder alone:** sort it to get the inorder. The two together fix the tree. So the inorder of any BST is simply the sorted list.

**Asked in:** [December 2016](../../previous-papers/december-2016-paper-2.md) Q23; [November 2017](../../previous-papers/november-2017-paper-2.md) Q21, Q22, Q25; [July 2018](../../previous-papers/july-2018-paper-2.md) Q22, Q26, Q29; [December 2018](../../previous-papers/2018.md?id=december-2018) Q26; [November 2020](../../previous-papers/2020.md?id=november-2020) Q23.

### Rebuilding a tree, worked

Inorder: D B E A C. Preorder: A B D E C.

1. The first in preorder is the root: **A**.
2. In inorder, left of A is D B E and right is C.
3. For the left part, preorder is B D E, so its root is **B**, with D on the left and E on the right.

```mermaid
flowchart TD
  A --> B
  A --> C
  B --> D
  B --> E
```

**Asked in:** [September 2022](../../previous-papers/2022.md?id=september-2022) Q58; [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) Q87.

### Forest and general trees

A **forest** is a set of separate trees. Any forest can become one binary tree with **left child, right sibling**: the left pointer goes to the first child and the right pointer to the next brother.

### Threaded binary tree

A binary tree with n nodes has 2n pointers, but only n − 1 are used. So n + 1 are empty. **Threads** use these empty pointers to show the next or previous node in inorder. You can then walk through the tree without a stack or recursion.

### Binary search tree: insert and delete

```mermaid
flowchart TD
  A((50)) --> B((30))
  A --> C((70))
  B --> D((20))
  B --> E((40))
  C --> F((60))
  C --> G((80))
```

To insert, compare and go left or right until there is a free place. To delete:

- **Leaf:** remove it.
- **One child:** the child takes its place.
- **Two children:** copy the **inorder successor** (smallest on the right) and delete that one instead.

**Worked example.** Insert 50, 30, 70, 60, 80. Delete 50: the successor is 60, so 60 becomes the root.

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q25; [December 2023](../../previous-papers/2023.md?id=december-2023) Q3; [June 2026](../../previous-papers/2026.md?id=june-2026) Q108, Q112.

### AVL rotations, worked

**Balance factor** = height of left − height of right. It must be −1, 0 or 1.

```mermaid
flowchart TD
  A{"Where was the item added?"} -->|"Left-Left"| R["One right rotation"]
  A -->|"Right-Right"| L["One left rotation"]
  A -->|"Left-Right"| X["Left, then right"]
  A -->|"Right-Left"| Y["Right, then left"]
```

| Case | Insert | Fix |
|---|---|---|
| LL | 30, 20, 10 | Rotate right; 20 on top |
| RR | 10, 20, 30 | Rotate left; 20 on top |
| LR | 30, 10, 20 | Left, then right; 20 on top |
| RL | 10, 30, 20 | Right, then left; 20 on top |

**Worked example.** Fewest nodes in an AVL tree of height h: N(h) = N(h − 1) + N(h − 2) + 1. With N(0) = 1 and N(1) = 2, we get 4, 7, 12, 20 for h = 2 to 5.

**Asked in:** [September 2022](../../previous-papers/2022.md?id=september-2022) Q59; [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q25, Q56.

### Red-black trees and other balanced trees

A **red-black tree** is a BST with colours:

1. Every node is red or black; the root is black.
2. Empty leaves count as black.
3. A red node has black children (no two reds in a row).
4. Every path from a node down to a leaf has the same number of black nodes.

So the longest path is at most twice the shortest, and height ≤ 2 log₂(n + 1). Search, insert and delete take O(log n). It is less strictly balanced than AVL, so it needs fewer rotations when changing; AVL is quicker for searching.

**Splay tree:** moves the last used item to the root; O(log n) on average over many steps. **2-3 tree:** a B tree of order 3. **Treap:** BST with random priorities.

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q33; [November 2021](../../previous-papers/2021.md?id=november-2021) Q44; [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) Q60; [December 2024](../../previous-papers/2024.md?id=december-2024) Q81; [June 2025](../../previous-papers/2025.md?id=june-2025) Q23.

### B tree, B+ tree and B\* tree

Made for disks, where one node = one block. A **B tree of order m**: at most m children, at least ⌈m/2⌉ (except the root), and all leaves on one level.

**Insert:** add to a leaf. If it is too full, split it and send the middle key up.

**Worked example.** Order 3 (at most 2 keys). Insert 10, 20: [10 20]. Insert 30: split; 20 goes up with 10 and 30 below.

| | B tree | B+ tree | B\* tree |
|---|---|---|---|
| Data pointers | Every node | Leaves only | As in B or B+ |
| Leaves linked | No | Yes | |
| Nodes at least | Half full | Half full | Two-thirds full |
| Range search | Slow | Quick | |

**Worked example.** Block 1024 bytes, key 10, block pointer 6. An inner B+ node with p children: 6p + 10(p − 1) ≤ 1024, so p ≤ 64.6 and **p = 64**.

**Asked in:** [December 2019](../../previous-papers/2019.md?id=december-2019) Q38; [September 2022](../../previous-papers/2022.md?id=september-2022) Q55; [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) Q89.

### B+ tree by insertion, worked

Order: at most 3 pointers, so at most 2 keys in a node. Insert 10, 20, 30, 40.

1. [10 20].
2. Insert 30: split into [10] and [20 30]; copy 20 up.
3. Insert 40: [20 30 40] is too full: [20] and [30 40]; copy 30 up. Root [20 30], leaves [10] [20] [30 40].

In a B+ tree a leaf split **copies** the key up. In a B tree the key **moves** up.

**Worked example.** Leaf order: block 512 bytes, key 9, data pointer 7, next-leaf pointer 6. 16p + 6 ≤ 512, so p = **31**.

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q12; [December 2016](../../previous-papers/december-2016-paper-2.md) Q20; [June 2023](../../previous-papers/2023.md?id=june-2023) Q17.

### Heaps, worked

Build a max-heap from 4, 10, 3, 5, 1. Children of place i are 2i and 2i + 1.

1. Last parent is place 2 (value 10) with children 5 and 1: fine.
2. Place 1 (value 4) with children 10 and 3: swap with 10.
3. Now 4 is at place 2 with children 5 and 1: swap with 5.

Result: **10, 5, 3, 4, 1**.

**Insert:** add at the end and move up. **Remove the top:** put the last item on top and move down. Building by moving down takes O(n); by inserting one at a time O(n log n).

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q22; [November 2020](../../previous-papers/2020.md?id=november-2020) Q24.

### How many nodes can have height h in a heap?

The height of a leaf is 0. In a heap with n items, at most **⌈n/2^(h + 1)⌉** nodes have height h.

| n = 10 | Limit | Really |
|---|---|---|
| Height 0 | ⌈10/2⌉ = 5 | 5 |
| Height 1 | ⌈10/4⌉ = 3 | 3 |
| Height 2 | ⌈10/8⌉ = 2 | 1 |
| Height 3 | ⌈10/16⌉ = 1 | 1 |

Most nodes are low and have little work, which is why **building a heap** takes only O(n) time, not O(n log n).

**Asked in:** [September 2022](../../previous-papers/2022.md?id=september-2022) Q54.

### AVL limits, word trees and heap insert

**How many can be added without more height?** An AVL tree of height h holds at most 2^(h+1) − 1 nodes. Example: Height 3, now 9 nodes: up to 15 − 9 = 6 more.

**Heights:** AVL ≤ 1.44 log₂ n; red-black ≤ 2 log₂(n + 1). So AVL trees are flatter.

**BST of words:** compare in dictionary order. Example: Insert mango, apple, pear, banana, plum. mango (level 0); apple, pear (1); banana, plum (2).

**Leaves of a full 4-ary tree with n nodes:** (3n + 1)/4. Example: 13 nodes: 10 leaves.

**Insert in a min-heap:** put it at the end; while it is smaller than its parent, swap. Example: 5 into [3, 8, 6, 12]: it lands under 8; 5 &lt; 8, swap; 5 > 3, stop: [3, 5, 6, 12, 8].

**Asked in:** [June 2023](../../previous-papers/2023.md?id=june-2023) Q21; [June 2026](../../previous-papers/2026.md?id=june-2026) Q106, Q108, Q110, Q111.

### 2-3-4 trees, labelled trees and weighted paths

A **2-3-4 tree** (B-tree of order 4) and a **red-black tree** are two pictures of the same thing.

**How many binary trees with n nodes?** Shapes: C(2n, n)/(n + 1). With labels: × n!. Example: n = 3: 5 shapes, 30 labelled trees; binary search trees: 5.

**Smallest weighted path:** join the two smallest weights again and again (Huffman); the answer is the sum of the joined values. Example: 2, 3, 5, 7: 5, 10, 17: total **32**.

**Join two balanced search trees** with m and n items: write both in order, merge, build again: O(m + n).

**Asked in:** [November 2021](../../previous-papers/2021.md?id=november-2021) Q43; [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q27, Q42; [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) Q25; [December 2023](../../previous-papers/2023.md?id=december-2023) Q28.

## Exam notes

A shorter, denser version of the topic with rules, tables and traps. Read it after the lesson, and again when you revise.

### Binary trees

**Start here.** A tree is a family chart with one ancestor at the top. In a binary tree each node has at most two children, and *left* and *right* are different places.

| Fact (height h counted in edges) | Value |
|---|---|
| Most nodes at level i (root = 0) | 2ⁱ |
| Most nodes in the tree | 2^(h + 1) − 1 |
| Fewest nodes | h + 1 |
| Height of a complete tree with n nodes | ⌊log₂ n⌋ |
| Leaves | nodes with two children + 1 |
| Null links | n + 1 |

**Why leaves = two-child nodes + 1?** A tree with n nodes has n − 1 edges. Edges are also n₁ + 2n₂, and n = n₀ + n₁ + n₂. Subtract to get n₀ = n₂ + 1.

**Full:** each node has 0 or 2 children. **Complete:** every level is filled except perhaps the last, which fills from the left. **Perfect:** all levels are full.

**Rebuild from traversals.** Preorder gives the root; inorder splits left and right. *Example:* preorder F B A D G, inorder A B D F G. The root is F, the left part is {A, B, D} with root B, and the right is G. Inorder is needed: preorder with postorder is unique only for *full* trees.

### Forests

A forest is a set of trees. Turn it into one binary tree by the rule **left = first child, right = next sibling**. The roots of the trees are treated as siblings. Preorder is the same in both forms.

### Threaded binary trees

**Start here.** n + 1 links are null. Use them to point to the next node in inorder, so you can walk the tree **without a stack or recursion**.

```mermaid
flowchart TD
  D((D)) --> B((B))
  D --> F((F))
  B --> A((A))
  B --> C((C))
  A -.->|thread| B
  C -.->|thread| D
```

A null right link becomes a *thread* to the inorder successor; in a two-way threaded tree a null left link points to the predecessor. One extra bit tells a thread from a real child.

### Binary search trees

**Start here.** Smaller keys go left and larger go right, at *every* node. Searching is like opening a dictionary in the middle.

**Delete a node**

1. Leaf: remove it.
2. One child: put the child in its place.
3. Two children: copy the **inorder successor** (smallest key on the right) and delete that node instead.

All operations take O(h). Inserting sorted keys makes a chain with h = n − 1. The number of BST shapes for n keys is the Catalan number: 1, 2, 5, 14, 42.

### AVL trees

**Start here.** An AVL tree repairs itself so that it never becomes a chain. The heights of the two sides of each node may differ by at most 1.

| Case | Where the new node went | Repair |
|---|---|---|
| LL | Left of left child | One right rotation |
| RR | Right of right child | One left rotation |
| LR | Right of left child | Left, then right |
| RL | Left of right child | Right, then left |

**Worked example.** Insert 10, 20, 30, 40, 50, 25.

- After 30: RR at 10, so 20 becomes the root.
- After 50: RR at 30, so 40 goes above 30 and 50.
- After 25: the root 20 is too heavy on the right, but 25 is on the *left* of 40. This is RL.

```mermaid
flowchart TD
  A((30)) --> B((20))
  A --> C((40))
  B --> D((10))
  B --> E((25))
  C ~~~ X[ ]
  C --> F((50))
  style X fill:none,stroke:none
```

- Fewest nodes for height h: N(h) = N(h − 1) + N(h − 2) + 1, giving 1, 2, 4, 7, 12, 20. So 7 is the least for height 3.
- Insertion needs **at most one** repair (single or double). Deletion may need O(log n).

**Red-black trees** are less strictly balanced (height ≤ 2 log₂(n + 1)), so they rotate less on updates. Java's `TreeMap` uses one.

### Heaps

**Start here.** A heap is a complete tree in which every parent is at least as large as its children (max-heap). Only the top is known; the rest is not sorted. It fits in an array with no pointers.

> Index from 1: parent of i is ⌊i/2⌋; children are 2i and 2i + 1.

**Worked example: build a max-heap** from 4, 10, 3, 5, 1. Start at the last parent, position 2: 10 ≥ 5 and 1, so it is fine. Position 1: 4 < 10, so swap; now 4 < 5, so swap again. Result: **10, 5, 3, 4, 1**.

```mermaid
flowchart TD
  A((10)) --> B((5))
  A --> C((3))
  B --> D((4))
  B --> E((1))
```

- **Bottom-up build is O(n)**, because most nodes are near the bottom and move little. Inserting one at a time is O(n log n).
- The leaves are at positions ⌊n/2⌋ + 1 to n. The smallest item of a max-heap is one of them.

### B-trees

**Start here.** A disk read is slow, and brings a whole block. So put many keys in one node: the tree becomes very flat and needs few reads.

A B-tree of **order m** (at most m children):

- each node has at most m − 1 keys;
- each node except the root has at least ⌈m/2⌉ − 1 keys;
- all leaves are on the same level.

**Worked example.** Order 3, so at most 2 keys. Insert 10, 20, 30, 40, 50.

- 10, 20 fill the root. 30 overflows it, so the middle key **20** moves up.
- 30, 40 share a leaf. 50 overflows it, so **40** moves up.

```mermaid
flowchart TD
  R["20 | 40"] --> A["10"]
  R --> B["30"]
  R --> C["50"]
```

A B-tree grows at the **root**, which is why the leaves stay level.

### B, B+ and B* compared

| | B-tree | B+ tree | B* tree |
|---|---|---|---|
| Records are in | All nodes | Leaves only | As in the B-tree |
| Keys repeated | No | Yes, inner keys are signposts | No |
| Leaves linked | No | **Yes** | No |
| Least filling | 1/2 | 1/2 | **2/3** |
| Range query | Moves up and down | One search, then along the leaves | As in the B-tree |

Databases prefer B+ trees: inner nodes hold only keys, so they have more branches and less height.

**Order from block size.** Block 512 bytes, key 8, block pointer 4. For an inner B+ node: 4p + 8(p − 1) ≤ 512, so p ≤ 520/12 = 43.3, giving **p = 43**.

**Trap.** "Order" has two meanings. Some books (CLRS) use *minimum degree t*: t − 1 to 2t − 1 keys. Read the definition in the question.

### Expert notes

- **Splay trees** store no balance data. They bring the used node to the root; O(log n) amortised.
- **Huffman trees** are explained in [graph theory](../unit-01/06-graph-theory.md).
- **Tries** search in O(length of key), whatever the number of keys.

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

1. A binary tree has 15 leaves. How many nodes have two children?
2. What is the least number of nodes in an AVL tree of height 4 (edges)?
3. What is the most number of keys in a B-tree of order 4 and height 2 (root at 0)?
4. Is 90, 60, 80, 20, 70 a max-heap?

<details>
<summary>Show answers</summary>

1. **14**.
2. **12**.
3. **63**. 4³ − 1.
4. **No**. 70 at position 5 is under 60 at position 2.

</details>

### Questions

Original practice questions, not previous-year questions.

**Q1.** *Nodes from height.* The height of a tree with only a root is 0. What is the largest number of nodes in a binary tree of height 4?

- (A) 16
- (B) 15
- (C) 32
- (D) 31

<details><summary>Show answer</summary>

**(D)** 31

1 + 2 + 4 + 8 + 16 = 2⁵ − 1 = 31.

</details>

**Q2.** *Smallest AVL tree.* The height of one node is 0. What is the smallest number of nodes in an AVL tree of height 4?

- (A) 31
- (B) 12
- (C) 7
- (D) 20

<details><summary>Show answer</summary>

**(B)** 12

N(h) = N(h − 1) + N(h − 2) + 1: 1, 2, 4, 7, 12.

</details>

**Q3.** *Rebuild from two orders.* Inorder is D B E A C F and preorder is A B D E C F. What is postorder?

- (A) D E B C F A
- (B) E D B F C A
- (C) D E B F C A
- (D) D B E F C A

<details><summary>Show answer</summary>

**(C)** D E B F C A

A is the root. Left part D B E has root B. Right part C F has root C with F on its right. Postorder: D E B, F C, A.

</details>

**Q4.** *Search tree shapes.* How many different binary search trees can store the keys 1, 2, 3, 4?

- (A) 14
- (B) 5
- (C) 16
- (D) 24

<details><summary>Show answer</summary>

**(A)** 14

C(8, 4)/5 = 70/5 = 14.

</details>

**Q5.** *Heap array.* A max-heap is stored as [50, 30, 40, 10, 20, 35]. After the largest item is removed, what is the array?

- (A) [40, 30, 20, 10, 35]
- (B) [40, 35, 30, 10, 20]
- (C) [40, 30, 35, 10, 20]
- (D) [35, 30, 40, 10, 20]

<details><summary>Show answer</summary>

**(C)** [40, 30, 35, 10, 20]

Put the last item, 35, at the top. Its larger child is 40, so they swap. 35 has no larger child now.

</details>

**Q6.** *B-trees.* Which statements are true for a B-tree of order m (at most m children)?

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

**Q7.** *Rotations.* A new key makes an AVL node unbalanced. Match the place of the new key with the repair.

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

**Q8.** *Sorted input.* Read the assertion and the reason, then choose.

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

**Q9.** *B-star tree.* Apart from the root, the nodes of a B\* tree are kept at least about

- (A) Completely full
- (B) Three quarters full
- (C) Half full
- (D) Two thirds full

<details><summary>Show answer</summary>

**(D)** A full node first shares keys with a sibling. Two full nodes are then split into three.

</details>

**Q10.** *B-tree.* What is the largest number of keys in a B-tree of order 4 (at most 4 children) and height 2, with the root at height 0?

- (A) 255
- (B) 21
- (C) 64
- (D) 63

<details><summary>Show answer</summary>

**(D)** There are 1 + 4 + 16 = 21 nodes with 3 keys each. That is also 4³ − 1.

</details>

## Past papers

33 questions on this topic since December 2018. The numbers follow the copies named on the [past papers page](../../previous-papers/README.md); open a session to see the matching sub-topic.

| Session | Question numbers |
|---|---|
| [June 2026](../../previous-papers/2026.md?id=june-2026) | 106, 108, 110, 111, 112 |
| [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) | 87, 89 |
| [June 2025](../../previous-papers/2025.md?id=june-2025) | 23 |
| [December 2024](../../previous-papers/2024.md?id=december-2024) | 30, 67, 81 |
| [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) | 60 |
| [December 2023](../../previous-papers/2023.md?id=december-2023) | 3, 28 |
| [June 2023](../../previous-papers/2023.md?id=june-2023) | 17, 21 |
| [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) | 25 |
| [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) | 25, 27, 42, 56 |
| [September 2022](../../previous-papers/2022.md?id=september-2022) | 54, 55, 58, 59 |
| [November 2021](../../previous-papers/2021.md?id=november-2021) | 43, 44 |
| [November 2020](../../previous-papers/2020.md?id=november-2020) | 23, 24 |
| [December 2019](../../previous-papers/2019.md?id=december-2019) | 38 |
| [December 2018](../../previous-papers/2018.md?id=december-2018) | 22, 25, 26 |

### Official papers, 2016 to 2018

These have explained answers on this site.

[December 2016, Paper 2](../../previous-papers/december-2016-paper-2.md)

- Q20: Order of a B+ tree leaf: 1 KB block, 7-byte pointer, 14-byte key.
- Q23: Which tree is a valid max-heap?

[December 2016, Paper 3](../../previous-papers/december-2016-paper-3.md)

- Q12: B+ tree with 3 pointers after eight insertions.
- Q33: Operations on a red-black tree.

[November 2017, Paper 2](../../previous-papers/november-2017-paper-2.md)

- Q21: Parent index in a heap stored from 1.
- Q22: Height of a BST from 10, 1, 3, 5, 15, 12, 16.
- Q25: In-order of a BST from its postorder.

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q22: Build a max-heap from ten given numbers. Depth, and the root's right child?
- Q26: Strictly binary tree with 19 leaves. Nodes?
- Q29: 5-ary tree with 8 internal nodes. Leaves?
