# Arrays, stacks, queues, linked lists

[Unit 7: Data Structures and Algorithms](../07-data-structures-algorithms.md)

*Ways of keeping data in line, like a stack of plates or a ticket queue*

**Exam weight:** 17 questions in 11 of 19 past papers ([compare topics](../../previous-papers/most-asked-topics.md)).

## Learn

### The basics

A **data structure** is a way of arranging data so that it is easy to use.

![Array, stack, queue and linked list drawn side by side](../../assets/diagrams/array-stack-queue-list.svg)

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

**Asked in:** [June 2026](../../previous-papers/2026.md?id=june-2026) Q113.

### Arrays and address calculation, worked

**1-D:** address of a[i] = base + (i − lower bound) × size.

**Worked example.** Array a[5…20], base 200, size 2: a[10] is at 200 + 5 × 2 = 210.

**2-D, 0-based, r rows and c columns:**

| Order | Address of a[i][j] |
|---|---|
| Row-major | base + (i × c + j) × size |
| Column-major | base + (j × r + i) × size |

**Worked example.** 4 × 5 array, base 1000, size 4: a[2][3] row-major = 1000 + 13 × 4 = 1052. Column-major = 1000 + 14 × 4 = 1056.

**Asked in:** [June 2023](../../previous-papers/2023.md?id=june-2023) Q45.

### Sparse matrix

A matrix that is mostly zeros wastes space. Store only the non-zero items as **triples** (row, column, value).

**Worked example.** A 100 × 100 matrix with 50 non-zero items: 10,000 places normally, but only 50 × 3 = 150 with triples (plus one row for the sizes).

**Special shapes:** a **lower triangular** n × n matrix needs only n(n + 1)/2 places. A **tridiagonal** one needs 3n − 2.

### Stack uses, worked

**Bracket check for { [ ( ) ] }:** push each opening bracket. For a closing one, pop and compare. At the end the stack must be empty.

**Infix to postfix for (A + B) × C − D:**

