# Trees

[Back to Unit 7 lessons](../unit-07.md) · [Detailed notes for this unit](../../paper-2/07-data-structures-algorithms.md)

*Family-tree shaped data: binary, search, AVL, B, B+, heaps, tries, forests*

**In this lesson:** the basics; Tree words and counts; Rebuilding a tree, worked; Forest and general trees; Threaded binary tree; Binary search tree: insert and delete; AVL rotations, worked; B tree, B+ tree and B\* tree; Heaps, worked; Counting nodes and leaves; Red-black trees and other balanced trees; B+ tree by insertion, worked; AVL limits, word trees and heap insert; 2-3-4 trees, labelled trees and weighted paths; How many nodes can have height h in a heap?.

**Exam weight:** 43 questions in 18 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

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

**Asked in:** [December 2024](../../previous-papers/sessions/december-2024.md) Q30, Q67.

## Tree words and counts

**Depth** is the distance from the root. **Height** is the longest way down. **Full:** every node has 0 or 2 children. **Complete:** filled row by row from the left. **Perfect:** all rows full.

**Worked example.** A complete binary tree with 100 nodes: height = ⌊log₂ 100⌋ = 6. It has 50 leaves.

**Worked example.** Shapes of binary trees with n nodes: Catalan number. For n = 4 it is 14. With labels, multiply by n!.

## Rebuilding a tree, worked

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

