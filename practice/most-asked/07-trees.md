# Practice: Trees

[All practice sets](../README.md) · [Read the lesson first](../../beginner/unit-07/02-trees.md)

8 original questions, about 10 minutes. They are not previous-year questions.

**Q1.** *Nodes from height.* The height of a tree with only a root is 0. What is the largest number of nodes in a binary tree of height 4?

- (A) 16
- (B) 31
- (C) 15
- (D) 32

<details><summary>Show answer</summary>

**(B)** 31

1 + 2 + 4 + 8 + 16 = 2⁵ − 1 = 31.

</details>

**Q2.** *Smallest AVL tree.* The height of one node is 0. What is the smallest number of nodes in an AVL tree of height 4?

- (A) 20
- (B) 31
- (C) 12
- (D) 7

<details><summary>Show answer</summary>

**(C)** 12

N(h) = N(h − 1) + N(h − 2) + 1: 1, 2, 4, 7, 12.

</details>

**Q3.** *Rebuild from two orders.* Inorder is D B E A C F and preorder is A B D E C F. What is postorder?

- (A) D E B F C A
- (B) E D B F C A
- (C) D B E F C A
- (D) D E B C F A

<details><summary>Show answer</summary>

**(A)** D E B F C A

A is the root. Left part D B E has root B. Right part C F has root C with F on its right. Postorder: D E B, F C, A.

</details>

**Q4.** *Search tree shapes.* How many different binary search trees can store the keys 1, 2, 3, 4?

- (A) 24
- (B) 5
- (C) 16
- (D) 14

<details><summary>Show answer</summary>

**(D)** 14

C(8, 4)/5 = 70/5 = 14.

</details>

**Q5.** *Heap array.* A max-heap is stored as [50, 30, 40, 10, 20, 35]. After the largest item is removed, what is the array?

- (A) [40, 30, 20, 10, 35]
- (B) [40, 35, 30, 10, 20]
- (C) [35, 30, 40, 10, 20]
- (D) [40, 30, 35, 10, 20]

<details><summary>Show answer</summary>

**(D)** [40, 30, 35, 10, 20]

Put the last item, 35, at the top. Its larger child is 40, so they swap. 35 has no larger child now.

</details>

**Q6.** *B-trees.* Which statements are true for a B-tree of order m (at most m children)?

- **A.** All leaves are on the same level
- **B.** A node has at most m − 1 keys
- **C.** The root must be at least half full
- **D.** A split can raise the height by 1

Options:

- (A) A, B and D only
- (B) All of them
- (C) A only
- (D) B and D only

<details><summary>Show answer</summary>

**(A)** A, B and D only

The root is the exception: it may have only two children, or even one key.

</details>

**Q7.** *Rotations.* A new key makes an AVL node unbalanced. Match the place of the new key with the repair.

| | List I | | List II |
|---|---|---|---|
| **A** | Left of the left child | **I** | One right rotation |
| **B** | Right of the right child | **II** | Left, then right rotation |
| **C** | Right of the left child | **III** | One left rotation |
| **D** | Left of the right child | **IV** | Right, then left rotation |

Options:

- (A) A-IV, B-I, C-II, D-III
- (B) A-I, B-IV, C-III, D-II
- (C) A-I, B-III, C-II, D-IV
- (D) A-III, B-IV, C-II, D-I

<details><summary>Show answer</summary>

**(C)** A-I, B-III, C-II, D-IV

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

---

[Next set: Functions of the layers](09-functions-of-the-layers.md)