| Read | Stack | Output |
|---|---|---|
| ( | ( | |
| A | ( | A |
| + | ( + | A |
| B | ( + | A B |
| ) | | A B + |
| × | × | A B + |
| C | × | A B + C |
| − | − | A B + C × |
| D | − | A B + C × D |
| end | | A B + C × D − |

**Worked example.** **Prefix** of the same: − × + A B C D.

**Worked example.** How many output orders can a stack give for 1, 2, 3 pushed in order? The Catalan number 5. The impossible one is 3, 1, 2.

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q24; [November 2021](../../previous-papers/2021.md?id=november-2021) Q41, Q85; [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) Q57; [December 2023](../../previous-papers/2023.md?id=december-2023) Q4; [June 2025](../../previous-papers/2025.md?id=june-2025) Q22.

### Queues, circular queues and deques

In a simple array queue, freed places at the front are wasted. A **circular queue** wraps round with (rear + 1) mod n.

**Worked example.** Size 5, front = 3, rear = 1, where rear is the next free place: items = (1 − 3 + 5) mod 5 = 3.

**Two stacks make a queue:** push into S1. To remove, if S2 is empty, move everything from S1 to S2 (this reverses the order), then pop S2. **Uses:** printers, CPU scheduling, BFS.

**Asked in:** [November 2021](../../previous-papers/2021.md?id=november-2021) Q42; [June 2023](../../previous-papers/2023.md?id=june-2023) Q18; [December 2024](../../previous-papers/2024.md?id=december-2024) Q33; [June 2025](../../previous-papers/2025.md?id=june-2025) Q49.

### Restricted deques and pushing through a stack and queue

**Deque:** add and remove at both ends. **Input-restricted:** add at one end only, remove at both. **Output-restricted:** add at both, remove at one.

**Worked example.** Queue holds a, b, c (a in front). Move all to a stack and back to the queue: c, b, a. A stack **reverses**; a queue does not.

**Asked in:** [December 2016](../../previous-papers/december-2016-paper-2.md) Q22.

### Priority queues

The most important item leaves first, like an emergency ward.

| Built with | Insert | Remove best |
|---|---|---|
| Unsorted array | O(1) | O(n) |
| Sorted array | O(n) | O(1) |
| Heap | O(log n) | O(log n) |

**Asked in:** [December 2019](../../previous-papers/2019.md?id=december-2019) Q37.

### Linked lists: insert and delete

```mermaid
flowchart LR
  A["A"] -.->|"old link"| C["C"]
  A -->|"2. A points to B"| B["B: new"]
  B -->|"1. B points to C"| C
```

```text
Insert X after node P:      Delete the node after P:
X.next = P.next             P.next = P.next.next
P.next = X
```

The order matters: if you change P.next first, the rest of the list is lost.

| | Array | Linked list |
|---|---|---|
| Go to item i | O(1) | O(n) |
| Insert at the front | O(n) | O(1) |
| Extra space | None | Pointers |
| Cache | Friendly | Not friendly |

**Reverse a list** with three pointers: previous, current, next. **Find a loop** with one slow and one fast pointer: they meet if there is a loop (**Floyd**).

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q29.

### XOR linked list

A doubly linked list with **one** pointer field: store previous XOR next.

**Worked example.** A–B–C at addresses 4, 6, 9. In B store 4 XOR 9 = 0100 XOR 1001 = 1101 = 13. Coming from A (4): 13 XOR 4 = 9, the address of C. Coming from C (9): 13 XOR 9 = 4.

It saves space, but you must know where you came from.

**Prefix evaluation:** read from **right to left**; push numbers; at an operator take two, the **first** popped is the left one. Example: − × 5 4 / 12 3: 12/3 = 4, 5 × 4 = 20, 20 − 4 = **16**.

**Asked in:** [June 2023](../../previous-papers/2023.md?id=june-2023) Q89; [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) Q58.

## Exam notes

A shorter, denser version of the topic with rules, tables and traps. Read it after the lesson, and again when you revise.

### Arrays

**Start here.** An array keeps equal-sized items side by side in memory. Because the size is fixed, the address of any item is one calculation. That is why access is O(1).

> 1-D: address of A[i] = base + (i − lower bound) × size

**Two dimensions** must be flattened into one line of memory. For a matrix with R rows and C columns, starting at index 0:

| Order | Address of A[i][j] | Used by |
|---|---|---|
| Row-major | base + (i × C + j) × size | C, C++ |
| Column-major | base + (j × R + i) × size | Fortran, MATLAB |

**Worked example.** A[10][20], base 1000, 4-byte items. A[3][5] in row-major: 1000 + (3 × 20 + 5) × 4 = **1260**. In column-major: 1000 + (5 × 10 + 3) × 4 = **1212**.

**Trap.** If the lower bounds are not 0, subtract them first. For A[1..10][1..20], use i − 1 and j − 1.

**Applications:** matrices, lookup tables, strings, and as the storage for stacks, heaps and hash tables.

### Sparse matrices

**Start here.** If most entries are 0, storing them wastes space. Store only the others.

The matrix with 7 at (0, 2), 4 at (1, 0) and 9 at (2, 3) becomes these *triples*, with a header row for size and count:

| Row | Column | Value |
|---|---|---|
| 3 | 4 | 3 (count) |
| 0 | 2 | 7 |
| 1 | 0 | 4 |
| 2 | 3 | 9 |

- Triples save space when 3 × (t + 1) < rows × columns, where t is the number of non-zero values.
- **Compressed sparse row (CSR)** keeps values, column numbers, and where each row starts. It is good for matrix-vector products.
- **Special shapes.** A lower triangular n × n matrix needs n(n + 1)/2 cells. In row-major with index 0, A[i][j] is at i(i + 1)/2 + j. A tridiagonal matrix needs 3n − 2.

### Stacks

**Start here.** A stack is a pile of plates. The last plate placed is the first one taken: **LIFO**. The Java call stack works in this way.

| Operation | Time | Error to check |
|---|---|---|
| push | O(1) | Overflow |
| pop | O(1) | Underflow |
| peek | O(1) | Empty |

**Uses:** function calls, undo, matching brackets, depth-first search, and expressions.

#### Infix to postfix

Rules: operands go straight to the output. Before pushing an operator, pop those of higher precedence, and also those of equal precedence if the operator is left-associative. `(` is pushed; `)` pops back to `(`.

**Worked example.** A + B × C − D

| Read | Stack | Output |
|---|---|---|
| A | | A |
| + | + | A |
| B | + | A B |
| × | + × | A B |
| C | + × | A B C |
| − | − | A B C × + |
| D | − | A B C × + D |
| end | | **A B C × + D −** |

To evaluate postfix, push operands. On an operator, pop two: the **first** popped is the *right* operand.

**Exam level.** If 1, 2, …, n are pushed in that order, the number of possible pop orders is the Catalan number C(2n, n)/(n + 1). For n = 3 it is 5. The order **3, 1, 2** is impossible: when 3 comes out first, 2 is above 1.

### Queues

**Start here.** A queue is a ticket line: first in, first out (**FIFO**).

A simple array queue wastes the cells left behind at the front. A **circular queue** reuses them.

```mermaid
flowchart LR
  F([front]) --> A[A] --> B[B] --> C[C]
  R([rear]) --> C
  C -.->|"next = (rear + 1) mod n"| X[free]
  X -.->|wraps round| A
```

| Test (one cell kept empty, front = first item, rear = next free cell) | Condition |
|---|---|
| Empty | front = rear |
| Full | (rear + 1) mod n = front |
| Number of items | (rear − front + n) mod n |

- **Deque:** insert and delete at both ends.
- **Queue from two stacks:** push on the first; pop from the second, refilling it when empty. Amortised O(1).

### Priority queues

The item with the best *priority* leaves first, as in a hospital emergency room.

| Implementation | Insert | Remove best |
|---|---|---|
| Unsorted array | O(1) | O(n) |
| Sorted array | O(n) | O(1) |
| Binary heap | O(log n) | O(log n) |
| Fibonacci heap (amortised) | O(1) | O(log n) |

Heaps are explained on the trees page. Uses: Dijkstra, Huffman coding, schedulers.

### Linked lists

**Start here.** Each node holds data and the address of the next node. Nodes can be anywhere in memory, so the list grows easily but has no direct access.

```mermaid
flowchart LR
  H([head]) --> A["10"] --> B["20"] --> C["30"] --> N([null])
```

| Task | Array | Singly linked | Doubly linked |
|---|---|---|---|
| Get item i | O(1) | O(n) | O(n) |
| Insert at the front | O(n) | O(1) | O(1) |
| Delete a given node | O(n) | O(n): needs the previous node | O(1) |
| Extra space per item | None | 1 pointer | 2 pointers |

**Insert after p, in the correct order:** first `new.next = p.next`, then `p.next = new`. The reverse order loses the rest of the list.

**Reverse a list** by moving along with three pointers, `prev`, `cur` and `next`: O(n) time, O(1) space.

**Find a cycle (Floyd).** Move one pointer by 1 and another by 2. They meet if and only if there is a cycle.

**Circular list:** the last node points to the first. With only a *tail* pointer, both insert at front and insert at end are O(1).

### Expert notes

- An array usually beats a linked list in practice even for O(n) scans, since neighbours arrive together in the CPU cache.
- An **XOR linked list** stores previous XOR next, so a doubly linked list needs one pointer field.
- A growing array that **doubles** has amortised O(1) append. Growing by a fixed amount gives O(n) amortised.

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

1. A[5][8] is stored in row-major from address 200 with 2-byte items. Where is A[2][3]?
2. Convert (A + B) × C − D / E to postfix.
3. A circular queue of size 8 has front = 6 and rear = 2 (next free cell). How many items does it hold?
4. How many cells does a 6 × 6 lower triangular matrix need?

<details>
<summary>Show answers</summary>

1. **238**. 200 + (2 × 8 + 3) × 2.
2. **A B + C × D E / −**.
3. **4**. (2 − 6 + 8) mod 8.
4. **21**. 6 × 7/2.

</details>

### Questions

Original practice questions, not previous-year questions.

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

## Past papers

16 questions on this topic since December 2018. The numbers follow the copies named on the [past papers page](../../previous-papers/README.md); open a session to see the matching sub-topic.

| Session | Question numbers |
|---|---|
| [June 2026](../../previous-papers/2026.md?id=june-2026) | 113 |
| [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) | 58 |
| [June 2025](../../previous-papers/2025.md?id=june-2025) | 22, 49 |
| [December 2024](../../previous-papers/2024.md?id=december-2024) | 33 |
| [December 2023](../../previous-papers/2023.md?id=december-2023) | 4 |
| [June 2023](../../previous-papers/2023.md?id=june-2023) | 18, 45, 89 |
| [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) | 57 |
| [November 2021](../../previous-papers/2021.md?id=november-2021) | 41, 42, 85 |
| [December 2019](../../previous-papers/2019.md?id=december-2019) | 37 |
| [December 2018](../../previous-papers/2018.md?id=december-2018) | 24, 29 |

### Official papers, 2016 to 2018

These have explained answers on this site.

[December 2016, Paper 2](../../previous-papers/december-2016-paper-2.md)

- Q22: Stack, queue and back.