**Asked in:** [September 2022](../../previous-papers/sessions/september-2022.md) Q58; [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q87.

## Forest and general trees

A **forest** is a set of separate trees. Any forest can become one binary tree with **left child, right sibling**: the left pointer goes to the first child and the right pointer to the next brother.

## Threaded binary tree

A binary tree with n nodes has 2n pointers, but only n − 1 are used. So n + 1 are empty. **Threads** use these empty pointers to show the next or previous node in inorder. You can then walk through the tree without a stack or recursion.

## Binary search tree: insert and delete

To insert, compare and go left or right until there is a free place. To delete:

- **Leaf:** remove it.
- **One child:** the child takes its place.
- **Two children:** copy the **inorder successor** (smallest on the right) and delete that one instead.

**Worked example.** Insert 50, 30, 70, 60, 80. Delete 50: the successor is 60, so 60 becomes the root.

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q25; [December 2023](../../previous-papers/sessions/december-2023.md) Q3; [June 2026](../../previous-papers/sessions/june-2026.md) Q108, Q112.

## AVL rotations, worked

**Balance factor** = height of left − height of right. It must be −1, 0 or 1.

| Case | Insert | Fix |
|---|---|---|
| LL | 30, 20, 10 | Rotate right; 20 on top |
| RR | 10, 20, 30 | Rotate left; 20 on top |
| LR | 30, 10, 20 | Left, then right; 20 on top |
| RL | 10, 30, 20 | Right, then left; 20 on top |

**Worked example.** Fewest nodes in an AVL tree of height h: N(h) = N(h − 1) + N(h − 2) + 1. With N(0) = 1 and N(1) = 2, we get 4, 7, 12, 20 for h = 2 to 5.

**Asked in:** [September 2022](../../previous-papers/sessions/september-2022.md) Q59; [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q25, Q56.

## B tree, B+ tree and B\* tree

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

**Asked in:** [December 2019](../../previous-papers/sessions/december-2019.md) Q38; [September 2022](../../previous-papers/sessions/september-2022.md) Q55; [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q89.

## Heaps, worked

Build a max-heap from 4, 10, 3, 5, 1. Children of place i are 2i and 2i + 1.

1. Last parent is place 2 (value 10) with children 5 and 1: fine.
2. Place 1 (value 4) with children 10 and 3: swap with 10.
3. Now 4 is at place 2 with children 5 and 1: swap with 5.

Result: **10, 5, 3, 4, 1**.

**Insert:** add at the end and move up. **Remove the top:** put the last item on top and move down. Building by moving down takes O(n); by inserting one at a time O(n log n).

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q22; [November 2020](../../previous-papers/sessions/november-2020.md) Q24.

## Counting nodes and leaves

- **Strictly (full) binary tree** with L leaves: 2L − 1 nodes. = 12 leaves: 23 nodes.
- **Full m-ary tree** with i inner nodes: mi + 1 nodes and (m − 1)i + 1 leaves. = m = 3, i = 5: 16 nodes, 11 leaves.
- **Heap stored from place 1:** parent of i is ⌊i/2⌋. **From place 0:** ⌊(i − 1)/2⌋.

**Worked example.** Height of a BST from 8, 3, 10, 1, 6, 14, 4: 8 → 3 → 6 → 4 gives height **3** (counting edges).

**A BST from its postorder alone:** sort it to get the inorder. The two together fix the tree. So the inorder of any BST is simply the sorted list.

**Asked in:** [December 2016](../../previous-papers/december-2016-paper-2.md) Q23; [November 2017](../../previous-papers/november-2017-paper-2.md) Q21, Q22, Q25; [July 2018](../../previous-papers/july-2018-paper-2.md) Q22, Q26, Q29; [December 2018](../../previous-papers/sessions/december-2018.md) Q26; [November 2020](../../previous-papers/sessions/november-2020.md) Q23.

## Red-black trees and other balanced trees

A **red-black tree** is a BST with colours:

1. Every node is red or black; the root is black.
2. Empty leaves count as black.
3. A red node has black children (no two reds in a row).
4. Every path from a node down to a leaf has the same number of black nodes.

So the longest path is at most twice the shortest, and height ≤ 2 log₂(n + 1). Search, insert and delete take O(log n). It is less strictly balanced than AVL, so it needs fewer rotations when changing; AVL is quicker for searching.

**Splay tree:** moves the last used item to the root; O(log n) on average over many steps. **2-3 tree:** a B tree of order 3. **Treap:** BST with random priorities.

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q33; [November 2021](../../previous-papers/sessions/november-2021.md) Q44; [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q60; [December 2024](../../previous-papers/sessions/december-2024.md) Q81; [June 2025](../../previous-papers/sessions/june-2025.md) Q23.

## B+ tree by insertion, worked

Order: at most 3 pointers, so at most 2 keys in a node. Insert 10, 20, 30, 40.

1. [10 20].
2. Insert 30: split into [10] and [20 30]; copy 20 up.
3. Insert 40: [20 30 40] is too full: [20] and [30 40]; copy 30 up. Root [20 30], leaves [10] [20] [30 40].

In a B+ tree a leaf split **copies** the key up. In a B tree the key **moves** up.

**Worked example.** Leaf order: block 512 bytes, key 9, data pointer 7, next-leaf pointer 6. 16p + 6 ≤ 512, so p = **31**.

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q12; [December 2016](../../previous-papers/december-2016-paper-2.md) Q20; [June 2023](../../previous-papers/sessions/june-2023.md) Q17.

## AVL limits, word trees and heap insert

**How many can be added without more height?** An AVL tree of height h holds at most 2^(h+1) − 1 nodes. Example: Height 3, now 9 nodes: up to 15 − 9 = 6 more.

**Heights:** AVL ≤ 1.44 log₂ n; red-black ≤ 2 log₂(n + 1). So AVL trees are flatter.

**BST of words:** compare in dictionary order. Example: Insert mango, apple, pear, banana, plum. mango (level 0); apple, pear (1); banana, plum (2).

**Leaves of a full 4-ary tree with n nodes:** (3n + 1)/4. Example: 13 nodes: 10 leaves.

**Insert in a min-heap:** put it at the end; while it is smaller than its parent, swap. Example: 5 into [3, 8, 6, 12]: it lands under 8; 5 &lt; 8, swap; 5 > 3, stop: [3, 5, 6, 12, 8].

**Asked in:** [June 2023](../../previous-papers/sessions/june-2023.md) Q21; [June 2026](../../previous-papers/sessions/june-2026.md) Q106, Q108, Q110, Q111.

## 2-3-4 trees, labelled trees and weighted paths

A **2-3-4 tree** (B-tree of order 4) and a **red-black tree** are two pictures of the same thing.

**How many binary trees with n nodes?** Shapes: C(2n, n)/(n + 1). With labels: × n!. Example: n = 3: 5 shapes, 30 labelled trees; binary search trees: 5.

**Smallest weighted path:** join the two smallest weights again and again (Huffman); the answer is the sum of the joined values. Example: 2, 3, 5, 7: 5, 10, 17: total **32**.

**Join two balanced search trees** with m and n items: write both in order, merge, build again: O(m + n).

**Asked in:** [November 2021](../../previous-papers/sessions/november-2021.md) Q43; [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q27, Q42; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q25; [December 2023](../../previous-papers/sessions/december-2023.md) Q28.

## How many nodes can have height h in a heap?

The height of a leaf is 0. In a heap with n items, at most **⌈n/2^(h + 1)⌉** nodes have height h.

| n = 10 | Limit | Really |
|---|---|---|
| Height 0 | ⌈10/2⌉ = 5 | 5 |
| Height 1 | ⌈10/4⌉ = 3 | 3 |
| Height 2 | ⌈10/8⌉ = 2 | 1 |
| Height 3 | ⌈10/16⌉ = 1 | 1 |

Most nodes are low and have little work, which is why **building a heap** takes only O(n) time, not O(n log n).

**Asked in:** [September 2022](../../previous-papers/sessions/september-2022.md) Q54.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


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

## Practise this lesson

[8 original questions with answers](../../practice/most-asked/07-trees.md), in the style of the exam.

---

[Previous: Arrays, stacks, queues, linked lists](../unit-07/01-arrays-stacks-queues-linked-lists.md) · [Next: Graphs and hashing](../unit-07/03-graphs-and-hashing.md)
