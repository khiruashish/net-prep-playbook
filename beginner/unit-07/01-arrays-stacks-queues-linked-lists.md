# Arrays, stacks, queues, linked lists

[Back to Unit 7 lessons](../unit-07.md) · [Detailed notes for this unit](../../paper-2/07-data-structures-algorithms.md)

*Ways of keeping data in line, like a stack of plates or a ticket queue*

**In this lesson:** the basics; Arrays and address calculation, worked; Sparse matrix; Stack uses, worked; Queues, circular queues and deques; Linked lists: insert and delete; Priority queues; Restricted deques and pushing through a stack and queue; XOR linked list.

**Exam weight:** 17 questions in 11 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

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

**Asked in:** [June 2026](../../previous-papers/sessions/june-2026.md) Q113.

## Arrays and address calculation, worked

**1-D:** address of a[i] = base + (i − lower bound) × size.

**Worked example.** Array a[5…20], base 200, size 2: a[10] is at 200 + 5 × 2 = 210.

**2-D, 0-based, r rows and c columns:**

| Order | Address of a[i][j] |
|---|---|
| Row-major | base + (i × c + j) × size |
| Column-major | base + (j × r + i) × size |

**Worked example.** 4 × 5 array, base 1000, size 4: a[2][3] row-major = 1000 + 13 × 4 = 1052. Column-major = 1000 + 14 × 4 = 1056.

**Asked in:** [June 2023](../../previous-papers/sessions/june-2023.md) Q45.

## Sparse matrix

A matrix that is mostly zeros wastes space. Store only the non-zero items as **triples** (row, column, value).

**Worked example.** A 100 × 100 matrix with 50 non-zero items: 10,000 places normally, but only 50 × 3 = 150 with triples (plus one row for the sizes).

**Special shapes:** a **lower triangular** n × n matrix needs only n(n + 1)/2 places. A **tridiagonal** one needs 3n − 2.

## Stack uses, worked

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

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q24; [November 2021](../../previous-papers/sessions/november-2021.md) Q41, Q85; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q57; [December 2023](../../previous-papers/sessions/december-2023.md) Q4; [June 2025](../../previous-papers/sessions/june-2025.md) Q22.

## Queues, circular queues and deques

In a simple array queue, freed places at the front are wasted. A **circular queue** wraps round with (rear + 1) mod n.

**Worked example.** Size 5, front = 3, rear = 1, where rear is the next free place: items = (1 − 3 + 5) mod 5 = 3.

**Two stacks make a queue:** push into S1. To remove, if S2 is empty, move everything from S1 to S2 (this reverses the order), then pop S2. **Uses:** printers, CPU scheduling, BFS.

**Asked in:** [November 2021](../../previous-papers/sessions/november-2021.md) Q42; [June 2023](../../previous-papers/sessions/june-2023.md) Q18; [December 2024](../../previous-papers/sessions/december-2024.md) Q33; [June 2025](../../previous-papers/sessions/june-2025.md) Q49.

## Linked lists: insert and delete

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

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q29.

## Priority queues

The most important item leaves first, like an emergency ward.

| Built with | Insert | Remove best |
|---|---|---|
| Unsorted array | O(1) | O(n) |
| Sorted array | O(n) | O(1) |
| Heap | O(log n) | O(log n) |

**Asked in:** [December 2019](../../previous-papers/sessions/december-2019.md) Q37.

## Restricted deques and pushing through a stack and queue

**Deque:** add and remove at both ends. **Input-restricted:** add at one end only, remove at both. **Output-restricted:** add at both, remove at one.

**Worked example.** Queue holds a, b, c (a in front). Move all to a stack and back to the queue: c, b, a. A stack **reverses**; a queue does not.

**Asked in:** [December 2016](../../previous-papers/december-2016-paper-2.md) Q22.

## XOR linked list

A doubly linked list with **one** pointer field: store previous XOR next.

**Worked example.** A–B–C at addresses 4, 6, 9. In B store 4 XOR 9 = 0100 XOR 1001 = 1101 = 13. Coming from A (4): 13 XOR 4 = 9, the address of C. Coming from C (9): 13 XOR 9 = 4.

It saves space, but you must know where you came from.

**Prefix evaluation:** read from **right to left**; push numbers; at an operator take two, the **first** popped is the left one. Example: − × 5 4 / 12 3: 12/3 = 4, 5 × 4 = 20, 20 − 4 = **16**.

**Asked in:** [June 2023](../../previous-papers/sessions/june-2023.md) Q89; [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q58.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[December 2016, Paper 2](../../previous-papers/december-2016-paper-2.md)

- Q22: Stack, queue and back.

---

[Previous: Configuration management](../unit-06/07-configuration-management.md) · [Next: Trees](../unit-07/02-trees.md)
