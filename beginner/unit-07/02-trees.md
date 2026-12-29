# Trees

[Back to Unit 7 lessons](../unit-07.md) · [Detailed notes for this unit](../../paper-2/07-data-structures-algorithms.md)

*Family-tree shaped data: binary, search, AVL, B, B+, heaps, tries, forests*

**In this lesson:** the basics; Tree words and counts; Rebuilding a tree, worked; Forest and general trees; Threaded binary tree; Binary search tree: insert and delete; AVL rotations, worked; B tree, B+ tree and B\* tree; Heaps, worked.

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

## AVL rotations, worked

**Balance factor** = height of left − height of right. It must be −1, 0 or 1.

| Case | Insert | Fix |
|---|---|---|
| LL | 30, 20, 10 | Rotate right; 20 on top |
| RR | 10, 20, 30 | Rotate left; 20 on top |
| LR | 30, 10, 20 | Left, then right; 20 on top |
| RL | 10, 30, 20 | Right, then left; 20 on top |

**Worked example.** Fewest nodes in an AVL tree of height h: N(h) = N(h − 1) + N(h − 2) + 1. With N(0) = 1 and N(1) = 2, we get 4, 7, 12, 20 for h = 2 to 5.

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

## Heaps, worked

Build a max-heap from 4, 10, 3, 5, 1. Children of place i are 2i and 2i + 1.

1. Last parent is place 2 (value 10) with children 5 and 1: fine.
2. Place 1 (value 4) with children 10 and 3: swap with 10.
3. Now 4 is at place 2 with children 5 and 1: swap with 5.

Result: **10, 5, 3, 4, 1**.

**Insert:** add at the end and move up. **Remove the top:** put the last item on top and move down. Building by moving down takes O(n); by inserting one at a time O(n log n).

---

[Previous: Arrays, stacks, queues, linked lists](../unit-07/01-arrays-stacks-queues-linked-lists.md) · [Next: Graphs and hashing](../unit-07/03-graphs-and-hashing.md)
