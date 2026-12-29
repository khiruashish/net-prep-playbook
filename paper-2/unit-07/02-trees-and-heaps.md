# Trees and heaps

[Back to Unit 7](../07-data-structures-algorithms.md)

**Syllabus covered:** trees; forest; binary tree; threaded binary tree; binary search tree; AVL tree; B tree; B+ tree; B* tree; heaps for priority queues.

## Binary trees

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

## Forests

A forest is a set of trees. Turn it into one binary tree by the rule **left = first child, right = next sibling**. The roots of the trees are treated as siblings. Preorder is the same in both forms.

## Threaded binary trees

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

## Binary search trees

**Start here.** Smaller keys go left and larger go right, at *every* node. Searching is like opening a dictionary in the middle.

**Delete a node**

1. Leaf: remove it.
2. One child: put the child in its place.
3. Two children: copy the **inorder successor** (smallest key on the right) and delete that node instead.

All operations take O(h). Inserting sorted keys makes a chain with h = n − 1. The number of BST shapes for n keys is the Catalan number: 1, 2, 5, 14, 42.

## AVL trees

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

## Heaps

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

## B-trees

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

## B, B+ and B* compared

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

## Expert note

- **Splay trees** store no balance data. They bring the used node to the root; O(log n) amortised.
- **Huffman trees** are explained in [graph theory](../unit-01/05-graph-theory.md).
- **Tries** search in O(length of key), whatever the number of keys.

## Check yourself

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
