# Arrays, stacks, queues and linked lists

[Back to Unit 7](../07-data-structures-algorithms.md)

**Syllabus covered:** arrays and their applications; sparse matrix; stacks; queues; priority queues; linked lists.

## Arrays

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

## Sparse matrices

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

## Stacks

**Start here.** A stack is a pile of plates. The last plate placed is the first one taken: **LIFO**. The Java call stack works in this way.

| Operation | Time | Error to check |
|---|---|---|
| push | O(1) | Overflow |
| pop | O(1) | Underflow |
| peek | O(1) | Empty |

**Uses:** function calls, undo, matching brackets, depth-first search, and expressions.

### Infix to postfix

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

## Queues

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

## Priority queues

The item with the best *priority* leaves first, as in a hospital emergency room.

| Implementation | Insert | Remove best |
|---|---|---|
| Unsorted array | O(1) | O(n) |
| Sorted array | O(n) | O(1) |
| Binary heap | O(log n) | O(log n) |
| Fibonacci heap (amortised) | O(1) | O(log n) |

Heaps are explained on the trees page. Uses: Dijkstra, Huffman coding, schedulers.

## Linked lists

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

## Expert note

- An array usually beats a linked list in practice even for O(n) scans, since neighbours arrive together in the CPU cache.
- An **XOR linked list** stores previous XOR next, so a doubly linked list needs one pointer field.
- A growing array that **doubles** has amortised O(1) append. Growing by a fixed amount gives O(n) amortised.

## Check yourself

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
